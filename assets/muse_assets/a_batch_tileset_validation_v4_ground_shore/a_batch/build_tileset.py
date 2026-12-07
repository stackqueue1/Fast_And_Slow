from PIL import Image, ImageDraw
import numpy as np, json, os, zipfile
from scipy import ndimage

ROOT="workspace/fastandslow_assets/a_batch"
PIECES=os.path.join(ROOT,"pieces"); os.makedirs(PIECES,exist_ok=True)
S1="workspace/imagine_media/media-generation-fastandslow-terrain-a1-a3-rock-0-9f428ab8-7e50-48a0-a099-6f11c11253b1.webp"
S2="workspace/imagine_media/media-generation-fastandslow-terrain-a4-a6-plat-0-74aa70d0-61e6-4490-9d9b-cf304745f4ea.webp"
S3="workspace/imagine_media/media-generation-fastandslow-terrain-a7-water-s-0-e5116906-1652-4797-96be-514d8429a913.webp"
S4="workspace/imagine_media/media-generation-fastandslow-terrain-a8-backgro-0-957af68a-e238-4cf9-a998-25872c230e89.webp"
S5="workspace/fastandslow_assets/a_batch/corrections/media-generation-fastandslow-a-batch-correction-0-ec68ac0e-9628-4f4a-a184-d0f0f2411e91.png"
S6="workspace/fastandslow_assets/a_batch/corrections/media-generation-fastandslow-wall-water-ceiling-0-9a656113-1e60-4293-bee1-f0e6c861938d.png"
S7="workspace/fastandslow_assets/a_batch/corrections/media-generation-fastandslow-ground-shore-corre-0-e4285472-c948-42e2-adcf-64800784222f.png"
BG=np.array([15,40,50])

def alpha_from_bg(img, thresh=20):
    arr=np.array(img.convert('RGB')).astype(int)
    dist=np.sqrt(((arr-BG)**2).sum(axis=2))
    alpha=np.clip((dist-thresh)/28*255,0,255).astype(np.uint8)
    out=np.dstack([arr.astype(np.uint8),alpha])
    return Image.fromarray(out,'RGBA')

def trim(img, pad=2):
    a=np.array(img)[:,:,3]
    ys,xs=np.where(a>12)
    if len(xs)==0: return img
    x0=max(0,xs.min()-pad); x1=min(img.width,xs.max()+pad+1)
    y0=max(0,ys.min()-pad); y1=min(img.height,ys.max()+pad+1)
    return img.crop((x0,y0,x1,y1))

def fill_bottom(img):
    """Extend each column's lowest rock pixels downward to make a rectangular tile."""
    a=np.array(img).copy(); alpha=a[:,:,3]
    for x in range(a.shape[1]):
        ys=np.where(alpha[:,x]>20)[0]
        if len(ys)==0:
            continue
        last=int(ys.max())
        if last<a.shape[0]-1:
            src=a[max(0,last-18):last+1,x]
            for yy in range(last+1,a.shape[0]):
                a[yy,x]=src[(yy-last-1)%len(src)]
                a[yy,x,3]=255
    return Image.fromarray(a,'RGBA')

def clean_components(img, min_area=600):
    """Remove tiny disconnected debris accidentally captured in correction-sheet crops."""
    a=np.array(img).copy()
    lab,n=ndimage.label(a[:,:,3]>20)
    keep=np.zeros(n+1,dtype=bool)
    for i in range(1,n+1):
        keep[i]=int((lab==i).sum())>=min_area
    a[~keep[lab],3]=0
    return Image.fromarray(a,'RGBA')

manifest={"pieces":[],"atlas_tiles":[]}
def save_piece(img,name,source):
    p=os.path.join(PIECES,name+".png"); img.save(p)
    manifest["pieces"].append({"name":name,"file":"pieces/"+name+".png","size":[img.width,img.height],"source":source})
    return img

