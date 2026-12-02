// The news robot, start to finish. Run by .github/workflows/news.yml.
//
//   npx tsx scripts/news/run.ts                  full run
//   npx tsx scripts/news/run.ts --collect-only   only test the feeds (no Claude, no files)
//
// Output:
//   src/data/news/YYYY-MM-DD.json   the day's items, shown on the website
//   <REVIEW_FILE>                   the review notes for the proposal (passages, reasons, checks)

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import config from './config.json' with { type: 'json' };
import type { Candidate, Lang, NewsItem, Proposal } from './types';
import { bareDomain, fetchFeed, fetchGoogleNews, fetchPageDescription, looksLikeAddress, resolveGoogleNewsUrl, type RawItem } from './fetch';
import { automaticChecks, headlineKey, normalize, normalizeUrl } from './checks';
import { loadThemes, selectionSystemPrompt } from './prompts';
import { selectItems, verifyItems, Anthropic } from './claude';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const NEWS_DIR = path.join(ROOT, 'src/data/news');
const collectOnly = process.argv.includes('--collect-only');
const S = config.settings;

const today = new Date().toISOString().slice(0, 10);
const log = (...a: unknown[]) => console.log(...a);

/** Run tasks a few at a time, so we are polite to the sites we read. */
async function inBatches<T, R>(items: T[], size: number, fn: (t: T) => Promise<R>): Promise<R[]> {
  const out: R[] = [];
  for (let i = 0; i < items.length; i += size) out.push(...(await Promise.all(items.slice(i, i + size).map(fn))));
  return out;
}

/** Stories already shown in the last few days (from earlier daily files). */
function recentlyShown(): { urls: Set<string>; heads: Set<string> } {
  const urls = new Set<string>(), heads = new Set<string>();
  if (!fs.existsSync(NEWS_DIR)) return { urls, heads };
  const cutoff = Date.now() - S.daysToRememberShownStories * 864e5;
  for (const f of fs.readdirSync(NEWS_DIR).filter((f) => /^\d{4}-\d{2}-\d{2}\.json$/.test(f))) {
    if (Date.parse(f.slice(0, 10)) < cutoff) continue;
    const day = JSON.parse(fs.readFileSync(path.join(NEWS_DIR, f), 'utf8')) as { items: NewsItem[] };
    for (const it of day.items) { urls.add(normalizeUrl(it.url)); heads.add(headlineKey(it.headline)); }
  }
  return { urls, heads };
}

async function collect(): Promise<{ raw: RawItem[]; report: string[] }> {
  const report: string[] = [];
  const jobs: { label: string; run: () => Promise<RawItem[]> }[] = [
    ...(['es', 'en'] as Lang[]).flatMap((lang) =>
      config.googleNews[lang].map((q) => ({ label: `Google News (${lang}): ${q}`, run: () => fetchGoogleNews(q, lang) }))),
    ...config.feeds.map((f) => ({ label: `Feed: ${f.outlet}`, run: () => fetchFeed(f as { outlet: string; lang: Lang; url: string; aiOnly?: boolean }, S.maxTeaserCharacters) })),
  ];
  // Two at a time, so Google News does not see a burst of searches.
  const results = await inBatches(jobs, 2, async (j) => {
    try { const items = await j.run(); report.push(`✅ ${j.label}: ${items.length}`); return items; }
    catch (e) { report.push(`❌ ${j.label}: ${(e as Error).message}`); return []; }
  });
  return { raw: results.flat(), report };
}

