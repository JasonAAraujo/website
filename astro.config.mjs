// Site settings: the site's address on the internet.
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import ideaItalic from './src/lib/idea-italic.mjs';

// Old addresses that forward to new pages (below); they stay out of the sitemap.
const redirects = {
    '/investigacion/historia-cultural': '/investigacion/',
    '/investigacion/categorias-culturales': '/investigacion/conceptos-y-experiencias/',
    '/investigacion/experiencia-cultural': '/investigacion/conceptos-y-experiencias/',
    '/investigacion/antropocentrismo': '/investigacion/ser-humano/',
    '/en/research/cultural-history': '/en/research/',
    '/en/research/cultural-categories': '/en/research/concepts-and-experiences/',
    '/en/research/cultural-experience': '/en/research/concepts-and-experiences/',
    '/en/research/anthropocentrism': '/en/research/being-human/',
};

export default defineConfig({
  site: 'https://ideamontevideo.org',
  // Pages of the earlier program axes (until December 2026) forward to the closest new page,
  // so old links keep working.
  redirects,
  // A list of all pages for search engines (sitemap-index.xml), without the 'not found' page
  // and the forwarding addresses.
  // ideaItalic: the "d" of IdEA in italic in all visible text (src/lib/idea-italic.mjs).
  integrations: [ideaItalic(), sitemap({ filter: (page) => !page.endsWith('/404/') && !Object.keys(redirects).some((r) => page.endsWith(r + '/')) })],
});
