#!/usr/bin/env python3
"""Build D/E world-pixel pieces per DE calibration suggestion (group-locked scales)."""
import json, os, statistics
from PIL import Image, ImageDraw
ROOT=os.path.dirname(os.path.abspath(__file__))
def group_of(name):
    parts=name.split('_')
    if name.startswith('e_jump_attack'): return 'e_jump_attack'
    return '_'.join(parts[:2])
E_TARGET={'e_idle':36,'e_run':32,'e_jump':40,'e_climb':50,'e_wall':40,'e_swim':26,'e_attack':36,'e_jump_attack':40,'e_interact':36,'e_hurt':36,'e_rest':30}
D_CANVAS={'beetle':(64,56),'snail':(56,40),'frog':(56,40),'moth':(64,56),'katydid':(64,48)}
D_TARGET={'beetle':35,'snail':31,'frog':29,'moth':45,'katydid':41}
def build(batch_dir, canvas_fn, target_fn, group_fn, anchor_fn):
    src=os.path.join(ROOT,batch_dir,'pieces'); out=os.path.join(ROOT,batch_dir,'pieces_world')
    os.makedirs(out,exist_ok=True)
    names=sorted(f[:-4] for f in os.listdir(src) if f.endswith('.png'))
    groups={}
    for n in names: groups.setdefault(group_fn(n),[]).append(n)
    scales={}
    for g,ns in groups.items():
        heights=[Image.open(os.path.join(src,n+'.png')).height for n in ns]
        scales[g]=target_fn(g)/statistics.median(heights)
    manifest={'pieces':{},'group_scales':scales}; thumbs=[]
    for n in names:
        im=Image.open(os.path.join(src,n+'.png')).convert('RGBA')
        s=scales[group_fn(n)]
        nw=max(1,round(im.width*s)); nh=max(1,round(im.height*s))
        small=im.resize((nw,nh),Image.NEAREST)
        cw,ch=canvas_fn(n)
        if nw>cw or nh>ch:
            fit=min(cw/nw,ch/nh); small=small.resize((max(1,int(nw*fit)),max(1,int(nh*fit))),Image.NEAREST); nw,nh=small.size
        canvas=Image.new('RGBA',(cw,ch),(0,0,0,0))
        ax,ay=anchor_fn(n,cw,ch)
        canvas.paste(small,(ax-nw//2,ay-nh),small)
        canvas.save(os.path.join(out,n+'.png'))
        manifest['pieces'][n]={'file':f'pieces_world/{n}.png','canvas':[cw,ch],'content':[nw,nh],'anchor':[ax,ay],'group':group_fn(n),'scale':s}
        thumbs.append((n,canvas))
    json.dump(manifest,open(os.path.join(ROOT,batch_dir,'world_manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    cols=6; scale=4; cw=max(t[1].width for t in thumbs)*scale; ch=max(t[1].height for t in thumbs)*scale+24
    rows=(len(thumbs)+cols-1)//cols
    sheet=Image.new('RGB',(cols*cw,rows*ch),(16,39,45)); d=ImageDraw.Draw(sheet)
    for i,(n,im) in enumerate(thumbs):
        x,y=(i%cols)*cw,(i//cols)*ch
        big=im.resize((im.width*scale,im.height*scale),Image.NEAREST)
        sheet.paste(big,(x+(cw-big.width)//2,y),big); d.text((x+6,y+ch-18),n,fill=(230,235,220))
    sheet.save(os.path.join(ROOT,batch_dir,f"{batch_dir.split('_')[0]}_batch_world_contact_sheet.png"))
    print(batch_dir,len(thumbs),scales)
# E: 80x56, foot anchor (40,52); swim/climb center-ish via same anchor bottom
build('e_protagonist',lambda n:(80,56),lambda g:E_TARGET[g],group_of,lambda n,cw,ch:(40,52))
# D: per-enemy canvas, bottom-center (moth/katydid center -> use bottom for simplicity of ground, canvas center vertical offset)
def d_group(n):
    enemy=n.split('_')[1]
    if n=='d_moth_attack_4': return 'moth4'
    return enemy+('_idle' if n.endswith('_idle') else '_attack')
build('d_batch',lambda n:D_CANVAS[n.split('_')[1]],lambda g:D_TARGET[g.rstrip('4').split('_')[0]],d_group,lambda n,cw,ch:(cw//2,ch-2))
