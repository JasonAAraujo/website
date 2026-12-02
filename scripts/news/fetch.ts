// Step 1: collect headlines from Google News searches and outlet feeds.
// Step 2 (helpers): resolve Google News links and read each article page's
// own short description (<meta name="description"> / og:description).
// The article body is never read or stored.

import { XMLParser } from 'fast-xml-parser';
import type { Lang } from './types';

const USER_AGENT = 'IEA-Montevideo-news-robot/1.0 (+https://ieamontevideo.org)';
const parser = new XMLParser({ ignoreAttributes: false, attributeNamePrefix: '@_', textNodeName: '#text' });

export interface RawItem {
  headline: string;
  headlineLang: Lang;
  outlet: string;
  url: string;
  published: string;
  teaser: string;
  fromGoogleNews: boolean;
}

/** Fetch with a time limit and a size limit, so one slow site cannot stall the robot. */
export async function fetchText(url: string, init: RequestInit = {}, timeoutMs = 15000, maxBytes = 2_000_000): Promise<string> {
  const res = await fetch(url, {
    ...init,
    redirect: 'follow',
    signal: AbortSignal.timeout(timeoutMs),
    headers: { 'user-agent': USER_AGENT, 'accept-language': 'es,en;q=0.8', ...(init.headers ?? {}) },
  });
  if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);
  const reader = res.body?.getReader();
  if (!reader) return '';
  const chunks: Uint8Array[] = [];
  let total = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done || !value) break;
    chunks.push(value);
    total += value.length;
    if (total > maxBytes) { await reader.cancel(); break; }
  }
  return new TextDecoder('utf-8').decode(Buffer.concat(chunks));
}

/** Plain text from a bit of HTML: no tags, decoded entities, single spaces. */
export function plainText(html: unknown): string {
  const s = typeof html === 'string' ? html : (html as { '#text'?: string })?.['#text'] ?? '';
  return decodeEntities(s.replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();
}

export function decodeEntities(s: string): string {
  const named: Record<string, string> = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', laquo: '«', raquo: '»', ldquo: '“', rdquo: '”', lsquo: '‘', rsquo: '’', ndash: '–', mdash: '—', hellip: '…' };
  return s
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
    .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
    .replace(/&([a-z]+);/gi, (m, n) => named[n.toLowerCase()] ?? m);
}

const asArray = <T>(x: T | T[] | undefined): T[] => (x === undefined ? [] : Array.isArray(x) ? x : [x]);

/** Google News search results, in Spanish (Latin America) or English (US). */
export async function fetchGoogleNews(query: string, lang: Lang): Promise<RawItem[]> {
  const region = lang === 'es' ? 'hl=es-419&gl=UY&ceid=UY:es-419' : 'hl=en-US&gl=US&ceid=US:en';
  const url = `https://news.google.com/rss/search?q=${encodeURIComponent(query + ' when:2d')}&${region}`;
  // Google sometimes answers "too many requests" (HTTP 429): wait and try once more.
  let text: string;
  try { text = await fetchText(url); }
  catch { await new Promise((r) => setTimeout(r, 8000)); text = await fetchText(url); }
  const xml = parser.parse(text);
  return asArray(xml?.rss?.channel?.item).map((it: any) => {
    const outlet = plainText(it.source) || 'Google News';
    // Google News titles look like "Headline - Outlet": remove the outlet part.
    let headline = plainText(it.title);
    if (headline.endsWith(` - ${outlet}`)) headline = headline.slice(0, -(outlet.length + 3));
    return {
      headline, headlineLang: lang, outlet,
      url: String(it.link ?? ''),
      published: new Date(it.pubDate ?? Date.now()).toISOString(),
      teaser: '', // Google News descriptions only repeat the headline: never used
      fromGoogleNews: true,
    };
  });
}

/** An outlet's own RSS or Atom feed. Only the short description is kept, never full content. */
/** Does a headline or teaser mention artificial intelligence? Used to filter general feeds. */
const AI_WORDS_ANY_CASE = /\b(inteligencia artificial|artificial intelligence|chatbots?|chatgpt|openai|anthropic|modelos? de lenguaje|large language models?|language models?|machine learning|aprendizaje automático|deepfakes?|algoritmos?|algorithms?|generativ[ao]s?|generative)\b/i;
const AI_WORDS_EXACT_CASE = /\b(IA|AI|A\.I\.|LLMs?)\b/;
export const mentionsAI = (s: string) => AI_WORDS_ANY_CASE.test(s) || AI_WORDS_EXACT_CASE.test(s);

export async function fetchFeed(feed: { outlet: string; lang: Lang; url: string; aiOnly?: boolean }, maxTeaser: number): Promise<RawItem[]> {
  const xml = parser.parse(await fetchText(feed.url));
  const rssItems = asArray(xml?.rss?.channel?.item);
  const atomItems = asArray(xml?.feed?.entry);
  const items = rssItems.length ? rssItems : atomItems;
  const all = items.map((it: any) => {
    const link = typeof it.link === 'string' ? it.link
      : asArray(it.link).find((l: any) => !l['@_rel'] || l['@_rel'] === 'alternate')?.['@_href'] ?? '';
    // "description" (RSS) or "summary" (Atom) only. "content:encoded"/"content" hold article text: ignored.
    let teaser = plainText(it.description ?? it.summary ?? '');
    // Some feeds put the whole article in the description. Too long = not a teaser: drop it.
    if (teaser.length > maxTeaser) teaser = '';
    return {
      headline: plainText(it.title),
      headlineLang: feed.lang,
      outlet: feed.outlet,
      url: String(link),
      published: new Date(it.pubDate ?? it.published ?? it.updated ?? Date.now()).toISOString(),
      teaser,
      fromGoogleNews: false,
    };
  });
  // General feeds carry all the outlet's news: keep only stories about AI.
  return feed.aiOnly ? all : all.filter((r) => mentionsAI(`${r.headline} ${r.teaser}`));
}

/**
 * Google News links point to news.google.com, not to the outlet. This asks
 * Google for the real address. If it fails, the item is dropped.
 */
export async function resolveGoogleNewsUrl(gnUrl: string): Promise<string | null> {
  try {
    const id = new URL(gnUrl).pathname.split('/').pop();
    if (!id) return null;
    const page = await fetchText(`https://news.google.com/rss/articles/${id}`);
    const sig = page.match(/data-n-a-sg="([^"]+)"/)?.[1];
    const ts = page.match(/data-n-a-ts="([^"]+)"/)?.[1];
    if (!sig || !ts) return null;
    const payload = ['Fbv4je', `["garturlreq",[["X","X",["X","X"],null,null,1,1,"US:en",null,1,null,null,null,null,null,0,1],"X","X",1,[1,1,1],1,1,null,0,0,null,0],"${id}",${ts},"${sig}"]`];
    const body = 'f.req=' + encodeURIComponent(JSON.stringify([[payload]]));
    const res = await fetchText('https://news.google.com/_/DotsSplashUi/data/batchexecute', {
      method: 'POST',
      headers: { 'content-type': 'application/x-www-form-urlencoded;charset=UTF-8' },
      body,
    });
    const json = JSON.parse(res.split('\n\n')[1]);
    const url = JSON.parse(json[0][2])[1];
    return typeof url === 'string' && url.startsWith('http') ? url : null;
  } catch {
    return null;
  }
}

