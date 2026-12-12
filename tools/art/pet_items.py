import sys
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
from process_items import cut,fit,fill_holes,OUT
from batch3 import sfit
SRC=sys.argv[1];SUF=sys.argv[2] if len(sys.argv)>2 else ''
L=[('pwolf',1,1,1),('phawk',1,1,0),('pbear',2,2,1),('pspider',1,1,0),('psala',1,1,1),('pfairy',1,1,1),('praven',1,1,1),('pdragon',2,2,1)]
im0=Image.open(SRC).convert('RGB');W,H=im0.size;C,R=4,2;INS=.03
for i,(k,w,h,fill) in enumerate(L):
    r,c=i//C,i%C;x0,y0,x1,y1=c*W/C,r*H/R,(c+1)*W/C,(r+1)*H/R;ins=INS*W/C
    src=im0.crop((int(x0+ins),int(y0+ins),int(x1-ins),int(y1-ins)))
    im=cut(src)
    if fill:im=fill_holes(im,src)
    sfit(im,w,h).save(f'{OUT}/{k}{SUF}.webp','WEBP',quality=86,method=6);print(k+SUF,end=' ',flush=True)
print('OK')
