const { chromium } = require('playwright');
const shots = JSON.parse(process.argv[2]);
(async()=>{
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'] });
  for (const s of shots) {
    const p = await b.newPage({ viewport: { width: s.w, height: s.h } });
    p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type()==='error') console.log('CERR', m.text()); });
    await p.goto(`http://127.0.0.1:8765/render.html?shot=${s.shot}&finish=${s.finish||'gunmetal'}&bg=${s.bg||'ivory'}&w=${s.w}&h=${s.h}`);
    await p.waitForFunction(() => window.__done === true, null, { timeout: 120000 });
    await (await p.$('#stage')).screenshot({ path: `out/${s.name}.png` });
    console.log('ok', s.name); await p.close();
  }
  await b.close();
})();
