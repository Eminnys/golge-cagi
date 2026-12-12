import json
from playwright.sync_api import sync_playwright
src=open('/tmp/t46.py').read();exec(src[src.index('src='):src.index('tag=')])
with sync_playwright() as p:
  b=p.chromium.launch()
  for name,kw in [('m',p.devices['iPhone 13']),('d',{'viewport':{'width':1280,'height':860}}),('t',{'viewport':{'width':1024,'height':700}})]:
    ctx=b.new_context(**kw);ctx.add_init_script("localStorage.setItem('golge-dev','1')");pg=ctx.new_page()
    pg.goto('http://localhost:8765/index.html')
    pg.evaluate(f"localStorage.setItem('golge-canta-v3',{json.dumps(json.dumps(st))})");pg.reload();pg.click('[data-act=resume]');pg.wait_for_timeout(600)
    # herhangi bir küçük etiket/rozet ebeveyn kutusundan dışarı taşıyor mu?
    r=pg.evaluate("""(()=>{const out=[];document.querySelectorAll('.card, .it, .mi, .hs-tab, .clsb, .stat, .chip, .pb').forEach(box=>{const B=box.getBoundingClientRect();box.querySelectorAll('span,b,small,em').forEach(e=>{if(e.closest('.ico'))return;const R=e.getBoundingClientRect();if(!R.width)return;if(R.left<B.left-1||R.right>B.right+1||R.top<B.top-1||R.bottom>B.bottom+1)out.push(box.className.split(' ')[0]+' > '+e.className+' "'+e.textContent.trim().slice(0,18)+'"')})});return [...new Set(out)]})()""")
    print(name,r);ctx.close()
