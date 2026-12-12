from playwright.sync_api import sync_playwright
def sv(pg):return pg.evaluate("JSON.parse(localStorage.getItem('golge-canta-v3'))")
with sync_playwright() as p:
  b=p.chromium.launch();ctx=b.new_context(viewport={'width':1280,'height':900});ctx.add_init_script("localStorage.setItem('golge-tut','1');localStorage.setItem('golge-gfx','high')");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(300);pg.click('.hs-go');pg.wait_for_timeout(500)
  s=sv(pg);s['bag']=[f'{x},{y}' for y in range(5) for x in range(7)]
  s['items']=[{'uid':1,'key':'pwolf','x':0,'y':0,'rot':False,'where':'pack','lv':1,'pf':1},{'uid':2,'key':'bread','x':4,'y':2,'rot':False,'where':'pack','lv':1},{'uid':3,'key':'meat','x':5,'y':2,'rot':False,'where':'pack','lv':1}]
  pg.evaluate("s=>localStorage.setItem('golge-canta-v3',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(300);pg.click('[data-act=resume]');pg.wait_for_timeout(500)
  pg.query_selector('#g-pack').scroll_into_view_if_needed()
  def drag(su,tu,shot=None):
    a=pg.query_selector(f'#g-pack [data-uid="{su}"]').bounding_box();t=pg.query_selector(f'#g-pack [data-uid="{tu}"]').bounding_box()
    pg.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);pg.mouse.down()
    for i in range(1,11):pg.mouse.move(a['x']+a['width']/2+(t['x']+t['width']/2-a['x']-a['width']/2)*i/10,a['y']+a['height']/2+(t['y']+t['height']/2-a['y']-a['height']/2)*i/10);pg.wait_for_timeout(25)
    if shot:pg.query_selector('#g-pack').screenshot(path=shot)
    print(' ghost:',pg.inner_text('.ghost') if pg.query_selector('.ghost') else None)
    pg.mouse.up()
  drag(2,1,'/tmp/f_ghost.png');pg.wait_for_timeout(350);pg.screenshot(path='/tmp/f_mid.png')
  pg.wait_for_timeout(1200);s=sv(pg);w=[o for o in s['items'] if o['key']=='pwolf'][0];print('after bread',w.get('pf'),w.get('ps'),'items',[o['key'] for o in s['items']])
  drag(3,1);pg.wait_for_timeout(700);pg.query_selector('#g-pack').screenshot(path='/tmp/f_evo.png')
  pg.wait_for_timeout(1500);s=sv(pg);w=[o for o in s['items'] if o['key']=='pwolf'][0];print('after meat',w.get('pf'),w.get('ps'),w['x'],w['y'])
  pg.query_selector('#g-pack').screenshot(path='/tmp/f_after.png')
  print(errs)
