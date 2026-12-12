from playwright.sync_api import sync_playwright
import sys,json
R=['human','elf','dwarf','orc','wolf'];N=int(sys.argv[1]);cfg=sys.argv[2]
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://localhost:8777/index.html');pg.wait_for_timeout(500);pg.evaluate(f"__set({cfg})")
  tot={r:[0,0] for r in R};rows=[]
  for rd in [1,4,8,14]:
    row=[]
    for a in R:
      ws=0;gs=0
      for bb in R:
        if a==bb:continue
        x=pg.evaluate(f"__sim('{a}','{bb}',{rd},{N})");y=pg.evaluate(f"__sim('{bb}','{a}',{rd},{N})")
        ws+=x['w']+y['l'];gs+=2*N
      tot[a][0]+=ws;tot[a][1]+=gs;row.append(f"{100*ws/gs:3.0f}")
    rows.append(f"t{rd}:"+'/'.join(row))
  print(cfg[:90],'|',' '.join(rows),'| GENEL',' '.join(f"{a[:2]}:{100*tot[a][0]/tot[a][1]:.0f}" for a in R),errs[:1],flush=True)
