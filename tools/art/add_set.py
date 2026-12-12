"""Arka planlı 3x3 kolajı kesip ART kaydına ekler.
import os
Kullanım: python3 add_set.py <ART türü> <upload id> <boyut> anahtar1 anahtar2 ... ('-' = atla)"""
import sys,re
from PIL import Image
kind,uid,size=sys.argv[1],sys.argv[2],int(sys.argv[3]);keys=sys.argv[4:]
G='/home/claude/golge-v5';import os;os.makedirs(f'{G}/assets/{kind}',exist_ok=True)
im=Image.open(f'/mnt/user-data/uploads/{uid}-image.jpg').convert('RGB');W,H=im.size
for i,k in enumerate(keys):
    if k=='-':continue
    cx,cy=i%3,i//3;x0,y0,w=cx*W/3,cy*H/3,W/3;ins=float(os.environ.get('INS','.085'))*w
    im.crop((int(x0+ins),int(y0+ins),int(x0+w-ins),int(y0+w-ins))).resize((size,size),Image.LANCZOS).save(f'{G}/assets/{kind}/{k}.webp','WEBP',quality=86)
P=f'{G}/index.html';s=open(P,encoding='utf-8').read()
tag=f'/*ART:{kind}*/'
m=re.search(re.escape(tag)+r"\[([^\]]*)\]",s)
if m:
    have=re.findall(r"'([a-z_0-9]+)'",m.group(1));add=[k for k in keys if k!='-' and k not in have]
    s=s[:m.end(1)]+''.join(f",'{k}'" for k in add)+s[m.end(1):]
else:
    anchor="['human','elf','dwarf','orc','lich','troll','dragon'].forEach(r=>ART.portraits[r]"
    assert s.count(anchor)==1
    lst=','.join(f"'{k}'" for k in keys if k!='-')
    s=s.replace(anchor,f"{tag}[{lst}].forEach(k=>ART.{kind}[k]=`assets/{kind}/${{k}}.webp`);\n"+anchor)
open(P,'w',encoding='utf-8').write(s)
print('ok',kind,[k for k in keys if k!='-'])