# --- Sheet1: 8 cols x 3 rows cell crops ---
im1=Image.open(S1)
cols=[24,260,497,734,971,1208,1444,1680]
rows=[(100,334),(466,327),(875,372)]
names1=[
 ["a1_ground_left_end","a1_ground_mid","a1_ground_mid_b","a1_ground_inner_corner","a1_ground_outer_corner","a1_ground_step","a1_rock_fill","a1_ditch"],
 ["a2_ceiling_corner_l","a2_ceiling_edge","a2_ceiling_edge_b","a2_ceiling_arch","a2_ceiling_stalactite_s","a2_ceiling_stalactite_l","a2_ceiling_roots","a2_ceiling_roots_b"],
 ["a3_wall_left","a3_wall_right","a3_wall_floor_corner","a3_wall_ceiling_corner","a3_pillar_narrow","a3_wall_wide","a3_rock_shoulder","a3_overhang"],
]
pieces={}
for r,(y,h) in enumerate(rows):
    for c,x in enumerate(cols):
        crop=im1.crop((x,y,x+215,y+h))
        piece=alpha_from_bg(crop)
        if r>0:
            arr=np.array(piece); arr[:62,:86,3]=0; piece=Image.fromarray(arr,'RGBA')
        piece=trim(piece)
        pieces[names1[r][c]]=save_piece(piece,names1[r][c],"A1-A3 sheet")

# --- Sheet2: manual boxes ---
im2=Image.open(S2)
boxes2={
 "a4_thick_platform_l":(39,166,309,432),"a4_thick_platform_r":(361,165,637,431),
 "a4_thick_platform_c":(697,166,962,430),"a4_pillar_platform":(1063,114,1233,436),
 "a4_stone_beam_end":(1355,230,1565,371),"a4_moss_ridge":(1660,229,1871,371),
 "a5_thin_platform_s":(54,663,272,696),"a5_thin_platform_m":(351,663,620,698),
 "a5_thin_platform_l":(666,659,1071,699),"a4_stone_beam":(1118,618,1883,795),
 "a6_bridge_left":(12,983,306,1218),"a6_bridge_deck":(345,1051,628,1101),
 "a6_bridge_right":(663,978,932,1218),"a6_bridge_span":(984,1046,1334,1149),
 "a6_broken_pier":(1355,1007,1636,1215),"a6_old_anchor":(1653,968,1895,1218),
}
for name,box in boxes2.items():
    piece=trim(alpha_from_bg(im2.crop(box)))
    pieces[name]=save_piece(piece,name,"A4-A6 sheet")

# --- Sheet3 water panels ---
im3=Image.open(S3)
panel_rows=[(169,515,[(26,476),(504,946),(972,1441),(1469,1892)]),
            (535,866,[(26,300),(327,613),(640,946),(972,1250),(1277,1547),(1574,1892)]),
            (887,1256,[(26,626),(656,1261),(1294,1892)])]
wnames=["a7_water_surface","a7_water_fill","a7_water_bank_left","a7_water_bank_right",
        "a7_ripple_1","a7_ripple_2","a7_ripple_3","a7_ripple_4","a7_splash","a7_moon_reflection",
        "a7_water_turbid","a7_shallow_bottom","a7_ditch_water"]
i=0
for y0,y1,cs in panel_rows:
    for x0,x1 in cs:
        crop=im3.crop((x0,y0+62,x1,y1)).convert('RGBA')
        pieces[wnames[i]]=save_piece(crop,wnames[i],"A7 water sheet"); i+=1

# --- A8 background + protagonist cutout ---
im4=Image.open(S4)
bg_layer=im4.crop((0,0,1920,620)).convert('RGBA')
pieces["a8_back_wall"]=save_piece(bg_layer,"a8_back_wall","A8 sheet top")
protag=trim(alpha_from_bg(im4.crop((995,925,1200,1115))))
pieces["protagonist_scale_ref"]=save_piece(protag,"protagonist_scale_ref","A8 combo scene")

# --- Correction sheet: ground variants, fixed thick platforms, fixed broken pier ---
im5=Image.open(S5)
correction_boxes={
 "a1_ground_variant_sparse":(49,108,608,402),
 "a1_ground_variant_moss":(679,107,1234,468),
 "a1_ground_variant_cracked":(1313,104,1875,428),
 "a4_thick_platform_fixed_center":(83,530,840,901),
 "a4_thick_platform_fixed_side":(1068,531,1841,901),
 "a6_broken_pier_fixed":(718,860,1184,1239),
}
for name,box in correction_boxes.items():
    piece=clean_components(alpha_from_bg(im5.crop(box)))
    if name=="a6_broken_pier_fixed":
        arr=np.array(piece); arr[:80,:80,3]=0; piece=Image.fromarray(arr,'RGBA')
    piece=trim(piece)
    pieces[name]=save_piece(piece,name,"A-batch correction sheet v2")
