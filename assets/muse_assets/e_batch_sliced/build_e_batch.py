#!/usr/bin/env python3
"""Slice FastAndSlow E-batch protagonist frames per checklist."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'pieces')
os.makedirs(OUT,exist_ok=True)
SHEETS={
'loco':'media-generation-fastandslow-protagonist-locomo-0-b16dc982-da43-460f-bbb5-8e9ae9258190.png',
'combat':'media-generation-fastandslow-protagonist-combat-0-ea285a48-80ed-4e75-bccf-0e3e7196e5e8.png',
'jump':'media-generation-fastandslow-protagonist-jump-r-0-62acd106-9f60-44db-b69f-872daec3072e.png',
'hurt':'media-generation-fastandslow-protagonist-hurt-r-0-b4c15ba0-af8a-428d-a65d-cac2c9c6b411.png',
'climb':'media-generation-fastandslow-protagonist-climb-0-0b72e6e8-267c-4a49-b854-672a6f877b3f.png',
'swim':'media-generation-fastandslow-protagonist-swim-n-0-31ceb7bd-7bcc-4302-8ca9-ee9b27d0d69b.png'}
# idle pick frames 1,3,4,6 (avoid frame2 breath); ground attack 1-3 only
ITEMS={
'e_idle_1':('loco',(104,37,411,286)),'e_idle_2':('loco',(839,26,1159,267)),
'e_idle_3':('loco',(1185,45,1486,266)),'e_idle_4':('loco',(1957,45,2248,261)),
'e_run_1':('loco',(110,323,493,524)),'e_run_2':('loco',(550,309,932,514)),
'e_run_3':('loco',(993,304,1384,509)),'e_run_4':('loco',(1456,301,1835,488)),
'e_run_5':('loco',(1883,309,2267,508)),'e_run_6':('loco',(2312,293,2692,505)),
'e_jump_1':('jump',(60,813,353,1173)),'e_jump_2':('jump',(371,813,659,1173)),
'e_jump_3':('jump',(677,813,968,1173)),'e_jump_4':('jump',(986,813,1272,1173)),
'e_jump_5':('jump',(1290,813,1568,1173)),'e_jump_6':('jump',(1586,813,1860,1173)),
'e_climb_1':('climb',(106,155,494,705)),'e_climb_2':('climb',(607,118,995,788)),
'e_climb_3':('climb',(1140,123,1545,709)),
'e_wall_1':('climb',(1704,291,2062,813)),'e_wall_2':('climb',(2222,285,2592,813)),
'e_swim_1':('swim',(113,571,577,939)),'e_swim_2':('swim',(627,573,1090,937)),
'e_swim_3':('swim',(1135,562,1589,926)),'e_swim_4':('swim',(1646,593,2107,923)),
'e_attack_1':('combat',(44,80,450,414)),'e_attack_2':('combat',(464,116,978,414)),
'e_attack_3':('combat',(1019,89,1538,414)),
'e_jump_attack_1':('combat',(104,439,451,846)),'e_jump_attack_2':('combat',(510,480,923,808)),
'e_jump_attack_3':('combat',(1016,471,1410,815)),
'e_interact_1':('combat',(1489,533,1740,871)),'e_interact_2':('combat',(42,939,300,1217)),
'e_hurt_1':('hurt',(1127,808,1484,1173)),'e_hurt_2':('hurt',(1503,808,1859,1172)),
'e_rest_1':('combat',(1139,942,1405,1239)),'e_rest_2':('combat',(1522,941,1785,1237)),
}
TAIL_TIP={'e_jump_1','e_jump_2','e_jump_3','e_jump_4','e_jump_5','e_jump_6','e_hurt_1','e_hurt_2'}
def alpha_from_bg(img,thresh=30):
    a=np.array(img.convert('RGB')).astype(int)
    border=np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)])
    bg=np.median(border,axis=0); dist=np.sqrt(((a-bg)**2).sum(axis=2))
    alpha=np.where(dist>thresh,255,0).astype(np.uint8)
    lab,n=ndimage.label(alpha>0)
    if n:
        sizes=ndimage.sum(alpha>0,lab,range(1,n+1))
        alpha[np.isin(lab,np.where(sizes<250)[0]+1)]=0
        # drop ground shadow: keep largest component only
        lab2,n2=ndimage.label(alpha>0)
        if n2>1:
            sizes2=ndimage.sum(alpha>0,lab2,range(1,n2+1))
            alpha[lab2!=int(np.argmax(sizes2))+1]=0
    return Image.fromarray(np.dstack([a.astype(np.uint8),alpha]),'RGBA')
def trim(img,pad=2):
    b=img.getbbox()
    return img.crop((max(0,b[0]-pad),max(0,b[1]-pad),min(img.width,b[2]+pad),min(img.height,b[3]+pad))) if b else img
TIP_POS={'e_jump_1':(0.24,0.90),'e_jump_2':(0.24,0.90),'e_jump_3':(0.24,0.90),'e_hurt_1':(0.10,0.92)}
def add_tail_tip(img,name=''):
    """Add silver tip at leftmost opaque point in lower 45% (blunt spear tail)."""
    a=np.array(img); alpha=a[:,:,3]>0
    ys,xs=np.where(alpha)
    lower=ys>img.height*0.55
    if not lower.any(): return img
    idx=np.argmin(xs[lower]); y=int(ys[lower][idx]); x=int(xs[lower][idx])
    if name in TIP_POS: x=int(img.width*TIP_POS[name][0]); y=int(img.height*TIP_POS[name][1])
    pad=22
    canvas=Image.new('RGBA',(img.width+pad,img.height),(0,0,0,0))
    canvas.paste(img,(pad,0),img); d=ImageDraw.Draw(canvas)
    d.polygon([(pad+x,y-7),(pad+x,y+7),(pad+x-pad+2,y+3)],fill=(205,212,218,255),outline=(70,80,88,255))
    return trim(canvas)
sheets={k:Image.open(os.path.join(ROOT,v)) for k,v in SHEETS.items()}
manifest={'pieces':{}}; thumbs=[]
for name,(sheet,box) in ITEMS.items():
    piece=trim(alpha_from_bg(sheets[sheet].crop(box)))
    if name in TAIL_TIP: piece=add_tail_tip(piece,name)
    piece.save(os.path.join(OUT,name+'.png'))
    manifest['pieces'][name]={'file':f'pieces/{name}.png','size':list(piece.size),'source_sheet':SHEETS[sheet],'source_box':list(box),'tail_tip_added':name in TAIL_TIP}
    thumbs.append((name,piece))
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
cols,cw,ch=6,320,260; rows=(len(thumbs)+cols-1)//cols
sheet=Image.new('RGB',(cols*cw,rows*ch),(16,39,45)); d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate(thumbs):
    x,y=(i%cols)*cw,(i//cols)*ch; t=im.copy(); t.thumbnail((cw-20,ch-44),Image.NEAREST)
    sheet.paste(t,(x+(cw-t.width)//2,y+8),t); d.text((x+10,y+ch-28),name,fill=(230,235,220))
sheet.save(os.path.join(ROOT,'e_batch_contact_sheet.png'))
print('pieces',len(thumbs))
