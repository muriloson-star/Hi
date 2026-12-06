const { chromium } = require('playwright'); const fs = require('fs');
const f = n => 'data:font/woff2;base64,' + fs.readFileSync('node_modules/@fontsource/cormorant-garamond/files/cormorant-garamond-latin-' + n + '-normal.woff2').toString('base64');
const css = `@font-face{font-family:CG;font-weight:500;src:url(${f(500)})}@font-face{font-family:CG;font-weight:600;src:url(${f(600)})}html,body{margin:0;background:transparent}`;
const word = (color) => `<div id="x" style="display:inline-block;padding:18px 6px 18px 30px;font:500 112px/1 CG;letter-spacing:.34em;color:${color}">ENERZEN</div>`;
const mono = `<div id="x" style="width:512px;height:512px;background:#141413;display:grid;place-items:center;border-radius:0"><div style="width:388px;height:388px;border:3px solid #B8A27A;border-radius:50%;display:grid;place-items:center;font:500 250px/1 CG;color:#F6F3EE;padding-bottom:22px;box-sizing:border-box">E</div></div>`;
(async()=>{const b=await chromium.launch();
for (const [name,html] of [['wordmark-ink',word('#141413')],['wordmark-ivory',word('#F6F3EE')],['monogram',mono]]){
 const p=await b.newPage({deviceScaleFactor:2}); await p.setContent(`<style>${css}</style>${html}`); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
 const ok=await p.evaluate(()=>document.fonts.check('500 40px CG')); await (await p.$('#x')).screenshot({path:'out/'+name+'.png',omitBackground:true}); console.log(name,ok); await p.close();}
await b.close();})();
