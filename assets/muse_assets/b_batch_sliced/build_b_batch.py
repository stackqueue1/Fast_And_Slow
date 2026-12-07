#!/usr/bin/env python3
"""Slice FastAndSlow B-batch mechanism sheets into transparent PNG pieces."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
PIECES = os.path.join(ROOT, "pieces")
os.makedirs(PIECES, exist_ok=True)

SHEETS = {
    "b1": "media-generation-fastandslow-b1-reflector-gate-0-79e31dfb-2c40-4cec-aeba-94bb3ec7967e.png",
    "arena_open": "media-generation-fastandslow-b1-sideview-arena-0-b6e5b95e-3363-4665-8f02-d2acade217cf.png",
    "b2b6": "media-generation-fastandslow-b2-b6-steles-rewar-0-2d52e273-f5ba-4bdd-976c-1abd70aa6b29.png",
    "b3": "media-generation-fastandslow-b3-lift-rope-gates-0-6435eae3-3611-4938-adc0-4ef89853104a.png",
    "b4b5": "media-generation-fastandslow-b4-b5-breakable-ro-0-c717beb0-e962-433a-a707-734fca50c132.png",
    "redo1": "media-generation-fastandslow-b-perspective-redo-0-f7af0783-0e9c-4b7d-980c-243f59b74e25.png",
    "redo2": "media-generation-fastandslow-b-perspective-redo-0-87588284-c96d-4813-a4db-149957899176.png",
}

# name -> (sheet, box)
ITEMS = {
    # perspective redo sheet 1
    "b1_reflector_l1": ("redo1", (86, 195, 622, 589)),
    "b1_reflector_l2": ("redo1", (727, 139, 1243, 589)),
    "b1_reflector_l3": ("redo1", (1384, 30, 1818, 589)),
    "b1_c_gate_closed": ("redo1", (120, 676, 793, 1235)),
    "b1_c_gate_open": ("redo1", (1060, 660, 1811, 1234)),
    # perspective redo sheet 2
    "b3_lift_shaft": ("redo2", (104, 43, 297, 664)),
    "b3_well_cover_open": ("redo2", (392, 182, 725, 470)),
    "b3_well_cover_closed": ("redo2", (752, 325, 999, 472)),
    "b3_fall_board_closed": ("redo2", (1056, 208, 1463, 504)),
    "b3_fall_board_open": ("redo2", (1493, 207, 1831, 564)),
    "b5_sinking_root_platform": ("redo2", (71, 850, 861, 1255)),
    "b5_moving_root_track": ("redo2", (973, 883, 1858, 1253)),
    # B1 original: beam + moss screen states
    "b1_light_beam": ("b1", (62, 598, 610, 730)),
    "b1_moss_screen_unlit": ("b1", (711, 524, 1214, 784)),
    "b1_moss_screen_glow": ("b1", (1341, 524, 1844, 784)),
    "b1_moss_screen_full": ("b1", (93, 887, 596, 1187)),
    # arena gate open from correction sheet
    "b3_arena_gate_open": ("arena_open", (1391, 888, 1787, 1262)),
    # B2 + B6
    "b2_net_lake_stele": ("b2b6", (109, 20, 410, 373)),
    "b2_origin_stele": ("b2b6", (585, 30, 899, 365)),
    "b2_three_leaf_mural": ("b2b6", (1065, 59, 1333, 338)),
    "b2_moon_feedback": ("b2b6", (1549, 40, 1793, 358)),
    "b2_spring_feedback": ("b2b6", (43, 446, 477, 650)),
    "b6_save_lamp_unlit": ("b2b6", (624, 389, 859, 673)),
    "b6_save_lamp_lit": ("b2b6", (1078, 381, 1317, 674)),
    "b6_climbing_claw": ("b2b6", (1557, 402, 1789, 648)),
    "b6_claw_niche": ("b2b6", (104, 696, 466, 987)),
    "b6_ra_painting_page": ("b2b6", (726, 706, 958, 979)),
    "b6_ra_painting_niche": ("b2b6", (1277, 706, 1732, 991)),
    "b6_rb_qin_score": ("b2b6", (485, 1022, 847, 1264)),
    "b6_rb_qin_platform": ("b2b6", (1093, 1064, 1460, 1263)),
    # B3 originals not replaced by redo sheets
    "b3_d_release_latch": ("b3", (214, 191, 346, 408)),
    "b3_lift_platform": ("b3", (649, 188, 1035, 436)),
    "b3_f_traction_rope": ("b3", (1900, 69, 2039, 512)),
    "b3_h_latch_closed": ("b3", (74, 805, 216, 902)),
    "b3_h_latch_open": ("b3", (295, 777, 465, 902)),
    "b3_arena_gate_closed": ("b3", (1173, 694, 1658, 1026)),
    "b3_return_ladder": ("b3", (1758, 668, 1882, 1017)),
    # B4 + B5 originals not replaced by redo sheets
    "b4_breakable_board_intact": ("b4b5", (27, 175, 430, 242)),
    "b4_breakable_slab_cracked": ("b4b5", (507, 172, 925, 246)),
    "b4_breakable_slab_broken": ("b4b5", (994, 153, 1439, 380)),
    "b4_debris": ("b4b5", (1530, 105, 1859, 381)),
    "b4_breakable_wall_intact": ("b4b5", (109, 434, 300, 827)),
    "b4_breakable_wall_cracked": ("b4b5", (536, 437, 793, 833)),
    "b4_breakable_wall_broken": ("b4b5", (965, 440, 1363, 834)),
    "b4_rubble": ("b4b5", (1413, 554, 1881, 781)),
    "b5_root_hanging_point": ("b4b5", (674, 897, 819, 1255)),
    "b5_rope_segment": ("b4b5", (1104, 889, 1167, 1244)),
}


def alpha_from_bg(img, thresh=26):
    a = np.array(img.convert("RGB")).astype(int)
    border = np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3),
                             a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
    alpha = np.where(dist > thresh, 255, 0).astype(np.uint8)
    # drop tiny specks
    lab, n = ndimage.label(alpha > 0)
    if n:
        sizes = ndimage.sum(alpha > 0, lab, range(1, n + 1))
        small = np.isin(lab, np.where(sizes < 120)[0] + 1)
        alpha[small] = 0
    out = np.dstack([a.astype(np.uint8), alpha])
    return Image.fromarray(out, "RGBA")


def trim(img, pad=2):
    bbox = img.getbbox()
    if not bbox:
        return img
    x0, y0, x1, y1 = bbox
    return img.crop((max(0, x0 - pad), max(0, y0 - pad),
                     min(img.width, x1 + pad), min(img.height, y1 + pad)))


def main():
    sheets = {k: Image.open(os.path.join(ROOT, v)) for k, v in SHEETS.items()}
    manifest = {"pieces": {}}
    thumbs = []
    for name, (sheet, box) in ITEMS.items():
        piece = trim(alpha_from_bg(sheets[sheet].crop(box)))
        path = os.path.join(PIECES, name + ".png")
        piece.save(path)
        manifest["pieces"][name] = {
            "file": f"pieces/{name}.png", "size": list(piece.size),
            "source_sheet": SHEETS[sheet], "source_box": list(box),
        }
        thumbs.append((name, piece))
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    cols, cw, ch = 6, 300, 250
    rows = (len(thumbs) + cols - 1) // cols
    sheet_img = Image.new("RGB", (cols * cw, rows * ch), (16, 39, 45))
    draw = ImageDraw.Draw(sheet_img)
    for i, (name, piece) in enumerate(thumbs):
        x, y = (i % cols) * cw, (i // cols) * ch
        t = piece.copy()
        t.thumbnail((cw - 20, ch - 44), Image.NEAREST)
        sheet_img.paste(t, (x + (cw - t.width) // 2, y + 8), t)
        draw.text((x + 10, y + ch - 28), name, fill=(230, 235, 220))
    sheet_img.save(os.path.join(ROOT, "b_batch_contact_sheet.png"))
    print(f"pieces {len(thumbs)} contact {sheet_img.size}")


if __name__ == "__main__":
    main()
