// The house style for the name IdEA (Revista IdEA, Diálogos IdEA): the "d" in italic.
// After each build, this goes through the finished pages and wraps that "d" in
// <i class="idea-d">, only in visible text: never inside tags, the page's <head> (tab title,
// descriptions for search engines and shared links), scripts, styles or drawings.
// Inside text that is already italic, the CSS sets the "d" upright, so the contrast survives.
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SKIP = ['head', 'script', 'style', 'svg', 'title', 'textarea'];
export function italicizeIdEA(html) {
  const parts = html.split(/(<[^>]+>)/);
  const open = Object.fromEntries(SKIP.map((t) => [t, 0]));
  for (let i = 0; i < parts.length; i++) {
    const p = parts[i];
    if (p.startsWith('<')) {
      const m = p.match(/^<(\/?)([a-zA-Z0-9]+)/);
      if (m && m[2].toLowerCase() in open && !p.endsWith('/>')) open[m[2].toLowerCase()] += m[1] ? -1 : 1;
      continue;
    }
    if (Object.values(open).some((n) => n > 0)) continue;
    parts[i] = p.replace(/\bIdEA\b/g, 'I<i class="idea-d">d</i>EA');
  }
  return parts.join('');
}
async function* htmlFiles(dir) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (e.isDirectory()) yield* htmlFiles(p);
    else if (e.name.endsWith('.html')) yield p;
  }
}
export default function ideaItalic() {
  return {
    name: 'idea-italic',
    hooks: {
      'astro:build:done': async ({ dir }) => {
        for await (const f of htmlFiles(fileURLToPath(dir))) {
          const html = await readFile(f, 'utf8'); const out = italicizeIdEA(html);
          if (out !== html) await writeFile(f, out);
        }
      },
    },
  };
}
