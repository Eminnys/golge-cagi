"""Koyu arka plandan parlaklık farkıyla maske (parlayan/alevli eşyalar için)."""
import sys,numpy as np,cv2
from PIL import Image
from process_items import fit,OUT
def run(src,g,i,key,w,h,rot,thr=34):
    im=Image.open(src).convert('RGB');W,H=im.size;r,c=(i-1)//3,(i-1)%3;ins=.12*W/3
    im=im.crop((int(c*W/3+ins),int(r*H/3+ins),int((c+1)*W/3-ins),int((r+1)*H/3-ins)))
    a=np.asarray(im).astype(int);bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0)
    d=np.sqrt(((a-bg)**2).sum(2));m=(d>thr).astype('uint8')*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
    n,lab,st,_=cv2.connectedComponentsWithStats(m);keep=np.zeros_like(m)
    for j in range(1,n):
        if st[j,4]>400: keep[lab==j]=255
    ff=keep.copy();cv2.floodFill(ff,np.zeros((ff.shape[0]+2,ff.shape[1]+2),'uint8'),(0,0),255);keep|=cv2.bitwise_not(ff)
    soft=np.clip((d-thr*.6)/(thr*.8),0,1)*255;alpha=np.where(keep>0,np.maximum(soft,0),0).astype('uint8')
    alpha=cv2.GaussianBlur(alpha,(3,3),0);out=im.convert('RGBA');out.putalpha(Image.fromarray(alpha))
    if rot: out=out.rotate(rot,resample=Image.BICUBIC,expand=True)
    bb=out.getchannel('A').point(lambda v:255 if v>110 else 0).getbbox();out=out.crop(bb)
    fit(out,w,h,.03).save(f'{OUT}/{key}.webp','WEBP',quality=86,method=6);print(key,'ok')
if __name__=='__main__':
    run('/mnt/user-data/uploads/5149128d-image.jpg',1,1,'flameblade',1,3,-135)
