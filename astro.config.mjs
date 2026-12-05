// Site settings: the site's address on the internet.
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://ieamontevideo.org',
  // Pages of the earlier program axes (until December 2026) forward to the closest new page,
  // so old links keep working.
  redirects: {
    '/investigacion/historia-cultural': '/investigacion/',
    '/investigacion/categorias-culturales': '/investigacion/conceptos-y-experiencias/',
    '/investigacion/experiencia-cultural': '/investigacion/conceptos-y-experiencias/',
    '/investigacion/antropocentrismo': '/investigacion/ser-humano/',
    '/en/research/cultural-history': '/en/research/',
    '/en/research/cultural-categories': '/en/research/concepts-and-experiences/',
    '/en/research/cultural-experience': '/en/research/concepts-and-experiences/',
    '/en/research/anthropocentrism': '/en/research/being-human/',
  },
});
