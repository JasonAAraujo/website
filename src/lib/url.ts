// Adds the site's base address to a path, e.g. '/acerca/' -> '/website/acerca/'.
// (The base disappears in Stage 5, when the site moves to ieamontevideo.org.)
const base = import.meta.env.BASE_URL.replace(/\/$/, '');
export const url = (path: string) => base + path;

// "15 de noviembre de 2024" / "November 15, 2024"
export const formatDate = (date: Date, lang: 'es' | 'en') =>
  new Intl.DateTimeFormat(lang === 'es' ? 'es-UY' : 'en-US', { dateStyle: 'long', timeZone: 'UTC' }).format(date);
