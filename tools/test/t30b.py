from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch()
  for W,H in [(1280,800),(1920,1080),(1024,700)]:
    ctx=b.new_context(viewport={'width':W,'height':H});ctx.add_init_script("localStorage.setItem('golge-tut','1')");pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/golge-v5/index.html');pg.wait_for_timeout(400)
    pg.click('[data-pick=elf]');pg.click('.hs-go');pg.wait_for_timeout(400)
    # fareyle sürükle: çantadaki ilk eşyayı sandığa taşı ve geri
    it=pg.query_selector('#g-pack .it');bb=it.bounding_box();box=pg.query_selector('#g-box').bounding_box()
    pg.mouse.move(bb['x']+bb['width']/2,bb['y']+bb['height']/2);pg.mouse.down();pg.mouse.move(box['x']+30,box['y']+30,steps=8);pg.mouse.up();pg.wait_for_timeout(200)
    moved=len(pg.query_selector_all('#g-box .it'))
    # satın al + savaş
    pg.click('[data-shop]');b2=pg.query_selector('[data-act=buy]:not([disabled])')
    if b2:b2.click()
    pg.click('[data-act=fight]');pg.wait_for_timeout(2500);pg.screenshot(path=f'/tmp/dk_{W}.png')
    pg.click('[data-b=skip]');pg.click('#res .btn');pg.wait_for_timeout(800)
    while pg.query_selector('#ovl.on'):
      el=pg.query_selector('#ovl [data-perk],#ovl [data-evc]:not([disabled]),#ovl [data-bossr],#ovl [data-fate]');(el or pg.query_selector('#ovl [data-close]')).click();pg.wait_for_timeout(700)
    pg.screenshot(path=f'/tmp/dkc_{W}.png')
    ov=pg.evaluate("document.documentElement.scrollWidth>innerWidth")
    print(W,H,'sandığa taşındı:',moved,'yatay taşma:',ov,'hata:',errs);ctx.close()