# Rectify the cracked variant's irregular lower edge for use as a rectangular tile.
cracked=pieces["a1_ground_variant_cracked"]
cracked_rectified=fill_bottom(cracked.crop((8,58,cracked.width-8,265)))
pieces["a1_ground_variant_cracked_rectified"]=save_piece(
    cracked_rectified,"a1_ground_variant_cracked_rectified","A-batch correction sheet v2, bottom rectified")

# --- Correction sheet v3: long ceiling/wall modules and water-shore panorama ---
im6=Image.open(S6)
for _name,_box in {
 "a2_ceiling_long_a":(29,78,949,274),
 "a2_ceiling_long_b":(970,78,1886,262),
 "a3_wall_left_long":(546,356,798,941),
 "a3_wall_right_long":(1140,356,1392,941),
 "a7_water_shore_panorama":(23,1000,1897,1223),
}.items():
    _piece=trim(clean_components(alpha_from_bg(im6.crop(_box)),min_area=300))
    pieces[_name]=save_piece(_piece,_name,"wall/water/ceiling correction sheet v3")

# --- Correction sheet v4: long ground strips, long rock fill, smooth shore ---
im7=Image.open(S7)
for _name,_box in {
 "a1_ground_long_a":(45,54,2196,222),
 "a1_ground_long_b":(45,266,2196,433),
 "a1_ground_long_c":(45,478,2196,638),
 "a1_rock_fill_long":(45,682,2195,846),
 "a7_water_shore_smooth":(45,878,1580,1064),
}.items():
    _piece=trim(clean_components(alpha_from_bg(im7.crop(_box)),min_area=300))
    pieces[_name]=save_piece(_piece,_name,"ground/shore correction sheet v4")

# Derived shore cutouts: remove the dark panel sky so banks can overlap water/ground.
for _name,_src,_crop in [
    ("a7_water_bank_left_cutout","a7_water_bank_left",(0,0.30,0.48,1)),
    ("a7_water_bank_right_cutout","a7_water_bank_right",(0.52,0.30,1,1)),
]:
    _p=pieces[_src]
    _cut=_p.crop((int(_p.width*_crop[0]),int(_p.height*_crop[1]),int(_p.width*_crop[2]),int(_p.height*_crop[3])))
    pieces[_name]=save_piece(trim(clean_components(alpha_from_bg(_cut),min_area=300)),_name,"A7 water sheet, shore cutout")

# --- Core atlas tiles (multiples of 16) ---
def tile_from(piece,size,crop_frac=None):
    img=piece
    if crop_frac:
        x0,y0,x1,y1=crop_frac
        img=img.crop((int(img.width*x0),int(img.height*y0),int(img.width*x1),int(img.height*y1)))
    return img.resize(size,Image.NEAREST)

def mirrored(img):
    return img.transpose(Image.FLIP_LEFT_RIGHT)

def flipped(img):
    return img.transpose(Image.FLIP_TOP_BOTTOM)

def darken(img,factor=0.85):
    a=np.array(img).astype(float); a[:,:,:3]*=factor
    return Image.fromarray(a.astype(np.uint8),'RGBA')

def fill_holes(img,edge):
    """Fill transparent holes inside a rock mass, preserving the open inner silhouette."""
    a=np.array(img).copy(); transparent=a[:,:,3]<=20
    lab,n=ndimage.label(transparent)
    keep=np.zeros(n+1,dtype=bool)
    border={'left':lab[:,0],'right':lab[:,-1],'bottom':lab[-1,:],'top':lab[0,:]}[edge]
    for i in np.unique(border):
        if i: keep[i]=True
    holes=transparent & ~keep[lab]
    a[holes]=[35,62,70,255]
    return Image.fromarray(a,'RGBA')

def fade_bottom(img,rows=14):
    a=np.array(img).astype(float)
    for i in range(rows):
        y=a.shape[0]-rows+i
        a[y,:,3]*=(1-(i+1)/rows*0.88)
    return Image.fromarray(a.astype(np.uint8),'RGBA')

def mask_shore_top(img):
    a=np.array(img).copy()
    for x in range(240,320):
        clear=int(20*(320-x)/80)
        a[:clear,x,3]=0
    return Image.fromarray(a,'RGBA')

