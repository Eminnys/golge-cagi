from playwright.sync_api import sync_playwright
import sys, json, random, hashlib, time
MODE = sys.argv[1]          # sefer | rank | daily
RACE = sys.argv[2]
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1
MAXSTEP = int(sys.argv[4]) if len(sys.argv) > 4 else 400
ENDLESS = MODE == 'rank'
RICH = len(sys.argv) > 5 and sys.argv[5] == 'rich'
random.seed(SEED)
issues = []
def iss(k, v):
    if len(issues) < 60: issues.append((k, str(v)[:220]))

CHECK = """()=>{const t=document.body.innerText;const bad=[];
for(const w of ['undefined','NaN','[object','null ']){if(t.includes(w)){const i=t.indexOf(w);bad.push(w+': '+t.slice(Math.max(0,i-50),i+30).replace(/\\n/g,' | '))}}
const ov=document.documentElement.scrollWidth>innerWidth+2;
const imgs=[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.src).map(i=>i.src.split('/').slice(-2).join('/'));
return {bad,ov,sw:document.documentElement.scrollWidth,imgs}}"""

def jclick(pg, sel):
    return pg.evaluate("s=>{const e=document.querySelector(s);if(!e||e.disabled||!e.checkVisibility())return 0;e.click();return 1}", sel)

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(**p.devices['iPhone 13'])
    ctx.add_init_script("localStorage.setItem('golge-tut','1');localStorage.setItem('golge-dev','1')")
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: iss('JS', e))
    pg.goto('http://localhost:8790/index.html'); pg.wait_for_timeout(400)
    pg.evaluate(f"()=>{{Math.random=(()=>{{let s={SEED}*9973;return()=>{{s=(s*16807)%2147483647;return (s-1)/2147483646}}}})()}}")
    # mod seçimi
    pg.click(f'[data-pick="{RACE}"]'); pg.wait_for_timeout(150)
    if MODE == 'sefer': pg.click('.hs-go')
    elif MODE == 'rank': pg.click('.hs-rank')
    else:
        if not jclick(pg, '[data-act="daily"]'): iss('FLOW', 'günlük butonu yok/kapalı')
    pg.wait_for_timeout(500)
    last = None; same = 0; fights = 0; log = []; seen_bad = set(); result = None
    T0=time.time()
    for step in range(MAXSTEP):
        if time.time()-T0>float(__import__('os').environ.get('TL','420')): iss('INFO','zaman sınırı'); break
        st = pg.evaluate("""()=>{const o=document.querySelector('#ovl');const ovOn=o&&o.classList.contains('on');
          return {ov:!!ovOn,start:!!document.querySelector('.start'),battle:[...document.querySelectorAll('[data-b]')].some(e=>e.checkVisibility()),end:!!document.querySelector('[data-act="new"]'),
          camp:!!document.querySelector('#g-pack')&&document.querySelector('#g-pack').checkVisibility(),h:document.body.innerHTML.length+'|'+(document.querySelector('#ovl')?.innerHTML.length||0)+'|'+document.body.innerText.slice(0,300)}}""")
        c = pg.evaluate(CHECK)
        for x in c['bad']:
            if x not in seen_bad: seen_bad.add(x); iss('TEXT', x)
        if c['ov'] and 'ov' not in seen_bad: seen_bad.add('ov'); iss('OVERFLOW', c['sw'])
        for x in c['imgs']:
            if x not in seen_bad: seen_bad.add(x); iss('IMG', x)
        h = st['h']
        same = same + 1 if h == last else 0; last = h
        if same >= 25: iss('STUCKOV', pg.evaluate("()=>document.querySelector('#ovl')?.innerHTML.slice(0,600)")); iss('STUCK', json.dumps({k: v for k, v in st.items() if k != 'h'}) + ' ' + h[-200:]); break
        if st['end'] and not st['camp'] and not st['battle']:
            result = pg.evaluate("()=>document.body.innerText.slice(0,400)"); break
        if st['ov']:
            done = 0
            for s in ['#ovl [data-tut="skip"]','#ovl [data-perk]','#ovl [data-tal]','#ovl [data-fate]','#ovl [data-bossr]',
                      '#ovl [data-loot]:not([data-loot="skip"])','#ovl [data-rest]:not([disabled])','#ovl [data-rune]',
                      '#ovl [data-act="rankgo"]' if ENDLESS else '#ovl [data-act="rankstop"]','#ovl [data-act="rankstop"]']:
                if jclick(pg, s): done = 1; log.append(s); break
            if not done:
                n = pg.evaluate("()=>[...document.querySelectorAll('#ovl [data-evc]')].filter(e=>!e.disabled).length")
                if n: pg.evaluate(f"()=>[...document.querySelectorAll('#ovl [data-evc]')].filter(e=>!e.disabled)[{random.randrange(n)}].click()"); done = 1
            if not done:
                for s in ['#ovl [data-close]', '#ovl .btn:not([disabled])']:
                    if jclick(pg, s): done = 1; break
            if not done: pg.evaluate("()=>{const o=document.querySelector('#ovl');o&&o.click()}")
            pg.wait_for_timeout(250); continue
        if st['battle']:
            if jclick(pg, '[data-b="back"]') or jclick(pg, '[data-b="fin"]'): fights += 1
            else: jclick(pg, '[data-b="skip"]')
            pg.wait_for_timeout(350); continue
        if st['camp']:
            for s in ['[data-act="queue"]', '[data-act="altar"]']:
                if jclick(pg, s): break
            else:
                if RICH: pg.evaluate("()=>{const S=__g.S;S.gold+=25;S.items=S.items.filter(o=>o.where==='pack'||__g.I[o.key].pet);S.items.forEach(o=>{if(!__g.I[o.key].pet)o.lv=4})}")
                # tüccar yükselt
                pg.evaluate("()=>{const g=__g.S.gold,l=__g.S.shopLv||1;if(l<7&&g>=__g.SHOP_C[l]+8&&Math.random()<.5){const e=document.querySelector('[data-act=shopup]');e&&!e.disabled&&e.click()}}")
                # satın alma
                for _ in range(6):
                    i = pg.evaluate("()=>{const L=(__g.S.shop||[]).map((x,i)=>[x,i]).filter(([x])=>x&&x.p<=__g.S.gold);if(!L.length)return -1;L.sort((a,b)=>__g.I[b[0].k].q-__g.I[a[0].k].q);return L[0][1]}")
                    if i < 0: break
                    if pg.evaluate("()=>{const o=document.querySelector('#ovl');return !!(o&&o.classList.contains('on'))}"): break
                    try: pg.click(f'[data-shop="{i}"]', timeout=2000)
                    except Exception: break
                    pg.wait_for_timeout(80)
                    if not (jclick(pg, '[data-act="buyupg"]') or jclick(pg, '[data-act="buy"]')): break
                    pg.wait_for_timeout(120)
                # birleştir, besle, sandıktan çantaya al
                uids = pg.evaluate("()=>{const S=__g.S,I=__g.I;return S.items.filter(o=>o.where==='box'||(I[o.key].pet&&(o.ps||0)<2)||S.items.some(x=>x!==o&&x.key===o.key&&(x.lv||1)===(o.lv||1))).map(o=>o.uid).slice(0,10)}")
                for u in uids:
                    if pg.evaluate("()=>{const o=document.querySelector('#ovl');return !!(o&&o.classList.contains('on'))}"): break
                    if not pg.evaluate(f"()=>!!document.querySelector('[data-uid=\"{u}\"]')"): continue
                    try: pg.click(f'[data-uid="{u}"]', timeout=1500)
                    except Exception: continue
                    pg.wait_for_timeout(60)
                    if jclick(pg, '[data-act="merge"]'): pg.wait_for_timeout(400); continue
                    if jclick(pg, '[data-act="feed"]'): pg.wait_for_timeout(300)
                    if pg.evaluate(f"()=>{{const o=__g.S.items.find(x=>x.uid=={u});return o&&o.where==='box'}}"):
                        jclick(pg, '[data-act="move"]'); pg.wait_for_timeout(60)
                        if pg.evaluate(f"()=>{{const o=__g.S.items.find(x=>x.uid=={u});return o&&o.where==='box'&&__g.S.gold<6}}"):
                            pass
                # sandık taşarsa sat
                pg.evaluate("()=>{}")
                n = pg.evaluate("()=>[...document.querySelectorAll('[data-node]')].length")
                if n: pg.evaluate(f"()=>document.querySelectorAll('[data-node]')[{random.randrange(n)}].click()"); pg.wait_for_timeout(120)
                if not jclick(pg, '[data-act="fight"]'):
                    if not jclick(pg, '[data-act="rankgo"]'): iss('FLOW', 'kampta savaş butonu yok')
            pg.wait_for_timeout(300); continue
        if st['start']: iss('FLOW', 'beklenmedik başlangıç ekranı'); break
        pg.wait_for_timeout(300)
    stt = pg.evaluate("()=>__g.S?{tr:__g.S.tr,act:__g.S.act,stage:__g.S.stage,lives:__g.S.lives,gold:__g.S.gold,shopLv:__g.S.shopLv,n:__g.S.items.length,pets:__g.S.items.filter(o=>__g.I[o.key].pet).map(o=>o.key+o.ps)}:null")
    print(json.dumps({'mode': MODE, 'race': RACE, 'seed': SEED, 'fights': fights, 'steps': step, 'state': stt,
                      'result': (result or '')[:160].replace('\n', ' | '), 'issues': issues}, ensure_ascii=False), flush=True)
    b.close()
