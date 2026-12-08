// The cover of the podcast Diálogos IdEA for podcast apps (Spotify, Apple Podcasts…):
// a square 3000 × 3000 image (Apple accepts 1400 to 3000) with the name in large letters, readable
// as a small thumbnail, over the voices drawing (src/assets/illustrations/podcast-cover-art.svg).
// The words are the same in every language. Needs Playwright: node scripts/podcast/cover.mjs
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const art = readFileSync('src/assets/illustrations/podcast-cover-art.svg', 'utf8');
const logo = readFileSync('src/assets/brand/logo-iea.png').toString('base64');
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box} body{width:1000px;height:1000px;position:relative;font-family:'Inter Tight',sans-serif;color:#111}
.art{position:absolute;inset:0} .art svg{width:100%;height:100%;display:block}
.label{position:absolute;left:70px;top:76px;font-family:'IBM Plex Mono',monospace;font-size:26px;letter-spacing:.18em;color:#6b6b66}
h1{position:absolute;left:62px;top:130px;font-weight:500;font-size:178px;line-height:.92;letter-spacing:-.04em}
h1 span{color:#C8102E}
.by{position:absolute;left:70px;bottom:62px;display:flex;align-items:center;gap:18px;font-weight:600;font-size:34px;letter-spacing:-.01em}
.by img{width:64px;height:64px}
</style></head><body>
<div class="art">${art}</div>
<div class="label">PODCAST</div>
<h1>Diálogos<br>IdEA<span>.</span></h1>
<div class="by"><img src="data:image/png;base64,${logo}">IEA Montevideo</div>
</body></html>`;
const browser = await chromium.launch();
const tab = await browser.newPage({ viewport: { width: 1000, height: 1000 }, deviceScaleFactor: 3 });
await tab.setContent(html, { waitUntil: 'networkidle' });
await tab.evaluate(() => document.fonts.ready);
await tab.screenshot({ path: 'src/assets/podcast/dialogos-idea-cover.png' });
await browser.close();
