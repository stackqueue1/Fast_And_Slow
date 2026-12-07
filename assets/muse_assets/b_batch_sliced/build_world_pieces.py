#!/usr/bin/env python3
"""Scale B-batch pieces to suggested world-pixel canvases (nearest neighbour)."""
import json, os
from PIL import Image, ImageDraw
ROOT=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(ROOT,'pieces'); OUT=os.path.join(ROOT,'pieces_world')
os.makedirs(OUT,exist_ok=True)
# name: (canvas_w, canvas_h, anchor) anchor: bottom/center/top/left
SPEC={
'b1_reflector_l1':(64,64,'bottom'),'b1_reflector_l2':(64,64,'bottom'),'b1_reflector_l3':(64,64,'bottom'),
'b1_light_beam':(64,16,'left'),
'b1_moss_screen_unlit':(96,48,'bottom'),'b1_moss_screen_glow':(96,48,'bottom'),'b1_moss_screen_full':(96,48,'bottom'),
'b1_c_gate_closed':(112,80,'bottom'),'b1_c_gate_open':(112,80,'bottom'),
'b2_net_lake_stele':(32,40,'bottom'),'b2_origin_stele':(32,40,'bottom'),'b2_three_leaf_mural':(32,32,'center'),
'b2_moon_feedback':(32,40,'bottom'),'b2_spring_feedback':(64,32,'bottom'),
'b6_save_lamp_unlit':(32,48,'bottom'),'b6_save_lamp_lit':(32,48,'bottom'),'b6_climbing_claw':(32,32,'center'),
'b6_claw_niche':(48,40,'bottom'),'b6_ra_painting_page':(32,40,'center'),'b6_ra_painting_niche':(64,40,'bottom'),
'b6_rb_qin_score':(48,32,'center'),'b6_rb_qin_platform':(64,32,'bottom'),
'b3_d_release_latch':(16,32,'top'),'b3_lift_platform':(64,48,'bottom'),'b3_lift_shaft':(32,96,'top'),
'b3_f_traction_rope':(16,64,'top'),'b3_h_latch_closed':(32,16,'center'),'b3_h_latch_open':(32,16,'center'),
'b3_well_cover_closed':(64,64,'bottom'),'b3_well_cover_open':(64,64,'bottom'),
'b3_arena_gate_closed':(80,64,'bottom'),'b3_arena_gate_open':(80,64,'bottom'),
'b3_return_ladder':(16,64,'bottom'),'b3_fall_board_closed':(80,64,'bottom'),'b3_fall_board_open':(80,64,'bottom'),
'b4_breakable_board_intact':(64,16,'center'),'b4_breakable_slab_cracked':(64,16,'center'),
'b4_breakable_slab_broken':(64,32,'top'),'b4_debris':(48,40,'center'),
'b4_breakable_wall_intact':(48,64,'bottom'),'b4_breakable_wall_cracked':(48,64,'bottom'),'b4_breakable_wall_broken':(48,64,'bottom'),
'b4_rubble':(64,32,'bottom'),'b5_sinking_root_platform':(96,48,'bottom'),'b5_moving_root_track':(128,64,'top'),
'b5_root_hanging_point':(16,48,'top'),'b5_rope_segment':(16,64,'top'),
}
manifest={}; thumbs=[]
for name,(cw,ch,anchor) in SPEC.items():
    im=Image.open(os.path.join(SRC,name+'.png')).convert('RGBA')
    scale=min(cw/im.width,ch/im.height)
    nw=max(1,round(im.width*scale)); nh=max(1,round(im.height*scale))
    small=im.resize((nw,nh),Image.NEAREST)
    canvas=Image.new('RGBA',(cw,ch),(0,0,0,0))
    x=(cw-nw)//2
    y={'bottom':ch-nh,'center':(ch-nh)//2,'top':0,'left':(ch-nh)//2}[anchor]
    if anchor=='left': x=0
    canvas.alpha_composite(small,(x,y))
    canvas.save(os.path.join(OUT,name+'.png'))
    manifest[name]={'file':f'pieces_world/{name}.png','canvas':[cw,ch],'anchor':anchor,'content':[nw,nh],'offset':[x,y]}
    thumbs.append((name,canvas))
json.dump(manifest,open(os.path.join(ROOT,'world_manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
cols,cw,ch=6,300,250; rows=(len(thumbs)+cols-1)//cols
sheet=Image.new('RGB',(cols*cw,rows*ch),(16,39,45)); d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate(thumbs):
    x,y=(i%cols)*cw,(i//cols)*ch
    t=im.resize((im.width*3,im.height*3),Image.NEAREST)
    if t.width>cw-20 or t.height>ch-44: t.thumbnail((cw-20,ch-44),Image.NEAREST)
    sheet.paste(t,(x+(cw-t.width)//2,y+8),t)
    d.text((x+10,y+ch-28),f"{name} {im.width}x{im.height}",fill=(230,235,220))
sheet.save(os.path.join(ROOT,'b_batch_world_contact_sheet.png'))
print('world pieces',len(thumbs))
