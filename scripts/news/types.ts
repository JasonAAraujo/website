// Shapes of the data the news robot passes between its steps.

export type Lang = 'es' | 'en';

/** One headline found in a feed, before any checking. */
export interface Candidate {
  id: string;            // short id given to Claude, e.g. "c17"
  headline: string;      // as published by the outlet
  headlineLang: Lang;
  outlet: string;
  url: string;           // link to the article (Google News links are resolved first)
  published: string;     // ISO date
  teaser: string;        // the outlet's own short description from its feed, if any
  sourceText: string;    // ONLY the outlet's own descriptions: feed teaser and/or page description
}

/** What Claude proposes for one selected item (checked before use). */
export interface Proposal {
  id: string;
  themes: string[];
  sentences: { es: string; en: string; evidence: string[] }[];
  reason: string;
}

/** One item as stored in src/data/news/YYYY-MM-DD.json and shown on the site. */
export interface NewsItem {
  headline: string;
  headlineLang: Lang;
  outlet: string;
  url: string;
  published: string;
  themes: string[];
  summary_es: string;
  summary_en: string;
}
