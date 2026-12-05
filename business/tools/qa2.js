const { chromium } = require('playwright');
const BASE='https://enerzen.us';
const PAGES=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch();
  for (const [vp,w,h] of [['d',1440,900],['m',390,844]]) {
    const ctx=await b.newContext({viewport:{width:w,height:h}, deviceScaleFactor:1});
    const p=await ctx.newPage();
    await p.goto(BASE+'/?preview_theme_id=190871208240',{waitUntil:'domcontentloaded'});
    for (const path of PAGES) {
      await p.goto(BASE+path,{waitUntil:'networkidle',timeout:60000}).catch(()=>{});
      const H=await p.evaluate(()=>document.body.scrollHeight);
      for (let y=0;y<H;y+=600){ await p.evaluate(y=>window.scrollTo(0,y),y); await p.waitForTimeout(120); }
      await p.evaluate(()=>{document.querySelectorAll('[data-ar-reveal]').forEach(e=>e.classList.add('is-in')); window.scrollTo(0,0);});
      await p.waitForTimeout(1200);
      const name=(path.replace(/[\/?=&]/g,'_')||'_home');
      const total=await p.evaluate(()=>document.body.scrollHeight);
      const n=Math.min(8,Math.ceil(total/h));
      for(let i=0;i<n;i++){ await p.evaluate(y=>window.scrollTo(0,y),i*h); await p.waitForTimeout(250); await p.screenshot({path:`qa2/${vp}${name}_${i}.png`}); }
      const broken=await p.evaluate(()=>[...document.images].filter(i=>i.complete && i.naturalWidth===0).map(i=>i.src.slice(0,90)));
      console.log(vp,path,'h=',total,'shots=',n,'brokenImgs=',JSON.stringify(broken));
    }
    await ctx.close();
  }
  await b.close();
})();
