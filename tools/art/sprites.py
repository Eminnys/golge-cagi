"""Animasyon setini (4 satır x 6 kare) temiz, hizalı bir sprite sayfasına çevirir.
Satırlar: 0 bekleme, 1 saldırı, 2 darbe alma, 3 zafer."""
import sys,numpy as np,cv2
from PIL import Image
U='/mnt/user-data/uploads/';OUT='/home/claude/golge-v5/assets/chars'
COLS=[0,389,779,1167,1557,1946,2336]
SHEETS={
 'orc':('e752bc14',[(0,439),(439,875),(875,1313),(1313,1752)]),
 'dwarf':('308454bd',[(0,439),(439,876),(876,1312),(1312,1752)]),
 'elf':('943f21d9',[(0,439),(439,876),(876,1312),(1312,1752)]),
 'lich':('00df13e2',[(0,439),(439,875),(875,1313),(1313,1752)]),
 'troll':('56eabf6c',[(0,439),(439,875),(875,1313),(1313,1752)]),
 'dragon':('0c2f563a',[(0,439),(439,875),(875,1313),(1313,1752)]),
 'wolfB':('01919f25',[(0,439),(439,876),(876,1312),(1312,1752)]),
 'wolf':('4ab37ec4',[(0,439),(439,876),(876,1312),(1312,1752)]),
 'human':('1eb45ec5',[(86,439),(522,876),(958,1312),(1395,1752)]),
}
CELL_H=300
HOLES=False
HT=13;HA=120;THR=20
def frame_alpha(a,bg,thr=20):
    d=np.sqrt(((a.astype(int)-bg)**2).sum(2));near=(d<thr).astype('uint8')
    h,w=near.shape;ff=near.copy()*255;mask=np.zeros((h+2,w+2),'uint8')
    # kenarlardan arka planı doldur
    for x in range(0,w,7):
        for y in (0,h-1):
            if ff[y,x]==255: cv2.floodFill(ff,mask,(x,y),128)
    for y in range(0,h,7):
        for x in (0,w-1):
            if ff[y,x]==255: cv2.floodFill(ff,mask,(x,y),128)
    bgm=(ff==128)
    if HOLES:
        # yay-kiriş arası gibi kapalı arka plan cepleri
        tight=((d<HT)&~bgm).astype('uint8');n,lab,stt,_=cv2.connectedComponentsWithStats(tight,8)
        for i in range(1,n):
            if stt[i,4]>=HA: bgm|=(lab==i)
    soft=np.clip((d-thr*.5)/(thr*1.2),0,1)
    alpha=np.where(bgm,soft*0,1.0)
    # kenar yumuşatma: arka plana komşu piksellerde mesafeye göre alfa
    edge=cv2.dilate(bgm.astype('uint8'),np.ones((3,3),'uint8'))>0
    alpha=np.where(edge&~bgm,np.maximum(soft,.35),alpha)
    return (alpha*255).astype('uint8')
def run(name):
    f,rows=SHEETS[name];im=np.asarray(Image.open(U+f+'-image.jpg').convert('RGB'))
    bg=np.median(im.reshape(-1,3),0);frames=[]
    for (y0,y1) in rows:
        for c in range(6):
            x0,x1=COLS[c]+5,COLS[c+1]-5;cell=im[y0+4:y1-4,x0:x1]
            a=frame_alpha(cell,bg,THR);frames.append((cell,a))
    # ortak kutu: tüm karelerin birleşimi (ayaklar hep aynı hizada kalsın)
    H=min(fr[0].shape[0] for fr in frames);W=min(fr[0].shape[1] for fr in frames)
    acc=np.zeros((H,W),bool)
    for cell,a in frames: acc|=a[:H,:W]>60
    ys,xs=np.where(acc);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    bw,bh=x1-x0,y1-y0;sc=CELL_H/bh;cw=round(bw*sc)
    sheet=Image.new('RGBA',(cw*6,CELL_H*4),(0,0,0,0))
    for i,(cell,a) in enumerate(frames):
        rgba=np.dstack([cell[:H,:W],a[:H,:W]])[y0:y1,x0:x1]
        fr=Image.fromarray(rgba,'RGBA').resize((cw,CELL_H),Image.LANCZOS)
        sheet.paste(fr,((i%6)*cw,(i//6)*CELL_H))
    sheet.save(f'{OUT}/{name}.webp','WEBP',quality=86,method=6)
    print(name,'hücre',cw,'x',CELL_H,'oran',round(cw/CELL_H,3))
if __name__=='__main__':
    import os;os.makedirs(OUT,exist_ok=True)
    for n in sys.argv[1:] or SHEETS:
        HOLES=(n in ('elf','lich','troll','dragon'));run(n)
