// Adds the site's base address to a path, e.g. '/acerca/' -> '/website/acerca/'.
// (Since Stage 5 the site lives at the root of ideamontevideo.org, so there is no base.)
const base = import.meta.env.BASE_URL.replace(/\/$/, '');
export const url = (path: string) => base + path;

// "15 de noviembre de 2024" / "November 15, 2024"
export const formatDate = (date: Date, lang: 'es' | 'en') =>
  new Intl.DateTimeFormat(lang === 'es' ? 'es-UY' : 'en-US', { dateStyle: 'long', timeZone: 'UTC' }).format(date);
