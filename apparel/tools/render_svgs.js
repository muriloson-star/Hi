// Render every .svg in a folder to .png (deviceScaleFactor 2). Usage: node tools/render_svgs.js <dir>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2]; const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8');
    const m = svg.match(/width=['"]([\d.]+)['"] height=['"]([\d.]+)['"]/);
    await p.setViewportSize({ width: Math.ceil(+m[1]), height: Math.ceil(+m[2]) });
    await p.goto('file://' + path.resolve(dir, f)); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(dir, f.replace('.svg', '.png')) }); console.log('rendered', f);
  }
  await b.close();
})();
