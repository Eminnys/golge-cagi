"""Eşya görsellerini oyuna hazırlar.
Kullanım:
  python3 process_items.py item <girdi> <anahtar> <w> <h> [döndürme_derece]
  python3 process_items.py grid <girdi> <çıktı_klasörü>   # 3x3 kolajı 9 parçaya böler
Çıktı: golge-v5/assets/items/<anahtar>.webp (şeffaf, hücre başına 256 px)
"""
import sys, os
from PIL import Image
OUT='/home/claude/golge-v5/assets/items'
CELL=256
_sess=None
def sess():
    global _sess
    if _sess is None:
        from rembg import new_session
        _sess=new_session('isnet-general-use')
    return _sess

def cut(img):
    from rembg import remove
    return remove(img.convert('RGB'),session=sess(),post_process_mask=True)

def fit(im,w,h,pad=.06):
    bb=im.getchannel('A').point(lambda a:255 if a>20 else 0).getbbox()
    if bb: im=im.crop(bb)
    W,H=w*CELL,h*CELL
    iw,ih=im.size; s=min(W*(1-2*pad)/iw,H*(1-2*pad)/ih)
    im=im.resize((max(1,round(iw*s)),max(1,round(ih*s))),Image.LANCZOS)
    c=Image.new('RGBA',(W,H),(0,0,0,0)); c.paste(im,((W-im.width)//2,(H-im.height)//2),im); return c

def item(src,key,w,h,rot=0):
    im=cut(Image.open(src))
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    out=fit(im,int(w),int(h))
    os.makedirs(OUT,exist_ok=True)
    p=f'{OUT}/{key}.webp'; out.save(p,'WEBP',quality=88,method=6)
    print(key,out.size,os.path.getsize(p)//1024,'KB')

def grid(src,outdir):
    im=Image.open(src); W,H=im.size; os.makedirs(outdir,exist_ok=True)
    for r in range(3):
        for c in range(3):
            im.crop((c*W//3,r*H//3,(c+1)*W//3,(r+1)*H//3)).save(f'{outdir}/{r*3+c+1}.png')
    print('9 parça:',outdir)

if __name__=='__main__':
    m=sys.argv[1]
    if m=='item': item(sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5],float(sys.argv[6]) if len(sys.argv)>6 else 0)
    elif m=='grid': grid(sys.argv[2],sys.argv[3])

def fill_holes(rgba,src):
    """Maskenin içindeki boşlukları (ör. kalkan tahtası) doldurur, renkleri orijinalden alır."""
    import numpy as np, cv2
    a=np.array(rgba.getchannel('A'));m=(a>40).astype('uint8')*255
    h,w=m.shape;ff=m.copy();cv2.floodFill(ff,np.zeros((h+2,w+2),'uint8'),(0,0),255)
    holes=cv2.bitwise_not(ff);full=cv2.bitwise_or(m,holes)
    full=cv2.GaussianBlur(full,(3,3),0);out=src.convert('RGBA');out.putalpha(Image.fromarray(np.maximum(a,full)));return out

def item_filled(src,key,w,h,rot=0):
    s=Image.open(src);im=fill_holes(cut(s),s)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    out=fit(im,int(w),int(h));os.makedirs(OUT,exist_ok=True)
    p=f'{OUT}/{key}.webp';out.save(p,'WEBP',quality=88,method=6);print(key,out.size,os.path.getsize(p)//1024,'KB')
