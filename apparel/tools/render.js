// Render every SVG in apparel/designs to a transparent PNG (print file) and a small preview on a swatch.
// Usage: node render.js [filter]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const dir = path.join(__dirname, '..', 'designs'); const out = path.join(dir, 'png'); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const f = process.argv[2] || '';
  for (const file of fs.readdirSync(dir).filter(n => n.endsWith('.svg') && n.includes(f))) {
    const svg = fs.readFileSync(path.join(dir, file), 'utf8');
    const [, w, h] = svg.match(/width="(\d+)" height="(\d+)"/);
    const p = await b.newPage({ viewport: { width: +w, height: +h } });
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(out, file.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: +w, height: +h } });
    await p.close(); console.log(file);
  }
  await b.close();
})();
