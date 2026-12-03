const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const u of ['https://m.entertain.naver.com/ranking','https://m.news.naver.com/rankingList']){
await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000}).catch(()=>{});await p.waitForTimeout(3500);
const t=await p.evaluate(()=>[...document.querySelectorAll('a')].map(a=>[a.innerText.replace(/\s+/g,' ').trim(),a.href]).filter(x=>x[0].length>14&&/article/.test(x[1])));
const seen=new Set();console.log('== '+u);for(const x of t){if(seen.has(x[0]))continue;seen.add(x[0]);console.log(x[0].slice(0,90)+' | '+x[1])}}
await b.close()})();
