import sys,numpy as np,cv2
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
from process_items import cut,fit,OUT
SRC='/mnt/user-data/uploads/aedb5af5-image.jpg'
def cell(i,INS=.03):
    im=Image.open(SRC).convert('RGB');W,H=im.size;C,R=4,2;r,c=i//C,i%C;ins=INS*W/C
    return im.crop((int(c*W/C+ins),int(r*H/R+ins),int((c+1)*W/C-ins),int((r+1)*H/R-ins)))
def keym(im,thr,minA=400):
    a=np.asarray(im).astype(int);bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0)
    d=np.sqrt(((a-bg)**2).sum(2));m=(d>thr).astype('uint8')*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
    n,lab,st,_=cv2.connectedComponentsWithStats(m);keep=np.zeros_like(m)
    for j in range(1,n):
        if st[j,4]>minA: keep[lab==j]=255
    soft=np.clip((d-thr*.6)/(thr*.8),0,1)*255
    return np.where(keep>0,soft,0).astype('uint8')
def run(i,key,w,h,thr,mode):
    src=cell(i)
    km=keym(src,thr)
    if mode=='union':
        rb=np.asarray(cut(src).getchannel('A'));alpha=np.maximum(rb,km)
    else: alpha=km
    alpha=cv2.GaussianBlur(alpha,(3,3),0);out=src.convert('RGBA');out.putalpha(Image.fromarray(alpha))
    bb=out.getchannel('A').point(lambda v:255 if v>90 else 0).getbbox();out=out.crop(bb)
    fit(out,w,h,.03).save(f'{OUT}/{key}_y.webp','WEBP',quality=86,method=6);print(key,'ok')
if __name__=='__main__' and sys.argv[1:2]!=['extra']:
    for a in sys.argv[1:]:
        k,thr,mode=a.split(':');i=['pwolf','phawk','pbear','pspider','psala','pfairy','praven','pdragon'].index(k)
        w,h=(2,2) if k in('pbear','pdragon') else (1,1);run(i,k,w,h,float(thr),mode)

def sala():
    src=cell(4);rb=np.array(cut(src).getchannel('A'))
    a=np.asarray(src).astype(int);hsv=cv2.cvtColor(np.asarray(src),cv2.COLOR_RGB2HSV)
    orange=((hsv[...,0]<25)&(hsv[...,1]>120)&(hsv[...,2]>120)).astype('uint8')
    near=cv2.dilate(orange,np.ones((41,41),'uint8'))>0
    smoke=(hsv[...,1]<60)&(~near)&(rb>40)
    rb[smoke]=0
    n,lab,st,_=cv2.connectedComponentsWithStats((rb>40).astype('uint8'));
    if n>1:
        big=1+np.argmax(st[1:,4]);rb[(lab!=big)&(lab>0)]=0
    out=src.convert('RGBA');out.putalpha(Image.fromarray(cv2.GaussianBlur(rb,(3,3),0)))
    bb=out.getchannel('A').point(lambda v:255 if v>90 else 0).getbbox();out=out.crop(bb)
    fit(out,1,1,.03).save(f'{OUT}/psala_y.webp','WEBP',quality=86,method=6);print('psala ok')
def raven(thr=34,minA=2500,op=5):
    src=cell(6);rb=np.array(cut(src).getchannel('A'))
    a=np.asarray(src).astype(int);bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),0)
    d=np.sqrt(((a-bg)**2).sum(2));m=(d>thr).astype('uint8')*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((op,op),'uint8'))
    n,lab,st,_=cv2.connectedComponentsWithStats(m);keep=np.zeros_like(m)
    core=rb>120
    for j in range(1,n):
        if st[j,4]>minA and (core&(lab==j)).any(): keep[lab==j]=255
    ff=keep.copy();cv2.floodFill(ff,np.zeros((ff.shape[0]+2,ff.shape[1]+2),'uint8'),(0,0),255);keep|=cv2.bitwise_not(ff)
    alpha=np.maximum(rb,keep);alpha=cv2.GaussianBlur(alpha,(5,5),0)
    out=src.convert('RGBA');out.putalpha(Image.fromarray(alpha))
    bb=out.getchannel('A').point(lambda v:255 if v>90 else 0).getbbox();out=out.crop(bb)
    fit(out,1,1,.03).save(f'{OUT}/praven_y.webp','WEBP',quality=86,method=6);print('praven ok')
if __name__=='__main__' and sys.argv[1:2]==['extra']:
    sala();raven()
