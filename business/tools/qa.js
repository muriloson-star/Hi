const { chromium } = require('playwright');
const BASE='https://enerzen.us';
const PAGES=['/','/products/alder-rain-filtered-shower-head','/products/alder-rain-replacement-cartridge','/pages/about-alder-rain','/pages/faq-alder-rain','/pages/contact-alder-rain','/pages/shipping-alder-rain','/pages/returns-alder-rain','/pages/privacy-alder-rain','/pages/terms-alder-rain','/cart'];
(async()=>{
  const b=await chromium.launch();
  const report=[]; const links=new Set();
  for (const [vp,w,h] of [['desktop',1440,900],['mobile',390,844]]) {
    const ctx=await b.newContext({viewport:{width:w,height:h}, deviceScaleFactor:1});
    const p=await ctx.newPage();
    const errs=[]; p.on('console',m=>{ if(m.type()==='error') errs.push(m.text().slice(0,160)); }); p.on('pageerror',e=>errs.push('PAGEERR '+e.message.slice(0,160)));
    await p.goto(BASE+'/?preview_theme_id=190871208240',{waitUntil:'domcontentloaded'});
    for (const path of PAGES) {
      errs.length=0;
      const r=await p.goto(BASE+path,{waitUntil:'networkidle',timeout:60000}).catch(e=>null);
      await p.evaluate(()=>{document.querySelectorAll('[data-ar-reveal]').forEach(e=>e.classList.add('is-in'));});
      await p.waitForTimeout(500);
      const info=await p.evaluate(()=>({title:document.title.trim(), h1:[...document.querySelectorAll('h1')].map(e=>e.innerText.trim()).slice(0,2), liquidErr:(document.body.innerText.match(/Liquid error[^\n]*/g)||[]).slice(0,3), theme:(window.Shopify&&Shopify.theme&&Shopify.theme.id)||null, links:[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')), enerzen:(document.body.innerText.match(/ener ?zen/ig)||[]).length, hoverflow: document.documentElement.scrollWidth>window.innerWidth}));
      info.links.forEach(l=>links.add(l));
      const fn=`qa/${vp}${path.replace(/\//g,'_')||'_home'}.png`;
      await p.screenshot({path:fn, fullPage:true});
      report.push({vp,path,status:r&&r.status(),title:info.title,h1:info.h1,theme:info.theme,liquidErr:info.liquidErr,enerzen:info.enerzen,hOverflow:info.hoverflow,consoleErrors:[...errs].slice(0,5)});
    }
    await ctx.close();
  }
  require('fs').writeFileSync('qa/report.json',JSON.stringify({report,links:[...links]},null,1));
  await b.close();
})();
