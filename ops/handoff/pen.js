const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto(process.argv[2]||'https://www.dhlottery.co.kr/',{waitUntil:'domcontentloaded',timeout:60000}).catch(e=>{});await p.waitForTimeout(6000);
const t=(await p.evaluate(()=>document.body.innerText)).replace(/\n+/g,' ');console.log(t);await b.close()})();
