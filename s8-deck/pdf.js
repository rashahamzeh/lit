const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/index.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'LIT_Season8_Sponsorship_Deck.pdf',width:'1920px',height:'1080px',printBackground:true});
for(const i of [0,1,2,13,14]){await p.evaluate(i=>window.scrollTo(0,i*1080),i);}
await p.screenshot({path:'/tmp/claude-0/s/065224364177/scratchpad/full.png',fullPage:true});await b.close();})();
