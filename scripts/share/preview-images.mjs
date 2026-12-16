// Makes the images shown when a page of the site is shared (WhatsApp, LinkedIn, X, email):
// public/og/iea-es.png and public/og/iea-en.png, 1200 × 630, with the logo, the opening line and
// the Palacio Salvo drawing. Run again after changing the opening line or the homepage drawing.
// Needs Playwright (a tool that drives a browser): node scripts/share/preview-images.mjs
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');   // loaded this way so a globally installed Playwright is found
import { readFileSync } from 'node:fs';

const T = {
  es: ['Pensar los problemas de nuestro tiempo.', 'Una comunidad internacional de investigación.', 'Instituto de Estudios Avanzados de Montevideo', 'Montevideo · Los Ángeles'],
  en: ['Thinking through the problems of our time.', 'An international research community.', 'Institute for Advanced Studies of Montevideo', 'Montevideo · Los Angeles'],
};
const logo = readFileSync('src/assets/brand/idea-mark.svg').toString('base64');   // made by scripts/brand/make-logo.py
const page = (lang) => {
  const [title, sub, name, place] = T[lang];
  const svg = readFileSync(`src/assets/illustrations/hero-salvo.${lang}.svg`, 'utf8');
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box} body{width:1200px;height:630px;background:#fff;font-family:Inter,sans-serif;color:#111;display:flex}
.text{width:640px;padding:56px 0 48px 64px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:16px} .brand img{height:72px;width:auto}
.brand b{font-family:'Inter Tight';font-weight:600;font-size:28px;letter-spacing:-.02em}
h1{font-family:'Inter Tight';font-weight:500;font-size:58px;line-height:1.04;letter-spacing:-.03em;margin-top:64px;text-wrap:balance}
p{font-size:24px;line-height:1.3;color:#6b6b66;margin-top:20px}
.foot{margin-top:auto;font-size:18px;color:#6b6b66}
.art{width:560px;height:630px;background:#F4F4F0;overflow:hidden} .art svg{width:100%;height:100%;display:block}
</style></head><body>
<div class="text"><div class="brand"><img src="data:image/svg+xml;base64,${logo}"><b>IEA Montevideo</b></div>
<h1>${title}</h1><p>${sub}</p><div class="foot">${name}<br>ieamontevideo.org · ${place}</div></div>
<div class="art">${svg}</div></body></html>`;
};
const browser = await chromium.launch();
const tab = await browser.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });
for (const lang of ['es', 'en']) {
  await tab.setContent(page(lang), { waitUntil: 'networkidle' });
  await tab.evaluate(() => document.fonts.ready);
  await tab.screenshot({ path: `public/og/iea-${lang}.png` });
}
await browser.close();
