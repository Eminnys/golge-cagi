import sys
from PIL import Image
import numpy as np
uid,name=sys.argv[1],sys.argv[2]
im=Image.open(f'/mnt/user-data/uploads/{uid}-image.jpg').convert('RGB');W,H=im.size
a=np.asarray(im).astype(float)
COLS=[0,389,779,1167,1557,1946,2336];ROWS=[0,439,875,1313,1752];sx=W/2336;sy=H/1752;S=256
out=Image.new('RGB',(S*6,S*4))
for r in range(4):
    for c in range(6):
        x0,x1=int(COLS[c]*sx)+6,int(COLS[c+1]*sx)-6;y0,y1=int(ROWS[r]*sy)+6,int(ROWS[r+1]*sy)-6
        cell=np.clip((a[y0:y1,x0:x1]-4)*1.02,0,255)
        h,w,_=cell.shape;yy,xx=np.mgrid[0:h,0:w];d=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy])/(min(w,h)*.08);cell*=np.clip(d,0,1)[...,None]
        out.paste(Image.fromarray(cell.astype('uint8')).resize((S,S),Image.LANCZOS),(c*S,r*S))
out.save(f'/home/claude/golge-v5/assets/vfx/{name}.webp','WEBP',quality=84);out.resize((768,512)).save(f'/tmp/{name}.png');print('ok')
