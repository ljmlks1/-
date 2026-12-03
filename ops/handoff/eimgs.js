const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const u of process.argv.slice(2)){try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000}).catch(()=>{});await p.waitForTimeout(2500);
const l=await p.evaluate(()=>[...document.querySelectorAll('img')].map(i=>{let c='';let e=i;for(let k=0;k<4&&e;k++){e=e.parentElement;if(e&&e.innerText&&e.innerText.trim().length>5){c=e.innerText;break}}return [i.currentSrc||i.src,i.naturalWidth,i.naturalHeight,c.replace(/\s+/g,' ').slice(0,110)]}).filter(x=>/imgnews|pstatic/.test(x[0])&&x[1]>=500));
l.forEach(x=>console.log(u.split('article/')[1]+' | '+x.join(' | ')));}catch(e){}}
await b.close()})();
