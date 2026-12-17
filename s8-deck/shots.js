const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/index.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const n=await p.evaluate(()=>document.querySelectorAll('section').length);
for(let i=0;i<n;i++){const el=(await p.$$('section'))[i];await el.screenshot({path:`/tmp/claude-0/s/065224364177/scratchpad/sl_${String(i+1).padStart(2,'0')}.png`});}
await b.close();})();
