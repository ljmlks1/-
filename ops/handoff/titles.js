const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const u of process.argv.slice(2)){try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000});await p.waitForTimeout(1500);
const t=await p.evaluate(()=>{const h=document.querySelector('h2, .NewsEndMain_article_title, title');const d=document.querySelector('[class*=date], .date');return (h?h.innerText:document.title)+' | '+(d?d.innerText:'')});console.log(u.split('article/')[1],'|',t.replace(/\s+/g,' ').slice(0,150))}catch(e){console.log(u,'ERR')}}
await b.close()})();
