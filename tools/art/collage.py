"""Genel kolaj kesici. Kullanım: python3 collage.py <dosya> <sütun> <satır> anahtar:w:h[:f][:r45] ...  ('-' = atla)
f = içi boşlukları doldur, r45 = 45 derece döndür. ART kaydına da ekler."""
import sys,re
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
from process_items import cut,fit,fill_holes,OUT
from batch3 import sfit
src,C,R=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);specs=sys.argv[4:]
im0=Image.open(src).convert('RGB');W,H=im0.size;INS=.03;keys=[]
for i,sp in enumerate(specs):
    if sp=='-':continue
    p=sp.split(':');k,w,h=p[0],int(p[1]),int(p[2]);fl='f' in p[3:];rot=45 if 'r45' in p[3:] else (-45 if 'rm45' in p[3:] else (225 if 'r225' in p[3:] else 0))
    r,c=i//C,i%C;x0,y0,x1,y1=c*W/C,r*H/R,(c+1)*W/C,(r+1)*H/R;ins=INS*W/C
    cell=im0.crop((int(x0+ins),int(y0+ins),int(x1-ins),int(y1-ins)));o=cut(cell)
    if fl:o=fill_holes(o,cell)
    if rot:o=o.rotate(rot,resample=Image.BICUBIC,expand=True)
    sfit(o,w,h).save(f'{OUT}/{k}.webp','WEBP',quality=86,method=6);keys.append(k);print(k,end=' ',flush=True)
P='/home/claude/golge-v5/index.html';s=open(P,encoding='utf-8').read();lines=s.split('\n')
for j,L in enumerate(lines):
    if L.startswith("['axe','banner','beartrap'") and "ART.items[k]" in L:
        have=set(re.findall(r"'([a-z_0-9]+)'",L[:L.index('].forEach(')]));add=[k for k in keys if k not in have]
        x=L.index('].forEach(');lines[j]=L[:x]+''.join(f",'{k}'" for k in add)+L[x:];break
open(P,'w',encoding='utf-8').write('\n'.join(lines));print('\nkayıt:',keys)
