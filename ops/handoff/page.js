const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto(process.argv[2],{waitUntil:'domcontentloaded',timeout:45000}).catch(e=>{});await p.waitForTimeout(4000);
console.log((await p.evaluate(()=>(document.querySelector('main')||document.body).innerText)).slice(0,6000));await b.close()})();
