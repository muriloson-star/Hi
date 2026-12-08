// Render mockups/html/*.svg to mockups/*.jpg (2x for product photos)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const dir = path.join(__dirname, '..', 'mockups', 'html'); const out = path.join(__dirname, '..', 'mockups');
(async () => { const b = await chromium.launch(); const f = process.argv[2] || '';
  for (const file of fs.readdirSync(dir).filter(n => n.endsWith('.svg') && n.includes(f))) {
    const svg = fs.readFileSync(path.join(dir, file), 'utf8'); const [, w, h] = svg.match(/width="(\d+)" height="(\d+)"/);
    const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
    await p.setContent(`<html><body style="margin:0">${svg}</body></html>`); await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(out, file.replace('.svg', '.jpg')), type: 'jpeg', quality: 90 }); await p.close(); console.log(file);
  } await b.close(); })();
