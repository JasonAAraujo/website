// Makes the PNG browser icons from public/favicon.svg (made by scripts/brand/make-logo.py):
// public/favicon-32.png (browser tab) and public/apple-touch-icon.png (180 × 180, phone home screen).
// Needs Playwright (a tool that drives a browser): node scripts/brand/favicons.mjs
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');   // finds a globally installed Playwright
import { readFileSync } from 'node:fs';

const svg = readFileSync('public/favicon.svg', 'utf8');
const browser = await chromium.launch();
for (const [file, px, square] of [['public/favicon-32.png', 32, false], ['public/apple-touch-icon.png', 180, true]]) {
  const tab = await browser.newPage({ viewport: { width: px, height: px } });
  // Phones round the corners themselves, so the home-screen icon is a full square.
  const art = square ? svg.replace(/rx="\d+"/, 'rx="0"') : svg;
  await tab.setContent(`<html><body style="margin:0;background:transparent">${art.replace('<svg ', `<svg width="${px}" height="${px}" `)}</body></html>`);
  await tab.screenshot({ path: file, omitBackground: true });
  await tab.close();
}
await browser.close();
console.log('wrote public/favicon-32.png, public/apple-touch-icon.png');
