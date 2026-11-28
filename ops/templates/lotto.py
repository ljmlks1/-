#!/usr/bin/env python3
"""주간 로또 당첨번호 캐러셀 (간단 3장: 번호 / 1등 정보+최근 회차 / 엔드).
사용: python3 lotto.py outdir [brand]   (brand 기본 humor)
데이터: 동행복권 메인(www.dhlottery.co.kr)을 Playwright로 열어 최근 5회차 결과를 파싱.
"""
import json, sys, subprocess, pathlib, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build import BR, uri, fonts

FETCH = r"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('https://www.dhlottery.co.kr/',{waitUntil:'domcontentloaded',timeout:60000}).catch(e=>{});await p.waitForTimeout(6000);
const t=(await p.evaluate(()=>document.body.innerText)).replace(/\n+/g,' ');
const re=/(\d{4})회 (\d{4}\.\d\d\.\d\d) ((?:\d{1,2} ){7})1등 당첨금 ([\d.,]+) 억원 \((\d+)명\/([\d.]+)억\)/g;let m,o={};
while(m=re.exec(t)){const n=m[3].trim().split(' ').map(Number);o[m[1]]={draw:+m[1],date:m[2],nums:n.slice(0,6),bonus:n[6],total_eok:m[4],winners:+m[5],per_eok:m[6]}}
console.log(JSON.stringify(Object.values(o).sort((a,b)=>a.draw-b.draw)));await b.close()})();"""

def fetch():
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f:
        f.write(FETCH); js = f.name
    for _ in range(4):
        out = subprocess.run(['node', js], capture_output=True, text=True, timeout=150).stdout.strip().splitlines()
        data = json.loads(out[-1]) if out else []
        if data: return data
    raise SystemExit('동행복권 결과 파싱 실패')

def color(n):
    return '#fbc400' if n <= 10 else '#69c8f2' if n <= 20 else '#ff7272' if n <= 30 else '#aaaaaa' if n <= 40 else '#b0d840'

def ball(n, size):
    return f'<span class=ball style="width:{size}px;height:{size}px;font-size:{int(size*.46)}px;background:{color(n)}">{n}</span>'

def build(outdir, brand='humor', data=None):
    data = data or fetch()
    cur = data[-1]; b = BR[brand]; out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    y, mo, d = cur['date'].split('.')
    date = f"{int(mo)}월 {int(d)}일"
    balls = ''.join(ball(n, 120) for n in cur['nums'])
    css = fonts() + f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000;font-family:NSKR,sans-serif}}
    .card{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#151716;color:#fff;text-align:center}}
    .acc{{color:{b['acc']}}} .ball{{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;color:#fff;font-weight:800;text-shadow:0 2px 4px rgba(0,0,0,.35);box-shadow:inset -6px -8px 0 rgba(0,0,0,.12)}}
    .tag{{display:inline-block;background:#ffd83d;color:#151515;font-size:30px;font-weight:700;padding:8px 18px;border-radius:4px}}
    .foot{{position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:#a8aaa9}}
    .foot img{{height:56px}}
    .row{{display:flex;justify-content:center;align-items:center;gap:18px}}
    table{{margin:0 auto;border-collapse:collapse;font-size:30px}} td{{padding:14px 10px;border-bottom:1px solid #333}}"""
    foot = lambda i: f'<div class=foot><span>출처 · 동행복권</span><span>{i:02d}/03</span><img src="{uri(b["logoS"])}"></div>'
    c1 = f"""<div class=card><div style="position:absolute;top:150px;left:0;right:0"><span class=tag>{date} 토요일 추첨</span>
    <div style="font-size:92px;font-weight:800;margin-top:40px;letter-spacing:-2px">로또 <span class=acc>{cur['draw']}회</span><br>당첨번호</div></div>
    <div class=row style="position:absolute;top:640px;left:0;right:0">{balls}</div>
    <div class=row style="position:absolute;top:820px;left:0;right:0;font-size:40px;font-weight:700;gap:22px"><span style="color:#aaa">보너스</span>{ball(cur['bonus'],110)}</div>
    <div style="position:absolute;top:1020px;left:0;right:0;font-size:36px;color:#ddd">내 번호 몇 개 맞았는지 <span class=acc>댓글</span>로!</div>{foot(1)}</div>"""
    rows = ''.join(f"<tr><td style='color:#aaa'>{r['draw']}회</td><td>{''.join(ball(n,54) + ' ' for n in r['nums'])}+ {ball(r['bonus'],54)}</td><td style='color:#aaa;font-size:26px'>{r['winners']}명</td></tr>" for r in reversed(data[:-1][-4:]))
    c2 = f"""<div class=card><div style="position:absolute;top:120px;left:0;right:0;font-size:40px;color:#bbb">{cur['draw']}회 1등</div>
    <div style="position:absolute;top:190px;left:0;right:0;font-size:110px;font-weight:800;letter-spacing:-3px"><span class=acc>{cur['winners']}명</span></div>
    <div style="position:absolute;top:340px;left:0;right:0;font-size:52px;font-weight:700">1인당 약 <span class=acc>{cur['per_eok']}억 원</span></div>
    <div style="position:absolute;top:420px;left:0;right:0;font-size:30px;color:#999">1등 총 당첨금 {cur['total_eok']}억 원 · 세전 기준</div>
    <div style="position:absolute;top:560px;left:0;right:0;font-size:34px;font-weight:700;color:#ddd">최근 당첨번호</div>
    <div style="position:absolute;top:630px;left:0;right:0"><table>{rows}</table></div>{foot(2)}</div>"""
    c3 = f"""<div class=card><div style="position:absolute;top:330px;left:0;right:0"><img src="{uri(b['logoL'])}" style="width:{b['logoSize']}px"></div>
    <div style="position:absolute;top:560px;left:0;right:0;font-size:58px;font-weight:700">매주 토요일 밤<br><span class=acc>로또 당첨번호</span> 알려드려요</div>
    <div style="position:absolute;top:780px;left:0;right:0;font-size:34px;color:#ccc">이번 주 같이 산 친구 태그해 주세요</div>
    <div style="position:absolute;top:880px;left:0;right:0;font-size:26px;color:#999">{b['handle']}</div>{foot(3)}</div>"""
    html = f"<html><head><meta charset=utf-8><style>{css}</style></head><body>" + ''.join(f'<div id=c{i}>{c}</div>' for i, c in enumerate([c1, c2, c3], 1)) + "</body></html>"
    hp = out / 'cards.html'; hp.write_text(html)
    slug = f"{brand}-lotto-{cur['draw']}"
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1350}}}});
    await p.goto('file://{hp.resolve()}');await p.waitForTimeout(800);
    for(let i=1;i<=3;i++){{await p.locator('#c'+i+' .card').screenshot({{path:'{out.resolve()}/{slug}-'+i+'.jpg',type:'jpeg',quality:92}})}}await b.close()}})();"""
    jp = out / 'render.js'; jp.write_text(js); subprocess.run(['node', str(jp)], check=True); jp.unlink()
    cap = (f"로또 {cur['draw']}회 당첨번호 ({date} 추첨)\n\n"
           f"{' · '.join(map(str, cur['nums']))} + 보너스 {cur['bonus']}\n\n"
           f"1등 {cur['winners']}명, 1인당 약 {cur['per_eok']}억 원 (세전)\n\n"
           f"몇 개 맞았는지 댓글로 남겨 주세요. 매주 토요일 밤 업데이트돼요.\n\n"
           f"#로또 #로또당첨번호 #로또{cur['draw']}회 #{b['name']}")
    (out / 'caption.txt').write_text(cap)
    (out / 'data.json').write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(slug); print(cap)

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'humor')
