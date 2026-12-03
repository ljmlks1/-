const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('https://m.search.naver.com/search.naver?where=m_news&query='+encodeURIComponent(process.argv[2])+'&sort=1',{waitUntil:'domcontentloaded',timeout:40000}).catch(()=>{});await p.waitForTimeout(3000);
const t=await p.evaluate(()=>[...document.querySelectorAll('a')].map(a=>a.href).filter(h=>/n\.news\.naver\.com|entertain\.naver\.com/.test(h)));
console.log([...new Set(t)].slice(0,12).join('\n'));await b.close()})();
