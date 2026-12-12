"""2. parti: 10 kolaj x 9 = 90 görsel. (kolaj, sıra 1-9, anahtar, w, h, döndürme, delik_doldur)"""
import sys,os
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
from process_items import cut,fit,fill_holes,OUT
U='/mnt/user-data/uploads/'
G=['5149128d','6742fc59','08d6911e','f458e4a6','ab3aa59d','829dee89','7217bd67','5500ab75','bc0aecb9','ca0417d5']
M=[
 # g1
 (1,1,'flameblade',1,3,-135,0),(1,2,'goldidol',1,1,0,0),(1,3,'treasure',1,1,0,1),(1,4,'phoenix',1,1,0,0),(1,5,'runehorn',1,1,0,0),
 (1,6,'templarshield',2,3,0,1),(1,7,'goldkey',1,1,0,0),(1,8,'elixir',1,1,0,0),(1,9,'cursedcrown',1,1,0,0),
 # g2
 (2,1,'dragonheart',1,1,0,1),(2,2,'holycross',1,2,0,0),(2,3,'hourglass',1,2,0,1),(2,4,'banner',1,2,45,0),(2,5,'orb',1,1,0,1),
 (2,6,'runebell',1,1,0,1),(2,7,'kingcrown',1,1,0,0),(2,8,'bonedagger',1,1,0,0),(2,9,'scales',1,1,0,0),
 # g3
 (3,1,'leafcloak',2,2,0,1),(3,2,'plaguecrossbow',2,1,-45,0),(3,3,'venomfang',1,1,0,0),(3,4,'shuriken',1,1,0,0),
 (3,6,'net',1,1,0,0),(3,7,'falconglove',1,1,0,0),(3,8,'scim',1,2,45,0),(3,9,'tinderbox',1,1,0,1),
 # g4
 (4,1,'emeraldring',1,1,0,0),(4,2,'frostheart',1,1,0,0),(4,3,'darkore',1,1,0,1),(4,6,'ironingot',1,1,0,1),
 (4,7,'firescroll',1,1,0,1),(4,8,'runebook',1,1,0,1),(4,9,'clawneck',1,1,0,0),
 # g5
 (5,1,'poisonarrows',1,2,45,0),(5,2,'phial',1,1,0,1),(5,3,'chaosflask',1,1,0,1),(5,4,'caltrops',1,1,0,0),(5,5,'holywater',1,1,0,1),
 (5,6,'shamanmask',1,1,0,0),(5,7,'compass',1,1,0,1),(5,8,'shackles',1,1,0,0),(5,9,'warpick',1,2,45,0),
 # g6
 (6,1,'kingsblade',1,3,45,0),(6,3,'chainflail',1,2,45,0),(6,4,'bluetorch',1,2,45,0),(6,5,'froststaff',1,3,45,0),
 (6,6,'axe',2,2,0,0),(6,7,'ironshield',2,2,0,1),(6,8,'stormamulet',1,1,0,0),(6,9,'dragonscale',2,2,0,1),
 # g7
 (7,1,'steelarmor',2,2,0,1),(7,2,'lionhelm',1,1,0,1),(7,3,'gauntlets',1,1,0,0),(7,4,'greaves',1,2,0,0),(7,5,'magerobe',2,2,0,1),
 (7,6,'wizhat',1,1,0,1),(7,7,'poisonknives',1,1,0,0),(7,8,'spear',1,3,45,0),(7,9,'sunamulet',1,1,0,1),
 # g8
 (8,1,'wine',1,1,0,1),(8,2,'blackpoison',1,1,0,1),(8,3,'firebomb',1,1,0,1),(8,4,'sealscroll',1,1,0,1),(8,5,'beartrap',1,1,0,0),
 (8,6,'grapple',1,1,0,0),(8,7,'soullantern',1,1,0,1),(8,8,'herb',1,1,0,0),(8,9,'diamond',1,1,0,1),
 # g9
 (9,1,'ring',1,1,0,0),(9,2,'runestone',1,1,0,1),(9,3,'ruby',1,1,0,1),(9,4,'emerald',1,1,0,1),(9,5,'sapphire',1,1,0,1),
 (9,6,'coinpouch',1,1,0,1),(9,7,'lockpicks',1,1,0,1),(9,8,'keyring',1,1,0,0),
 # g10
 (10,1,'crossbow',2,1,-45,0),(10,2,'quiver',1,2,30,0),(10,3,'ksword',1,3,45,0),(10,4,'halberd',1,3,45,0),(10,5,'hatchet',1,1,0,0),
 (10,6,'hammer',1,2,45,0),(10,7,'bracers',1,1,0,0),(10,9,'warhorn',1,2,75,0),
]
def cell(g,i):
    im=Image.open(U+G[g-1]+'-image.jpg').convert('RGB');W,H=im.size;r,c=(i-1)//3,(i-1)%3
    x0,y0,x1,y1=c*W/3,r*H/3,(c+1)*W/3,(r+1)*H/3;ins=.075*W/3
    return im.crop((int(x0+ins),int(y0+ins),int(x1-ins),int(y1-ins)))
STRICT={'crossbow','plaguecrossbow','flameblade','quiver','warpick','warhorn'}
def sfit(im,w,h):
    bb=im.getchannel('A').point(lambda v:255 if v>110 else 0).getbbox()
    return fit(im.crop(bb) if bb else im,w,h,.03)
os.makedirs(OUT,exist_ok=True)
only=set(sys.argv[1:])
for g,i,k,w,h,rot,fill in M:
    if only and k not in only: continue
    src=cell(g,i);im=cut(src)
    if fill: im=fill_holes(im,src)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    (sfit if k in STRICT else fit)(im,w,h).save(f'{OUT}/{k}.webp','WEBP',quality=86,method=6)
    print(k,end=' ',flush=True)
print('\nOK',len(M))
