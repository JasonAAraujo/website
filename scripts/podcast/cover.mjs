// The cover of the podcast Diálogos IdEA for podcast apps (Spotify, Apple Podcasts…):
// a square 3000 × 3000 image (Apple accepts 1400 to 3000) with the name in large letters, readable
// as a small thumbnail, over the voices drawing (src/assets/illustrations/podcast-cover-art.svg).
// It also makes the preview image shown when the Podcast page is shared (public/og/podcast.png,
// 1200 × 630). The words are the same in every language. Needs Playwright: node scripts/podcast/cover.mjs
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const art = readFileSync('src/assets/illustrations/podcast-cover-art.svg', 'utf8');
// the Institute's logo: the stacked IdEA mark with the full name (made by scripts/brand/make-logo.py)
const lockup = readFileSync('src/assets/brand/idea-lockup.es.svg', 'utf8');
const mark = readFileSync('src/assets/brand/idea-mark.svg', 'utf8');
const signature = (h) => lockup.replace('<svg', `<svg style="height:${h}px;width:auto;display:block"`);
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,500;0,600;1,500&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box} body{width:1000px;height:1000px;position:relative;font-family:'Inter Tight',sans-serif;color:#111}
.art{position:absolute;inset:0} .art svg{width:100%;height:100%;display:block}
.label{position:absolute;left:70px;top:76px;font-family:'IBM Plex Mono',monospace;font-size:26px;letter-spacing:.18em;color:#6b6b66}
h1{position:absolute;left:62px;top:130px;font-weight:500;font-size:178px;line-height:.92;letter-spacing:-.04em}
h1 span{color:#C8102E} h1 i{font-style:italic}
.by{position:absolute;left:58px;bottom:44px;padding:12px 16px 12px 12px;background:#F4F4F0}   /* the voices pass behind the logo */
</style></head><body>
<div class="art">${art}</div>
<div class="label">PODCAST</div>
<h1>Diálogos<br>I<i>d</i>EA<span>.</span></h1>
<div class="by">${signature(82)}</div>
</body></html>`;
const browser = await chromium.launch();
const tab = await browser.newPage({ viewport: { width: 1000, height: 1000 }, deviceScaleFactor: 3 });
await tab.setContent(html, { waitUntil: 'networkidle' });
await tab.evaluate(() => document.fonts.ready);
await tab.screenshot({ path: 'src/assets/podcast/dialogos-idea-cover.png' });

// the preview card for shared links: the name on the left, the voices weaving together on the right
const voices = readFileSync('src/assets/illustrations/podcast-voices.svg', 'utf8');
const card = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,500;0,600;1,500&family=Inter:wght@400&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box} body{width:1200px;height:630px;display:flex;background:#fff;font-family:Inter,sans-serif;color:#111}
.text{width:630px;padding:64px 0 52px 64px;display:flex;flex-direction:column}
.label{font-family:'IBM Plex Mono',monospace;font-size:20px;letter-spacing:.18em;color:#6b6b66}
h1{font-family:'Inter Tight';font-weight:500;font-size:96px;line-height:.95;letter-spacing:-.04em;margin-top:28px} h1 span{color:#C8102E} h1 i{font-style:italic}
p{font-size:23px;line-height:1.35;color:#6b6b66;margin-top:28px;max-width:500px}
.by{margin-top:auto}
.cover{width:570px;height:630px;background:#F4F4F0;overflow:hidden} .cover svg{width:100%;height:100%;display:block}
</style></head><body>
<div class="text"><div class="label">PODCAST</div><h1>Diálogos<br>I<i>d</i>EA<span>.</span></h1>
<p>Un podcast del Instituto de Estudios Avanzados de Montevideo · A podcast from the Institute for Advanced Studies of Montevideo</p>
<div class="by">${mark.replace('<svg', '<svg style="height:72px;width:auto;display:block"')}</div></div>
<div class="cover">${voices}</div></body></html>`;
const cardTab = await browser.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });   // the red voice fully drawn
await cardTab.setContent(card, { waitUntil: 'networkidle' });
await cardTab.evaluate(() => document.fonts.ready);
await cardTab.screenshot({ path: 'public/og/podcast.png' });
await browser.close();