/** Is this outlet "name" really a web address, e.g. "https://example.com/" or "www.example.com"? */
export const looksLikeAddress = (s: string) => /^https?:\/\//i.test(s) || /^[\w-]+(\.[\w-]+)+\/?$/.test(s.trim());

/** A web address as a short readable name: "https://www.example.com/" -> "example.com". */
export const bareDomain = (s: string) => s.trim().replace(/^https?:\/\//i, '').replace(/^www\./i, '').replace(/\/.*$/, '');

/** The article page's own short description, from the <head> only. */
export async function fetchPageDescription(url: string): Promise<{ description: string; finalUrl: string; siteName: string } | null> {
  try {
    const html = await fetchText(url, {}, 15000, 600_000);
    const head = html.split(/<\/head>/i)[0];
    const metas = [...head.matchAll(/<meta\s[^>]*>/gi)].map((m) => m[0]);
    const attr = (tag: string, name: string) => tag.match(new RegExp(`${name}\\s*=\\s*("([^"]*)"|'([^']*)')`, 'i'));
    const get = (key: string) => {
      for (const tag of metas) {
        const k = attr(tag, 'name') ?? attr(tag, 'property');
        if (k && (k[2] ?? k[3])?.toLowerCase() === key) {
          const c = attr(tag, 'content');
          if (c) return decodeEntities(c[2] ?? c[3] ?? '').replace(/\s+/g, ' ').trim();
        }
      }
      return '';
    };
    const canonical = head.match(/<link[^>]*rel=["']canonical["'][^>]*href=["']([^"']+)["']/i)?.[1];
    const description = get('og:description') || get('description') || get('twitter:description');
    return { description, finalUrl: canonical && canonical.startsWith('http') ? canonical : url, siteName: get('og:site_name') };
  } catch {
    return null;
  }
}
