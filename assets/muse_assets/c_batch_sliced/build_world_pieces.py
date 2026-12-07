#!/usr/bin/env python3
"""Scale C-batch transparent pieces to suggested world-pixel canvases."""
import json, os
from PIL import Image, ImageDraw
ROOT=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(ROOT,'pieces'); OUT=os.path.join(ROOT,'pieces_world')
os.makedirs(OUT,exist_ok=True)
SPEC={'c01_maintenance_niche':(48,48),'c01_old_ferry_ticket':(32,24),'c01_traveler_carved_stone':(64,32),
'c02_watch_platform':(64,64),'c02_laundry_ghost':(48,48),'c02_water_gauge_pillar':(32,80),'c03_broken_lamp':(32,56)}
manifest={}; thumbs=[]
for name,(cw,ch) in SPEC.items():
    im=Image.open(os.path.join(SRC,name+'.png')).convert('RGBA')
    scale=min(cw/im.width,ch/im.height); nw=max(1,round(im.width*scale)); nh=max(1,round(im.height*scale))
    small=im.resize((nw,nh),Image.NEAREST)
    canvas=Image.new('RGBA',(cw,ch),(0,0,0,0)); x=(cw-nw)//2; y=ch-nh
    canvas.alpha_composite(small,(x,y)); canvas.save(os.path.join(OUT,name+'.png'))
    manifest[name]={'file':f'pieces_world/{name}.png','canvas':[cw,ch],'anchor':'bottom_center','content':[nw,nh],'offset':[x,y]}
    thumbs.append((name,canvas))
json.dump(manifest,open(os.path.join(ROOT,'world_manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
cols,cw,ch=4,300,250; rows=(len(thumbs)+cols-1)//cols
sheet=Image.new('RGB',(cols*cw,rows*ch),(16,39,45)); d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate(thumbs):
    x,y=(i%cols)*cw,(i//cols)*ch; t=im.resize((im.width*3,im.height*3),Image.NEAREST)
    if t.width>cw-20 or t.height>ch-44: t.thumbnail((cw-20,ch-44),Image.NEAREST)
    sheet.paste(t,(x+(cw-t.width)//2,y+8),t); d.text((x+10,y+ch-28),f"{name} {im.width}x{im.height}",fill=(230,235,220))
sheet.save(os.path.join(ROOT,'c_batch_world_contact_sheet.png'))
print('world pieces',len(thumbs))
