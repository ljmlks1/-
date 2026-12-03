const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'});
const sites=[['디시 힛갤','https://gall.dcinside.com/board/lists/?id=hit','a[href*="board/view"]'],['디시 실베','https://gall.dcinside.com/board/lists/?id=dcbest','a[href*="board/view"]'],['네이트판','https://pann.nate.com/talk/ranking','a[href*="/talk/"]'],['인스티즈','https://www.instiz.net/pt','a[href*="/pt/"]']];
for(const [n,u,sel] of sites){try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000});await p.waitForTimeout(2500);
const t=await p.evaluate(s=>[...document.querySelectorAll(s)].map(a=>[a.innerText.replace(/\s+/g,' ').trim(),a.href]).filter(x=>x[0].length>8&&x[0].length<90),sel);
const seen=new Set();console.log('== '+n);let c=0;for(const x of t){if(seen.has(x[0]))continue;seen.add(x[0]);console.log(x[0]+' | '+x[1]);if(++c>=25)break}}catch(e){console.log('ERR',n,e.message)}}
await b.close()})();
