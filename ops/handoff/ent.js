const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const u of process.argv.slice(2)){await p.goto(u,{waitUntil:'domcontentloaded',timeout:45000});await p.waitForTimeout(2500);
const t=await p.evaluate(()=>{const a=document.querySelector('#dic_area, ._article_content, article');return a?a.innerText:document.body.innerText.slice(0,3000)});console.log('=====',u);console.log(t.slice(0,3000));}
await b.close();})();