core=[
 ("ground_long_1", fade_bottom(darken(tile_from(pieces["a1_ground_long_a"],(256,64),(0,0,0.3125,1)),0.94))),
 ("ground_long_2", fade_bottom(darken(tile_from(pieces["a1_ground_long_a"],(256,64),(0.625,0,0.9375,1)),0.94))),
 ("ground_long_3", fade_bottom(darken(tile_from(pieces["a1_ground_long_b"],(256,64),(0.3125,0,0.625,1)),0.94))),
 ("ground_long_4", fade_bottom(darken(tile_from(pieces["a1_ground_long_c"],(256,64),(0,0,0.3125,1)),0.94))),
 ("ground_long_5", fade_bottom(darken(tile_from(pieces["a1_ground_long_c"],(256,64),(0.625,0,0.9375,1)),0.94))),
 ("ground_long_6", fade_bottom(darken(tile_from(pieces["a1_ground_long_b"],(256,64),(0,0,0.3125,1)),0.94))),
 ("rock_fill_long_1", tile_from(pieces["a1_rock_fill_long"],(256,64),(0,0,0.3125,1))),
 ("rock_fill_long_2", tile_from(pieces["a1_rock_fill_long"],(256,64),(0.625,0,0.9375,1))),
 ("ceiling_long_a", fill_holes(darken(tile_from(pieces["a2_ceiling_long_a"],(256,64)),0.92),"bottom")),
 ("ceiling_long_b", fill_holes(darken(tile_from(pieces["a2_ceiling_long_b"],(256,64)),0.90),"bottom")),
 ("wall_left_long", fill_holes(darken(tile_from(pieces["a3_wall_left_long"],(64,192),(0,0.02,1,0.98)),0.90),"right")),
 ("wall_left_long_b", fill_holes(darken(flipped(tile_from(pieces["a3_wall_left_long"],(64,192),(0,0.02,1,0.98))),0.88),"right")),
 ("wall_right_long", fill_holes(darken(tile_from(pieces["a3_wall_right_long"],(64,192),(0,0.02,1,0.98)),0.90),"left")),
 ("wall_right_long_b", fill_holes(darken(flipped(tile_from(pieces["a3_wall_right_long"],(64,192),(0,0.02,1,0.98))),0.88),"left")),
 ("thick_platform", tile_from(pieces["a4_thick_platform_fixed_center"],(96,64),(0,0.156,1,1))),
 ("thick_platform_side", tile_from(pieces["a4_thick_platform_fixed_side"],(96,64),(0,0.157,1,1))),
 ("thin_platform", tile_from(pieces["a5_thin_platform_m"],(96,16))),
 ("bridge_deck", tile_from(pieces["a6_bridge_deck"],(64,16))),
 ("broken_pier", tile_from(pieces["a6_broken_pier_fixed"],(80,64))),
 ("water_surface_long", tile_from(pieces["a7_water_surface"],(128,16),(0,0.40,1,0.58))),
 ("water_fill_long", tile_from(pieces["a7_water_fill"],(128,32),(0,0.48,1,0.78))),
 ("water_bed_long", darken(tile_from(pieces["a7_water_surface"],(128,32),(0,0.68,1,1)),0.92)),
 ("water_bank_left", tile_from(pieces["a7_water_bank_left_cutout"],(64,64))),
 ("water_bank_right", tile_from(pieces["a7_water_bank_right_cutout"],(64,64))),
 ("water_shore_panorama", tile_from(pieces["a7_water_shore_smooth"],(352,96))),
 ("water_turbid", tile_from(pieces["a7_water_turbid"],(64,32),(0,0.35,1,0.75))),
 ("shallow_bottom", tile_from(pieces["a7_shallow_bottom"],(64,32),(0,0.4,1,0.85))),
]
def wrap_blend(t,band=8):
    a=np.array(t).astype(float)
    for i in range(band):
        w=(band-i)/band*0.5
        left=a[:,i].copy(); right=a[:,-1-i].copy()
        a[:,i]=left*(1-w)+right*w
        a[:,-1-i]=right*(1-w)+left*w
    return Image.fromarray(a.astype(np.uint8),'RGBA')
ground_names=("ground_long_1","ground_long_2","ground_long_3","ground_long_4","ground_long_5","ground_long_6")
def fade_bottom(img,rows=14):
    a=np.array(img).astype(float)
    for i in range(rows):
        y=a.shape[0]-rows+i
        a[y,:,3]*=(1-(i+1)/rows*0.88)
    return Image.fromarray(a.astype(np.uint8),'RGBA')

