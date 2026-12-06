// Screenshot one preview page. Usage: node shot.js <path> <name> <width> <height> <fullPage 0|1>
const { chromium } = require('playwright');
(async () => {
  const [,, path, name, w, h, full] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  await p.goto('https://enerzen.us' + path + (path.includes('?')?'&':'?') + 'preview_theme_id=190871208240', { waitUntil: 'networkidle', timeout: 60000 });
  await p.addStyleTag({ content: '#preview-bar-iframe,#PBarNextFrameWrapper{display:none!important}' });
  for (let y = 0; y < 20000; y += 600) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(80); }
  await p.evaluate(() => { document.querySelectorAll('[data-ar-reveal]').forEach(e => e.classList.add('is-in')); window.scrollTo(0, 0); });
  await p.waitForTimeout(1200);
  const info = await p.evaluate(() => ({ h: getComputedStyle(document.querySelector('h1,h2')).fontFamily, b: getComputedStyle(document.body).fontFamily, err: document.body.innerText.match(/Liquid error[^\n]*/g) }));
  console.log(JSON.stringify(info));
  await p.screenshot({ path: `out_${name}.png`, fullPage: full === '1' });
  await b.close();
})();
