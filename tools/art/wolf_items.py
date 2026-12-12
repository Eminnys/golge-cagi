import sys
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
from process_items import cut,fit,fill_holes,OUT
from batch3 import sfit
SRC='/mnt/user-data/uploads/5497c124-image.jpg'
L=[('wclaw',1,2,45,0),('wboneaxe',1,2,45,0),('wfangs',1,1,0,0),('wmoon',1,1,0,1),
   ('wfur',2,2,0,1),('wtotem',1,2,0,0),('whorn',1,1,0,0),('wbone',1,1,0,0),
   ('wbane',1,1,0,1),('wbanner',1,2,0,0),('wcloak',2,2,0,1),('wtrap',2,1,0,0)]
im0=Image.open(SRC).convert('RGB');W,H=im0.size;C,R=4,3;INS=.06
only=set(sys.argv[1:])
for i,(k,w,h,rot,fill) in enumerate(L):
    if only and k not in only:continue
    r,c=i//C,i%C;x0,y0,x1,y1=c*W/C,r*H/R,(c+1)*W/C,(r+1)*H/R;ins=INS*W/C
    src=im0.crop((int(x0+ins),int(y0+ins),int(x1-ins),int(y1-ins)))
    im=cut(src)
    if fill:im=fill_holes(im,src)
    if rot:im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    sfit(im,w,h).save(f'{OUT}/{k}.webp','WEBP',quality=86,method=6);print(k,end=' ',flush=True)
print('OK')
