from playwright.sync_api import sync_playwright
import json
def sv(pg):return pg.evaluate("JSON.parse(localStorage.getItem('golge-canta-v3'))")
def put(pg,s):pg.evaluate("s=>localStorage.setItem('golge-canta-v3',JSON.stringify(s))",s)
def battle(pg,skip=True):
  pg.evaluate("document.querySelector('[data-act=fight]').click()");pg.wait_for_timeout(400)
  if skip:
    sk=pg.query_selector('[data-b=skip]')
    if sk and sk.is_visible():sk.click()
  for i in range(80):
    pg.wait_for_timeout(300)
    if pg.query_selector('#res [data-b]'):break
  pg.wait_for_timeout(1300)
def back(pg):
  pg.click('#res [data-b]');pg.wait_for_timeout(700)
  while pg.query_selector('#ovl.on'):
    el=pg.query_selector('#ovl [data-loot]:not([data-loot=skip]),#ovl [data-perk],#ovl [data-bossr],#ovl [data-fate],#ovl [data-evc]:not([disabled])') or pg.query_selector('#ovl [data-close]');el.click();pg.wait_for_timeout(700)
with sync_playwright() as p:
  b=p.chromium.launch();ctx=b.new_context(**p.devices['iPhone 13']);ctx.add_init_script("localStorage.setItem('golge-tut','1')");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(400);pg.screenshot(path='/tmp/r_start.png',full_page=True)
  pg.click('[data-pick=orc]');pg.wait_for_timeout(200);pg.click('[data-rank=orc]');pg.wait_for_timeout(600)
  print('mode',sv(pg)['mode'],'map',sv(pg)['map'],'rankp',bool(pg.query_selector('.rankp')),'cups',len(pg.query_selector_all('.cs')))
  pg.query_selector('.rankp').scroll_into_view_if_needed();pg.query_selector('.rankp').screenshot(path='/tmp/r_panel.png')
  for i in range(3):
    battle(pg,skip=(i>0))
    if i==0:pg.query_selector('#res').screenshot(path='/tmp/r_res.png')
    s=sv(pg);print('fight',i,'tr',s and s.get('tr'),'lives',s and s['lives'],'cupfx',bool(pg.query_selector('.cupfx')))
    back(pg)
  s=sv(pg);s['tr']=10;s['ask10']=1;put(pg,s);pg.reload();pg.wait_for_timeout(400);pg.click('[data-act=resume]');pg.wait_for_timeout(600)
  pg.query_selector('.rankp').scroll_into_view_if_needed();pg.query_selector('.rankp').screenshot(path='/tmp/r_ask.png')
  pg.click('[data-act=rankgo]');pg.wait_for_timeout(600);s=sv(pg);print('endless',s['endless'],'free',s['freeCells'],'endl',bool(pg.query_selector('.endl')))
  battle(pg);print('endless fight tr',sv(pg)['tr']);back(pg)
  pg.query_selector('.rankp').screenshot(path='/tmp/r_endl.png')
  s=sv(pg);s['ask10']=1;s['endless']=0;s['tr']=10;put(pg,s);pg.reload();pg.wait_for_timeout(300);pg.click('[data-act=resume]');pg.wait_for_timeout(500)
  pg.click('[data-act=rankstop]');pg.wait_for_timeout(800);pg.screenshot(path='/tmp/r_end.png')
  print('rk meta',pg.evaluate("JSON.parse(localStorage.getItem('golge-meta')).rk"))
  print('errs',errs)
