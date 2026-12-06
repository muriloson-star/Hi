// Preview QA: status, Liquid errors, broken images, overflow and stale brand text on every page, desktop + mobile.
// Products must be Active/Unlisted and pages published for the preview to render them. Run: node qa.js
const { chromium } = require('playwright');
const paths = ['/', '/products/filtered-shower-head', '/products/replacement-cartridge', '/pages/our-story', '/pages/questions', '/pages/get-in-touch', '/pages/shipping', '/pages/returns', '/pages/privacy', '/pages/terms', '/cart'];
(async () => {
  const b = await chromium.launch();
  for (const vw of [[1440, 900], [390, 844]]) {
    const p = await b.newPage({ viewport: { width: vw[0], height: vw[1] } });
    for (const path of paths) {
      const r = await p.goto('https://enerzen.us' + path + '?preview_theme_id=190871208240', { waitUntil: 'load', timeout: 60000 });
      for (let y = 0; y < 14000; y += 900) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(40); }
      await p.waitForTimeout(500);
      const res = await p.evaluate(() => ({
        liquid: (document.body.innerText.match(/Liquid error[^\n]*/g) || []).length,
        alder: (document.body.innerText.match(/Alder/gi) || []).length,
        broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.src).map(i => i.src.slice(-50)),
        overflow: document.documentElement.scrollWidth > window.innerWidth,
        title: document.title,
      }));
      console.log(vw[0], r.status(), path, JSON.stringify(res));
    }
    await p.close();
  }
  await b.close();
})();