async function main() {
  log(`News robot, ${today}${collectOnly ? ' (collect-only test)' : ''}`);
  const { raw, report } = await collect();
  report.forEach((r) => log(r));

  // Recent items only, with a headline and a link.
  const since = Date.now() - S.hoursBack * 36e5;
  let items = raw.filter((r) => r.headline && r.url && Date.parse(r.published) >= since);
  log(`Collected ${raw.length}, recent ${items.length}`);

  // Remove duplicates, and stories already shown this week.
  const shown = recentlyShown();
  const seenUrl = new Set<string>(), seenHead = new Set<string>();
  items = items.filter((r) => {
    const u = normalizeUrl(r.url), h = headlineKey(r.headline);
    if (seenUrl.has(u) || seenHead.has(h) || shown.urls.has(u) || shown.heads.has(h)) return false;
    seenUrl.add(u); seenHead.add(h); return true;
  });
  // Most recent first.
  items.sort((a, b) => Date.parse(b.published) - Date.parse(a.published));
  items = items.slice(0, Math.round(S.maxCandidates * 1.5));
  log(`After removing duplicates: ${items.length}`);

  // Resolve Google News links and read each page's own description.
  let resolveFailed = 0, noText = 0;
  const enriched = await inBatches(items, 6, async (r): Promise<Candidate | null> => {
    let url = r.url;
    if (r.fromGoogleNews) {
      const real = await resolveGoogleNewsUrl(r.url);
      if (!real) { resolveFailed++; return null; }
      url = real;
    }
    const page = await fetchPageDescription(url);
    const parts = [r.teaser, page?.description ?? ''].filter(Boolean);
    // Keep both texts unless one already contains the other.
    const sourceText = parts.length === 2 && (normalize(parts[0]).includes(normalize(parts[1])) || normalize(parts[1]).includes(normalize(parts[0])))
      ? (parts[0].length >= parts[1].length ? parts[0] : parts[1])
      : parts.join('\n');
    // Too short, or only repeating the headline: nothing to summarize from. Exclude.
    const addsNothing = normalize(sourceText).replace(normalize(r.headline), '').trim().length < 30;
    if (sourceText.length < S.minSourceTextCharacters || addsNothing) { noText++; return null; }
    // Some sources list the outlet as a web address: use the site's own name
    // (og:site_name), or else the bare domain, e.g. "inteligenciaargentina.ar".
    const outlet = looksLikeAddress(r.outlet)
      ? (page?.siteName && !looksLikeAddress(page.siteName) ? page.siteName : bareDomain(r.outlet))
      : r.outlet;
    return { id: '', headline: r.headline, headlineLang: r.headlineLang, outlet, url: page?.finalUrl ?? url, published: r.published, teaser: r.teaser, sourceText };
  });
  // Second pass on duplicates, now that real addresses are known.
  const seenFinal = new Set<string>();
  const candidates = enriched.filter((c): c is Candidate => !!c)
    .filter((c) => { const u = normalizeUrl(c.url); if (seenFinal.has(u) || shown.urls.has(u)) return false; seenFinal.add(u); return true; })
    .slice(0, S.maxCandidates)
    .map((c, i) => ({ ...c, id: `c${i + 1}` }));
  log(`Candidates with the outlet's own text: ${candidates.length} (Google link not resolved: ${resolveFailed}, description missing or only repeating the headline: ${noText})`);
  const bySource = candidates.reduce<Record<string, number>>((m, c) => ((m[c.outlet] = (m[c.outlet] ?? 0) + 1), m), {});
  log('Candidates by outlet: ' + Object.entries(bySource).sort((a, b) => b[1] - a[1]).map(([o, n]) => `${o} ${n}`).join(', '));

  if (collectOnly) {
    for (const c of candidates.slice(0, 15)) log(`\n[${c.outlet}] ${c.headline}\n  ${c.url}\n  ${c.sourceText.slice(0, 200)}`);
    return;
  }
  if (!candidates.length) { log('Nothing to review today.'); return finish(0, ''); }

  // 1. Claude selects and summarizes.
  const themes = loadThemes(ROOT);
  const themeKeys = new Set(themes.map((t) => t.key));
  const proposals = await selectItems(selectionSystemPrompt(themes, S.maxSelected), today, candidates);
  log(`Claude proposed ${proposals.length} items`);

  // 2. Automatic checks.
  const byId = new Map(candidates.map((c) => [c.id, c]));
  const dropped: string[] = [];
  const passed: { candidate: Candidate; proposal: Proposal }[] = [];
  for (const p of proposals.slice(0, S.maxSelected)) {
    const c = byId.get(p.id);
    if (!c) { dropped.push(`- (unknown id ${p.id}) dropped`); continue; }
    p.themes = p.themes.filter((t) => themeKeys.has(t));
    const problems = automaticChecks(c, p);
    if (!p.themes.length) problems.push('no valid theme');
    if (problems.length) dropped.push(`- **${c.headline}** (${c.outlet}): ${problems.join('; ')}`);
    else passed.push({ candidate: c, proposal: p });
  }

  // 3. Independent check by Claude, in a fresh conversation.
  const verification = await verifyItems(passed);
  const verdicts = new Map(verification.items.map((v) => [v.id, v.sentences]));
  const final = passed.filter(({ candidate: c, proposal: p }) => {
    const v = verdicts.get(p.id) ?? [];
    const expected = p.sentences.length * 2;
    const failed = v.filter((s) => !s.supported);
    if (v.length < expected || failed.length) {
      dropped.push(`- **${c.headline}** (${c.outlet}): independent check failed: ${failed.map((s) => `${s.lang} ${s.index + 1}: ${s.problem}`).join('; ') || 'incomplete check'}`);
      return false;
    }
    return true;
  });
  log(`Passed all checks: ${final.length}; dropped: ${dropped.length}`);
  if (!final.length) return finish(0, '');

  // Write the day's file for the website.
  const day = {
    date: today,
    items: final.map(({ candidate: c, proposal: p }): NewsItem => ({
      headline: c.headline, headlineLang: c.headlineLang, outlet: c.outlet, url: c.url,
      published: c.published, themes: p.themes,
      summary_es: p.sentences.map((s) => s.es).join(' '),
      summary_en: p.sentences.map((s) => s.en).join(' '),
    })),
  };
  // If today already has approved items (a second run on the same day),
  // add the new ones after them instead of replacing them.
  fs.mkdirSync(NEWS_DIR, { recursive: true });
  const dayFile = path.join(NEWS_DIR, `${today}.json`);
  if (fs.existsSync(dayFile)) {
    const earlier = JSON.parse(fs.readFileSync(dayFile, 'utf8')) as { items: NewsItem[] };
    const known = new Set(earlier.items.map((it) => normalizeUrl(it.url)));
    day.items = [...earlier.items, ...day.items.filter((it) => !known.has(normalizeUrl(it.url)))];
  }
  fs.writeFileSync(dayFile, JSON.stringify(day, null, 2) + '\n');

  // Write the review notes for the proposal.
  const quote = (s: string) => '> ' + s.replace(/\n/g, ' ');
  const review = [
    `## Noticias del ${today}`,
    '',
    `**${final.length}** items passed every check. Review each one below, then **merge** to publish, or **close** to skip today.`,
    '',
    ...final.flatMap(({ candidate: c, proposal: p }, i) => [
      `### ${i + 1}. ${c.headline}`,
      `${c.outlet} · ${c.published.slice(0, 10)} · ${c.url}`,
      `Themes: ${p.themes.join(', ')} · Why: ${p.reason}`,
      '',
      ...p.sentences.flatMap((s) => [`**ES:** ${s.es}`, `**EN:** ${s.en}`, 'Supported by:', ...s.evidence.map(quote), '']),
    ]),
    '<details><summary>Dropped by the checks (' + dropped.length + ')</summary>',
    '',
    ...dropped,
    '',
    '</details>',
    '',
    '<details><summary>Sources read today</summary>',
    '',
    ...report.map((r) => `- ${r}`),
    '',
    '</details>',
    '',
    '🤖 Prepared automatically by the news robot (`scripts/news/`).',
  ].join('\n');
  finish(final.length, review);
}

/** Tell the workflow whether to open a proposal, and where the review notes are. */
function finish(count: number, review: string) {
  const reviewFile = process.env.REVIEW_FILE ?? path.join(ROOT, 'news-review.md');
  if (review) fs.writeFileSync(reviewFile, review);
  if (process.env.GITHUB_OUTPUT) fs.appendFileSync(process.env.GITHUB_OUTPUT, `items=${count}\ndate=${today}\n`);
}

main().catch((e) => {
  if (e instanceof Anthropic.AuthenticationError) console.error('The Claude API key is missing or invalid (check the ANTHROPIC_API_KEY secret).');
  else if (e instanceof Anthropic.RateLimitError) console.error('Claude API rate limit reached; try again later.');
  else if (e instanceof Anthropic.APIError) console.error(`Claude API error ${e.status}: ${e.message}`);
  else console.error(e);
  process.exit(1);
});
