// The checks that need no AI: duplicates, and whether a summary stays
// within the outlet's own text.

import type { Candidate, Proposal } from './types';

/** Lower case, no accents, no punctuation, single spaces. */
export function normalize(s: string): string {
  return s
    .normalize('NFD').replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/[“”«»"']/g, '')
    .replace(/[^\p{L}\p{N}]+/gu, ' ')
    .trim();
}

/** The same address written differently (tracking codes, trailing slash...) counts once. */
export function normalizeUrl(u: string): string {
  try {
    const url = new URL(u);
    url.hash = '';
    for (const k of [...url.searchParams.keys()]) {
      if (/^(utm_|fbclid|gclid|ref|cmpid|ocid)/i.test(k)) url.searchParams.delete(k);
    }
    return (url.host.replace(/^www\./, '') + url.pathname.replace(/\/$/, '') + (url.search || '')).toLowerCase();
  } catch {
    return u.toLowerCase();
  }
}

/** Key for "the same story": first 12 words of the headline, normalized. */
export const headlineKey = (h: string) => normalize(h).split(' ').slice(0, 12).join(' ');

/** Does `passage` appear word for word in `text` (ignoring spacing, quote style and case)? */
export function appearsIn(passage: string, text: string): boolean {
  const clean = (s: string) =>
    s.replace(/[“”«»„]/g, '"').replace(/[‘’]/g, "'").replace(/\s+/g, ' ').trim().toLowerCase();
  const p = clean(passage).replace(/[.…]+$/, '');
  return p.length >= 8 && clean(text).includes(p);
}

/** Numbers (years, amounts, percentages) in a text. */
const numbersIn = (s: string) => (s.match(/\d+(?:[.,]\d+)*/g) ?? []).map((n) => n.replace(/[.,]/g, ''));

/** Capitalized words that are not the first word of a sentence: likely names. */
function namesIn(s: string): string[] {
  const out: string[] = [];
  for (const sentence of s.split(/(?<=[.!?:])\s+/)) {
    const words = sentence.split(/\s+/).slice(1);
    for (const w of words) {
      // Strip punctuation and possessives ("Google's" -> "Google").
      const clean = w.replace(/['’]s$/u, '').replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, '');
      if (clean.length > 1 && /^\p{Lu}/u.test(clean)) out.push(clean);
    }
  }
  return out;
}

/**
 * The automatic checks. Returns a list of problems; empty means the item passed.
 *  1. Every evidence passage appears word for word in the outlet's text.
 *  2. Every number in either summary appears in the outlet's text or headline.
 *  3. Every name in the summary written in the outlet's language appears there too.
 *     (Names in the translated summary may be spelled differently, e.g. Brasil / Brazil;
 *     the independent AI check covers those.)
 */
export function automaticChecks(c: Candidate, p: Proposal): string[] {
  const problems: string[] = [];
  // The outlet's own words: its headline, its description, and its name
  // (summaries must name the outlet: "Según la diaria, ...").
  const outletText = `${c.outlet} ${c.headline} ${c.sourceText}`;
  if (p.sentences.length < 1 || p.sentences.length > 2) problems.push('summary must have 1 or 2 sentences');
  for (const [i, s] of p.sentences.entries()) {
    if (!s.evidence.length) problems.push(`sentence ${i + 1}: no supporting passage`);
    for (const e of s.evidence) {
      if (!appearsIn(e, c.sourceText)) problems.push(`sentence ${i + 1}: passage not found word for word: "${e}"`);
    }
  }
  const es = p.sentences.map((s) => s.es).join(' ');
  const en = p.sentences.map((s) => s.en).join(' ');
  const textNumbers = new Set(numbersIn(outletText));
  for (const n of [...numbersIn(es), ...numbersIn(en)]) {
    if (!textNumbers.has(n)) problems.push(`number "${n}" is not in the outlet's text`);
  }
  const sameLang = c.headlineLang === 'es' ? es : en;
  const plain = normalize(outletText);
  for (const name of namesIn(sameLang)) {
    if (!plain.includes(normalize(name))) problems.push(`name "${name}" is not in the outlet's text`);
  }
  const words = (s: string) => s.split(/\s+/).filter(Boolean).length;
  if (words(es) > 55 || words(en) > 55) problems.push('summary longer than 55 words');
  return problems;
}
