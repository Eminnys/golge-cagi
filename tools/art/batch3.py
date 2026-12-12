"""3. parti: setler halinde gelen 3x3 kolajlar. Kullanım: python3 batch3.py <set_no> [anahtar ...]"""
import sys,os
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
from process_items import cut,fit,fill_holes,OUT
U='/mnt/user-data/uploads/'
SETS={
 1:('743cc3d8',[('longbow',1,3,45,0),('elfblade',1,2,45,0),('waybread',1,1,0,1),
                ('moonbow',1,3,45,0),('foreststaff',1,3,45,0),('worldbranch',1,2,45,0),
                ('galebow',1,3,45,0),('lifebloom',1,1,0,1),('moonarrows',1,2,45,0)]),
 2:('54579190',[('dryadseed',1,1,0,0),('windboots',1,1,0,1),('anvil',2,1,0,0),
                ('starsteel',2,2,0,1),('ale',1,1,0,0),('runicaxe',2,2,0,0),
                ('magmashield',2,2,0,1),('kinghammer',2,2,0,0),('forgeaxe',2,2,0,0)]),
 3:('0499b981',[('bastion',2,2,0,1),('forgehelm',1,1,0,1),('bombkeg',2,2,0,1),
                ('club',1,3,45,0),('meat',1,1,0,0),('drum',2,2,0,0),
                ('boneshield',2,2,0,1),('bloodaxe',2,2,0,0),('totem',1,2,0,0)]),
 4:('4c8db33a',[('warlordarmor',2,2,0,1),('plaguecleaver',1,2,45,0),('skullcrusher',1,3,45,0),
                ('roast',1,1,0,0),('skullbanner',1,2,0,0),('grog',1,1,0,0),
                ('tower',2,3,0,1),('holyspear',1,3,45,0),('sacredwall',2,3,0,1)]),
 5:('19ff2674',[('thornarmor',2,2,0,1),('shadowdagger',1,1,0,0),('savagehelm',1,1,0,1),
                ('amethyst',1,1,0,0),('cauldron',2,2,0,0),('lightning',1,3,45,0),
                ('shadowcloak',2,2,0,1),('vampirering',1,1,0,0),('heroblade',1,2,45,0)]),
 6:('26eb12a2',[('crystalshield',2,2,0,1),('bloodspear',1,3,45,0),('warplate',2,2,0,1),
                ('archring',1,1,0,0),('dawnblade',1,3,0,0),('winterstaff',1,3,45,0),
                ('adamant',2,2,0,1),('soulscythe',1,3,45,0),('demonblade',1,3,45,0)]),
 7:('bcac527d',[('bloodchalice',1,1,0,1),('timeshard',1,1,0,1),('bloodmoon',1,1,0,1),
                ('titanheart',1,1,0,1),('mirrorshield',1,1,0,1),('starchart',1,1,0,1),
                ('hydrafang',1,1,0,0),('worldseed',1,1,0,0)]),
}
STRICT={'moonbow','worldbranch','lifebloom','foreststaff','dryadseed','runicaxe','magmashield','forgeaxe','plaguecleaver','holyspear','sacredwall','shadowdagger','amethyst','lightning','vampirering','heroblade','cauldron','crystalshield','bloodspear','dawnblade','winterstaff','soulscythe','demonblade','archring','timeshard','bloodmoon','hydrafang','worldseed','bloodchalice'}
INS=.095
def cell(f,i):
    im=Image.open(U+f+'-image.jpg').convert('RGB');W,H=im.size;r,c=(i-1)//3,(i-1)%3
    x0,y0,x1,y1=c*W/3,r*H/3,(c+1)*W/3,(r+1)*H/3;ins=INS*W/3
    return im.crop((int(x0+ins),int(y0+ins),int(x1-ins),int(y1-ins)))
def sfit(im,w,h):
    bb=im.getchannel('A').point(lambda v:255 if v>110 else 0).getbbox()
    return fit(im.crop(bb) if bb else im,w,h,.03)
if __name__=='__main__':
    n=int(sys.argv[1]);only=set(sys.argv[2:]);f,L=SETS[n]
    for i,(k,w,h,rot,fill) in enumerate(L,1):
        if only and k not in only: continue
        src=cell(f,i);im=cut(src)
        if fill: im=fill_holes(im,src)
        if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
        (sfit if k in STRICT else fit)(im,w,h).save(f'{OUT}/{k}.webp','WEBP',quality=86,method=6)
        print(k,end=' ',flush=True)
    print('OK')