def mask_shore_top(img):
    a=np.array(img).copy()
    for x in range(240,320):
        clear=int(20*(320-x)/80)
        a[:clear,x,3]=0
    return Image.fromarray(a,'RGBA')

core=[(n, wrap_blend(t,band=12) if n in ("water_surface_long","water_fill_long","water_bed_long") else
         wrap_blend(t) if n in ground_names+("rock_fill_long_1","rock_fill_long_2","ceiling_long_a","ceiling_long_b","water_turbid","bridge_deck") else t)
      for n,t in core]

def harmonize_ground_edges(core, band=6):
    """Blend every ground variant toward one shared edge profile for cross-variant tiling."""
    ground=[np.array(t).astype(float) for n,t in core if n in ground_names]
    profile=[]
    for i in range(band):
        cols=[a[:,i] for a in ground]+[a[:,-1-i] for a in ground]
        profile.append(np.mean(cols,axis=0))
    out=[]
    for name,t in core:
        if name not in ground_names:
            out.append((name,t)); continue
        a=np.array(t).astype(float)
        for i in range(band):
            w=0.85*(band-i)/band
            a[:,i]=a[:,i]*(1-w)+profile[i]*w
            a[:,-1-i]=a[:,-1-i]*(1-w)+profile[i]*w
        out.append((name,Image.fromarray(a.astype(np.uint8),'RGBA')))
    return out
core=harmonize_ground_edges(core)
atlas=Image.new('RGBA',(1024,1024),(0,0,0,0))
x=y=0; row_h=0
for name,t in sorted(core,key=lambda nt:(-nt[1].height,-nt[1].width)):
    if x+t.width>1024: x=0; y+=row_h+16; row_h=0
    atlas.alpha_composite(t,(x,y))
    manifest["atlas_tiles"].append({"name":name,"rect":[x,y,t.width,t.height]})
    x+=t.width+16; row_h=max(row_h,t.height)
atlas_height=int(np.ceil((y+row_h)/16)*16)
atlas=atlas.crop((0,0,1024,atlas_height))
atlas.save(os.path.join(ROOT,"tileset_atlas.png"))
manifest["atlas_size"]=[atlas.width,atlas.height]
tiles=dict(core)

# --- Seam metrics: left vs right edge mean abs diff ---
def seam(t):
    a=np.array(t.convert('RGB')).astype(int)
    return round(float(np.abs(a[:,0]-a[:,-1]).mean()),1)
def edge_diff(left,right):
    a=np.array(left.convert('RGB')).astype(int); b=np.array(right.convert('RGB')).astype(int)
    return round(float(np.abs(a[:,-1]-b[:,0]).mean()),1)
manifest["seam_edge_diff"]={n:seam(tiles[n]) for n in list(ground_names)+["bridge_deck","water_surface_long","water_fill_long","water_bed_long"]}
manifest["ground_cross_variant_edge_diff_max"]=max(
    edge_diff(tiles[a],tiles[b]) for a in ground_names for b in ground_names if a!=b)

# --- Validation preview 1920x1080 = 2x of 960x540 viewport ---
S=2
prev=Image.new('RGBA',(960*S,540*S),(16,39,45,255))
bg=pieces["a8_back_wall"].resize((960*S,540*S),Image.NEAREST)
# darken bg
bg_arr=np.array(bg).astype(float); bg_arr[:,:,:3]*=0.55
prev.alpha_composite(Image.fromarray(bg_arr.astype(np.uint8),'RGBA'),(0,0))
def paste_tile(name,wx,wy):
    t=tiles[name].resize((tiles[name].width*S,tiles[name].height*S),Image.NEAREST)
    prev.alpha_composite(t,(wx*S,wy*S))
# ceiling: two long modules alternated, partly off-screen
for i,wx in enumerate(range(-32,960,256)):
    paste_tile(["ceiling_long_a","ceiling_long_b","ceiling_long_a","ceiling_long_b"][i],wx,-12)
# walls: broad long rock masses partly off-screen
for i,wy in enumerate([0,192,384]):
    paste_tile(["wall_left_long","wall_left_long_b","wall_left_long"][i],-16,wy)
    paste_tile(["wall_right_long_b","wall_right_long","wall_right_long_b"][i],912,wy)
