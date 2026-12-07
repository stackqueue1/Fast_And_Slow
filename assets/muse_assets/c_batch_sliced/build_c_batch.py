#!/usr/bin/env python3
"""Slice FastAndSlow C-batch decor sheets. C1 pieces get transparent bg;
C2/C3 are scene panels, kept as rectangular crops."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'pieces')
os.makedirs(OUT,exist_ok=True)
SHEETS={'c1':'media-generation-fastandslow-c1-areas01-03-deco-0-cb4b290c-d774-4285-aec7-769bfb99554f.png',
'c2':'media-generation-fastandslow-c2-areas04-06-deco-0-4bb6c45a-1d29-4ab9-85a3-405f793b8148.png',
'c3':'media-generation-fastandslow-c3-area07-out-deco-0-75a2b87a-7e6c-43ae-97a1-f2579182cc3c.png'}
ITEMS={
'c01_maintenance_niche':('c1',(106,66,587,566),True),
'c01_old_ferry_ticket':('c1',(74,577,426,817),True),
'c01_traveler_carved_stone':('c1',(460,575,935,842),True),
'c02_watch_platform':('c1',(993,320,1337,723),True),
'c02_laundry_ghost':('c1',(1346,204,1856,689),True),
'c02_water_gauge_pillar':('c1',(1927,93,2227,834),True),
'c03_broken_lamp':('c1',(2314,246,2658,839),True),
'c04_old_canal':('c2',(22,21,650,425),False),
'c04_water_mark_wall':('c2',(600,90,1330,425),False),
'c04_still_old_wheel':('c2',(1330,21,1899,425),False),
'c05_old_travel_pack':('c2',(650,445,1050,760),False),
'c06_tea_niche':('c2',(180,860,560,1150),False),
'c06_two_tea_cups':('c2',(280,1040,430,1130),False),
'c06_broken_chess':('c2',(560,980,1150,1258),False),
'c06_companion_silhouettes':('c2',(1350,930,1620,1258),False),
'c07_forest_viewing_stone':('c3',(69,144,859,779),False),
'c_out_cave_mouth_light':('c3',(969,143,1766,780),False),
'c_out_forest_edge':('c3',(1877,142,2668,779),False),
}
def alpha_from_bg(img,thresh=26):
    a=np.array(img.convert('RGB')).astype(int)
    border=np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)])
    bg=np.median(border,axis=0); dist=np.sqrt(((a-bg)**2).sum(axis=2))
    alpha=np.where(dist>thresh,255,0).astype(np.uint8)
    lab,n=ndimage.label(alpha>0)
    if n:
        sizes=ndimage.sum(alpha>0,lab,range(1,n+1))
        alpha[np.isin(lab,np.where(sizes<120)[0]+1)]=0
    return Image.fromarray(np.dstack([a.astype(np.uint8),alpha]),'RGBA')
def trim(img,pad=2):
    b=img.getbbox()
    return img.crop((max(0,b[0]-pad),max(0,b[1]-pad),min(img.width,b[2]+pad),min(img.height,b[3]+pad))) if b else img
sheets={k:Image.open(os.path.join(ROOT,v)) for k,v in SHEETS.items()}
manifest={'pieces':{}}; thumbs=[]
for name,(sheet,box,transparent) in ITEMS.items():
    crop=sheets[sheet].crop(box)
    piece=trim(alpha_from_bg(crop)) if transparent else crop.convert('RGBA')
    piece.save(os.path.join(OUT,name+'.png'))
    manifest['pieces'][name]={'file':f'pieces/{name}.png','size':list(piece.size),'transparent':transparent,'source_sheet':SHEETS[sheet],'source_box':list(box)}
    thumbs.append((name,piece))
json.dump(manifest,open(os.path.join(ROOT,'manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
cols,cw,ch=6,300,250; rows=(len(thumbs)+cols-1)//cols
sheet=Image.new('RGB',(cols*cw,rows*ch),(16,39,45)); d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate(thumbs):
    x,y=(i%cols)*cw,(i//cols)*ch; t=im.copy(); t.thumbnail((cw-20,ch-44),Image.NEAREST)
    sheet.paste(t,(x+(cw-t.width)//2,y+8),t); d.text((x+10,y+ch-28),name,fill=(230,235,220))
sheet.save(os.path.join(ROOT,'c_batch_contact_sheet.png'))
print('pieces',len(thumbs))
