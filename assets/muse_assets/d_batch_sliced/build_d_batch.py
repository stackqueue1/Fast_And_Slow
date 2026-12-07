#!/usr/bin/env python3
"""Slice FastAndSlow D-batch enemy static + attack frames."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'pieces')
os.makedirs(OUT,exist_ok=True)
SHEETS={
'ground':'media-generation-fastandslow-d-enemies-ground-0-d0144ff5-4799-4605-80a8-c90e15f6e7c2.png',
'flying':'media-generation-fastandslow-d-enemies-flying-0-4db26bd2-ce77-489a-b8fc-44cfd0899f8d.png',
'ground_attack':'media-generation-fastandslow-d-enemies-ground-a-0-ab6184f1-49f4-4f7e-9e49-294a7628d9d3.png',
'flying_attack':'media-generation-fastandslow-d-enemies-flying-a-0-8b37ac23-a1a7-47ad-b949-29571b207cff.png',
'beetle_redo':'media-generation-fastandslow-d-beetle-attack-re-0-737bfc45-b116-4f91-a334-2472e16f3cc4.png',
'snail_redo':'media-generation-fastandslow-d-snail-attack-red-0-af601b89-ed44-455a-bb6a-0f7ed86066a4.png',
'moth_redo':'media-generation-fastandslow-d-moth-attack-redo-0-c39300f6-4056-4fdf-a926-341ca1b06366.png',
'moth4_redo':'media-generation-fastandslow-d-moth-attack-4-re-0-8e618f57-3bbe-4b56-aaf7-f29a6ed9d4e1.png'}
ITEMS={
'd_beetle_idle':('ground',(45,219,945,779)),
'd_snail_idle':('ground',(944,194,1842,769)),
'd_frog_idle':('ground',(1920,240,2674,787)),
'd_moth_idle':('flying',(70,182,916,1046)),
'd_katydid_idle':('flying',(986,272,1869,1099)),
'd_beetle_attack_1':('beetle_redo',(32,120,604,735)),
'd_beetle_attack_2':('beetle_redo',(592,230,1237,734)),
'd_beetle_attack_3':('beetle_redo',(1193,295,1947,696)),
'd_beetle_attack_4':('beetle_redo',(1931,268,2609,735)),
'd_snail_attack_1':('snail_redo',(13,394,549,806)),
'd_snail_attack_2':('snail_redo',(563,389,1112,806)),
'd_snail_attack_3':('snail_redo',(1127,386,1680,822)),
'd_snail_attack_4':('snail_redo',(1680,386,2216,822)),
'd_frog_attack_1':('ground_attack',(31,924,448,1219)),
'd_frog_attack_2':('ground_attack',(532,870,951,1224)),
'd_frog_attack_3':('ground_attack',(934,852,1512,1195)),
'd_frog_attack_4':('ground_attack',(1473,924,1885,1218)),
'd_moth_attack_1':('moth_redo',(42,274,626,674)),
'd_moth_attack_2':('moth_redo',(606,232,1297,776)),
'd_moth_attack_3':('moth_redo',(1382,218,1972,767)),
'd_moth_attack_4':('moth4_redo',(0,0,1392,1536)),
'd_katydid_attack_1':('flying_attack',(16,650,506,1074)),
'd_katydid_attack_2':('flying_attack',(568,578,1092,1043)),
'd_katydid_attack_3':('flying_attack',(1127,607,1742,1066)),
'd_katydid_attack_4':('flying_attack',(1725,638,2195,1090)),
}
def alpha_from_bg(img,thresh=26):
    a=np.array(img.convert('RGB')).astype(int)
    border=np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)])
    bg=np.median(border,axis=0); dist=np.sqrt(((a-bg)**2).sum(axis=2))
    alpha=np.where(dist>thresh,255,0).astype(np.uint8)
    lab,n=ndimage.label(alpha>0)
    if n:
        sizes=ndimage.sum(alpha>0,lab,range(1,n+1))
        alpha[np.isin(lab,np.where(sizes<3000)[0]+1)]=0
    return Image.fromarray(np.dstack([a.astype(np.uint8),alpha]),'RGBA')
def trim(img,pad=2):
    b=img.getbbox()
    return img.crop((max(0,b[0]-pad),max(0,b[1]-pad),min(img.width,b[2]+pad),min(img.height,b[3]+pad))) if b else img
sheets={k:Image.open(os.path.join(ROOT,v)) for k,v in SHEETS.items()}
manifest={'pieces':{}}; thumbs=[]
for name,(sheet,box) in ITEMS.items():
    piece=trim(alpha_from_bg(sheets[sheet].crop(box)))
    piece.save(os.path.join(OUT,name+'.png'))
    manifest['pieces'][name]={'file':f'pieces/{name}.png','size':list(piece.size),'source_sheet':SHEETS[sheet],'source_box':list(box)}
    thumbs.append((name,piece))
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
cols,cw,ch=5,360,280; rows=(len(thumbs)+cols-1)//cols
sheet=Image.new('RGB',(cols*cw,rows*ch),(16,39,45)); d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate(thumbs):
    x,y=(i%cols)*cw,(i//cols)*ch; t=im.copy(); t.thumbnail((cw-20,ch-44),Image.NEAREST)
    sheet.paste(t,(x+(cw-t.width)//2,y+8),t); d.text((x+10,y+ch-28),name,fill=(230,235,220))
sheet.save(os.path.join(ROOT,'d_batch_contact_sheet.png'))
print('pieces',len(thumbs))