# water: one continuous shore panorama, no repeated blocks
paste_tile("water_shore_panorama",0,448)
# ground variants rotated right 2/3
ground_sequence=["ground_long_1","ground_long_4","ground_long_6"]
for i,wx in enumerate(range(352,960,256)):
    paste_tile(["rock_fill_long_1","rock_fill_long_2","rock_fill_long_1"][i],wx,500)
    paste_tile(ground_sequence[i],wx,448)
# platforms + fixed broken pier + bridge
paste_tile("thick_platform",560,384)
paste_tile("thin_platform",360,256)
paste_tile("broken_pier",784,392)
for wx in range(672,928,64): paste_tile("bridge_deck",wx,384)
# protagonist at world height 36 -> 72px, feet on ground y=448
ph=36*S; pw=int(protag.width*ph/protag.height)
p=protag.resize((pw,ph),Image.NEAREST)
feet_y=448*S; px=520*S-pw//2
prev.alpha_composite(p,(px,feet_y-ph))
d=ImageDraw.Draw(prev)
# collision box 22x36 world
cx=520*S; d.rectangle([cx-11*S,feet_y-36*S,cx+11*S,feet_y],outline=(255,220,120,255),width=2)
d.line([cx-16,feet_y,cx+16,feet_y],fill=(255,220,120,255),width=2)
prev.convert('RGB').save(os.path.join(ROOT,"tileset_validation_preview.png"))
# grid overlay version (16 world px = 32 preview px)
grid=prev.copy(); gd=ImageDraw.Draw(grid)
for gx in range(0,1920,32): gd.line([gx,0,gx,1080],fill=(255,255,255,40),width=1)
for gy in range(0,1080,32): gd.line([0,gy,1920,gy],fill=(255,255,255,40),width=1)
grid.convert('RGB').save(os.path.join(ROOT,"tileset_validation_grid.png"))

# --- Enlarged correction review sheet ---
review=Image.new('RGBA',(1600,900),(16,39,45,255))
rd=ImageDraw.Draw(review)
rd.text((40,28),"Ground variants sequence",fill=(240,240,220,255))
for i,name in enumerate(ground_sequence):
    t=tiles[name].resize((128,128),Image.NEAREST)
    review.alpha_composite(t,(40+i*128,64))
for label,name,x,y,w,h in [
    ("thick_platform (fixed center)","thick_platform",40,300,384,256),
    ("thick_platform_side (fixed)","thick_platform_side",520,300,384,256),
    ("broken_pier (fixed)","broken_pier",1040,300,320,256),
]:
    rd.text((x,y-28),label,fill=(240,240,220,255))
    review.alpha_composite(tiles[name].resize((w,h),Image.NEAREST),(x,y))
review.convert('RGB').save(os.path.join(ROOT,"corrections_preview.png"))

# --- Wall / water / ceiling integration review sheet ---
integ=Image.new('RGBA',(1600,900),(16,39,45,255)); idr=ImageDraw.Draw(integ)
idr.text((40,28),"Ceiling long modules",fill=(240,240,220,255))
for i,name in enumerate(["ceiling_long_a","ceiling_long_b"]):
    integ.alpha_composite(tiles[name].resize((256,128),Image.NEAREST),(40+i*256,64))
idr.text((40,228),"Wall long modules (64x192)",fill=(240,240,220,255))
for i,name in enumerate(["wall_left_long","wall_left_long_b","wall_right_long","wall_right_long_b"]):
    integ.alpha_composite(tiles[name].resize((96,288),Image.NEAREST),(40+i*160,264))
idr.text((760,228),"Water shore panorama + long modules",fill=(240,240,220,255))
integ.alpha_composite(tiles["water_shore_panorama"].resize((640,192),Image.NEAREST),(760,264))
for i,name in enumerate(["water_surface_long","water_fill_long","water_bed_long"]):
    integ.alpha_composite(tiles[name].resize((384,tiles[name].height*2),Image.NEAREST),(760,520+i*80))
integ.convert('RGB').save(os.path.join(ROOT,"wall_water_ceiling_preview.png"))

with open(os.path.join(ROOT,"manifest.json"),"w",encoding="utf-8") as f:
    json.dump(manifest,f,ensure_ascii=False,indent=2)
print("pieces",len(manifest["pieces"]),"atlas tiles",len(core),"atlas",manifest["atlas_size"],
      "seam",manifest["seam_edge_diff"],"ground cross max",manifest["ground_cross_variant_edge_diff_max"])
