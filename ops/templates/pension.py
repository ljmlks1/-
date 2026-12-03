#!/usr/bin/env python3
"""주간 연금복권720+ 당첨번호 캐러셀 (2장). 사용자 지시 2026-11-29.
사용: python3 pension.py outdir [brand]
데이터: 네이버 검색 '연금복권 <회차>회 당첨번호'(동행복권 데이터 제공 위젯)를 Playwright로 열어 파싱.
"""
import json, re, sys, subprocess, pathlib, tempfile, datetime
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build import BR, uri, fonts

FETCH = r"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('https://m.search.naver.com/search.naver?query='+encodeURIComponent(process.argv[2]),{waitUntil:'domcontentloaded',timeout:60000}).catch(e=>{});await p.waitForTimeout(4000);
console.log((await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' '));await b.close()})();"""

def fetch(draw=None):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f:
        f.write(FETCH); js = f.name
    q = f'연금복권 {draw}회 당첨번호' if draw else '연금복권 당첨번호'
    for _ in range(4):
        t = subprocess.run(['node', js, q], capture_output=True, text=True, timeout=120).stdout
        m = re.search(r'(\d{3,4})회차 \((\d{4}\.\d\d\.\d\d)\.\).*?1등 (\d)조 ((?:\d ){5}\d).*?보너스 각조 ((?:\d ){5}\d)', t)
        if m:
            return {'draw': int(m[1]), 'date': m[2], 'jo': int(m[3]), 'nums': m[4].split(), 'bonus': m[5].split()}
    raise SystemExit('연금복권 결과 파싱 실패')

COL = ['#e8524a', '#f5a623', '#f7d046', '#5ec269', '#4a90e2', '#9b59b6']
def ball(d, i, size):
    return f'<span class=ball style="width:{size}px;height:{size}px;font-size:{int(size*.5)}px;background:{COL[i]}">{d}</span>'

def build(outdir, brand='humor', data=None):
    cur = data or fetch(); b = BR[brand]; out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    y, mo, d = cur['date'].split('.'); date = f"{int(mo)}월 {int(d)}일"
    css = fonts() + f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000;font-family:NSKR,sans-serif}}
    .card{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#151716;color:#fff;text-align:center}}
    .acc{{color:{b['acc']}}} .ball{{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;color:#fff;font-weight:800;text-shadow:0 2px 4px rgba(0,0,0,.35)}}
    .jo{{display:inline-flex;align-items:center;justify-content:center;border-radius:24px;background:#fff;color:#151515;font-weight:800}}
    .tag{{display:inline-block;background:#ffd83d;color:#151515;font-size:30px;font-weight:700;padding:8px 18px;border-radius:4px}}
    .foot{{position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:#a8aaa9}}
    .foot img{{height:56px}} .row{{display:flex;justify-content:center;align-items:center;gap:16px}}"""
    foot = lambda i: f'<div class=foot><span>출처 · 동행복권</span><span>{i:02d}/02</span><img src="{uri(b["logoS"])}"></div>'
    main = ''.join(ball(n, i, 118) for i, n in enumerate(cur['nums']))
    bon = ''.join(ball(n, i, 96) for i, n in enumerate(cur['bonus']))
    c1 = f"""<div class=card><div style="position:absolute;top:130px;left:0;right:0"><span class=tag>{date} 목요일 추첨</span>
    <div style="font-size:84px;font-weight:800;margin-top:36px;letter-spacing:-2px">연금복권720+ <span class=acc>{cur['draw']}회</span><br>당첨번호</div></div>
    <div style="position:absolute;top:560px;left:0;right:0;font-size:40px;font-weight:700;color:#bbb">1등</div>
    <div class=row style="position:absolute;top:630px;left:0;right:0"><span class=jo style="width:150px;height:118px;font-size:56px">{cur['jo']}조</span>{main}</div>
    <div style="position:absolute;top:830px;left:0;right:0;font-size:40px;font-weight:700;color:#bbb">보너스 (각 조)</div>
    <div class=row style="position:absolute;top:900px;left:0;right:0">{bon}</div>
    <div style="position:absolute;top:1090px;left:0;right:0;font-size:36px;color:#ddd">몇 자리 맞았는지 <span class=acc>댓글</span>로!</div>{foot(1)}</div>"""
    c2 = f"""<div class=card><div style="position:absolute;top:200px;left:0;right:0;font-size:44px;color:#bbb">연금복권720+ {cur['draw']}회 1등</div>
    <div style="position:absolute;top:290px;left:0;right:0;font-size:120px;font-weight:800;letter-spacing:-3px">월 <span class=acc>700만 원</span></div>
    <div style="position:absolute;top:450px;left:0;right:0;font-size:60px;font-weight:700">× <span class=acc>20년</span> 동안</div>
    <div style="position:absolute;top:560px;left:0;right:0;font-size:36px;color:#ccc">보너스 당첨은 월 100만 원 × 10년</div>
    <div class=row style="position:absolute;top:680px;left:0;right:0;gap:10px"><span class=jo style="width:110px;height:80px;font-size:38px">{cur['jo']}조</span>{''.join(ball(n,i,80) for i,n in enumerate(cur['nums']))}</div>
    <div style="position:absolute;top:880px;left:0;right:0;font-size:38px;font-weight:700">매주 목요일 밤 <span class=acc>당첨번호</span> 바로 알려드려요</div>
    <div style="position:absolute;top:950px;left:0;right:0;font-size:30px;color:#ccc">연금 받고 싶은 친구 태그해 주세요 · {b['handle']}</div>{foot(2)}</div>"""
    html = f"<html><head><meta charset=utf-8><style>{css}</style></head><body>" + ''.join(f'<div id=c{i}>{c}</div>' for i, c in enumerate([c1, c2], 1)) + "</body></html>"
    hp = out / 'cards.html'; hp.write_text(html); slug = f"{brand}-pension-{cur['draw']}"
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1350}}}});
    await p.goto('file://{hp.resolve()}');await p.waitForTimeout(800);
    for(let i=1;i<=2;i++){{await p.locator('#c'+i+' .card').screenshot({{path:'{out.resolve()}/{slug}-'+i+'.jpg',type:'jpeg',quality:92}})}}await b.close()}})();"""
    jp = out / 'render.js'; jp.write_text(js); subprocess.run(['node', str(jp)], check=True); jp.unlink()
    cap = (f"연금복권720+ {cur['draw']}회 당첨번호 ({date} 추첨)\n\n"
           f"1등 {cur['jo']}조 {''.join(cur['nums'])}\n보너스 각조 {''.join(cur['bonus'])}\n\n"
           f"1등은 월 700만 원 × 20년, 보너스는 월 100만 원 × 10년\n\n"
           f"몇 자리 맞았는지 댓글로 남겨 주세요. 매주 목요일 밤 업데이트돼요.\n\n"
           f"#연금복권 #연금복권720 #연금복권{cur['draw']}회 #{b['name']}")
    (out / 'caption.txt').write_text(cap); (out / 'data.json').write_text(json.dumps(cur, ensure_ascii=False))
    print(slug); print(cap)

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'humor', fetch(sys.argv[3]) if len(sys.argv) > 3 else None)
