"""
Build Smooth Anti-Aliased 2-Bone IK Pose Guide Cards (Green & Magenta)
======================================================================
Converts clean-room CC0 2-Bone IK mannequin sheets (from mannequins_src/) into
smooth, non-pixelated high-resolution pose guide cards:
  - topdown4 / iso8 locomotion cycles -> 4:3 (1600x1200) 2x4 8-frame cards
  - universal everyday NPC actions    -> 16:9 (1600x900) 1x4 4-frame cards

Why smooth them?
  Smoothing away pixel stair-steps ensures AI image generators treat Image 2 purely
  as an anatomical gait & proportion guide — never mimicking blocky pixel edges!
"""

import os
import json
import argparse
import numpy as np
from PIL import Image, ImageFilter

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHROMA_RGB = {
    "green": (0, 255, 0, 255),
    "magenta": (255, 0, 255, 255),
}

PERSP_ROWS = {
    "topdown4": {"S": 0, "E": 1, "N": 2},
    "iso8": {"S": 0, "SE": 1, "E": 2, "NE": 3, "N": 4},
}


def smooth_upscale_cell(fr, target_px=640, blur_radius=2.0):
    """Upscale 128x128 CC0 mannequin smoothly so AI never copies blocky edges."""
    up = fr.resize((target_px, target_px), Image.BICUBIC).filter(
        ImageFilter.GaussianBlur(radius=blur_radius)
    )
    arr = np.array(up)
    alpha = np.clip((arr[..., 3].astype(np.float32) - 115.0) * 5.0, 0, 255).astype(np.uint8)
    arr[..., 3] = alpha
    return Image.fromarray(arr, "RGBA")


def build_locomotion_cards(perspectives=("topdown4",), cycles=("idle", "walk", "run"), chromas=("green", "magenta")):
    catalog = {"version": "1.0", "layout": "4:3 2x4 (1600x1200)", "cards": {}}
    cell = 128
    W, H = 1600, 1200
    slot_w, slot_h = W // 4, H // 2

    for persp in perspectives:
        catalog["cards"][persp] = {}
        for chroma in chromas:
            bg_rgba = CHROMA_RGB[chroma]
            out_dir = os.path.join(SKILL_ROOT, "pose_cards", persp, chroma)
            os.makedirs(out_dir, exist_ok=True)
            catalog["cards"][persp][chroma] = {}

            for cycle in cycles:
                src_path = os.path.join(SKILL_ROOT, "mannequins_src", "heroic_128", persp, f"{cycle}.png")
                if not os.path.exists(src_path):
                    continue
                sheet = Image.open(src_path).convert("RGBA")
                catalog["cards"][persp][chroma][cycle] = {}

                for dir_code, row_idx in PERSP_ROWS[persp].items():
                    canvas = Image.new("RGBA", (W, H), bg_rgba)
                    for f in range(8):
                        r, c = f // 4, f % 4
                        fr = sheet.crop((f * cell, row_idx * cell, (f + 1) * cell, (row_idx + 1) * cell))
                        up = smooth_upscale_cell(fr, target_px=640, blur_radius=2.0)
                        x0 = c * slot_w + (slot_w - up.width) // 2
                        y0 = r * slot_h + (slot_h - up.height) // 2 + 25
                        canvas.alpha_composite(up, (x0, y0))

                    fname = f"pose_{cycle}_{dir_code}_2x4.png"
                    out_path = os.path.join(out_dir, fname)
                    canvas.convert("RGB").save(out_path, optimize=True)
                    rel = f"pose_cards/{persp}/{chroma}/{fname}"
                    catalog["cards"][persp][chroma][cycle][dir_code] = rel

    cat_path = os.path.join(SKILL_ROOT, "pose_cards", "POSE_CATALOG.json")
    with open(cat_path, "w", encoding="utf-8") as fp:
        json.dump(catalog, fp, indent=2, ensure_ascii=False)
    return cat_path


def build_action_cards(chromas=("green", "magenta")):
    """Optional: generates smooth 16:9 1x4 cards for the 14 CC0 everyday NPC action skeletons."""
    act_cat_path = os.path.join(SKILL_ROOT, "mannequins_src", "actions", "ACTIONS_CATALOG.json")
    if not os.path.exists(act_cat_path):
        return 0
    with open(act_cat_path, "r", encoding="utf-8") as fp:
        act_cat = json.load(fp)

    W, H = 1600, 900
    slot_w = W // 4
    count = 0
    for chroma in chromas:
        bg_rgba = CHROMA_RGB[chroma]
        out_dir = os.path.join(SKILL_ROOT, "pose_cards", "actions", chroma)
        os.makedirs(out_dir, exist_ok=True)
        for act in act_cat.get("actions", []):
            aid = act["id"]
            src_path = os.path.join(SKILL_ROOT, "mannequins_src", "actions", f"{aid}_skeleton.png")
            if not os.path.exists(src_path):
                continue
            sheet = Image.open(src_path).convert("RGBA")
            cell = sheet.width // 4
            n_rows = sheet.height // cell
            dir_rows = [("SE", 0)]
            if n_rows >= 3:
                dir_rows.append(("NE", 2))
            for dir_code, row_idx in dir_rows:
                canvas = Image.new("RGBA", (W, H), bg_rgba)
                for f in range(4):
                    fr = sheet.crop((f * cell, row_idx * cell, (f + 1) * cell, (row_idx + 1) * cell))
                    up = smooth_upscale_cell(fr, target_px=560, blur_radius=2.2)
                    x0 = f * slot_w + (slot_w - up.width) // 2
                    y0 = (H - up.height) // 2 + 20
                    canvas.alpha_composite(up, (x0, y0))
                suffix = "" if dir_code == "SE" else f"_{dir_code}"
                out_path = os.path.join(out_dir, f"pose_{aid}{suffix}_1x4.png")
                canvas.convert("RGB").save(out_path, optimize=True)
                count += 1
    return count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perspectives", nargs="+", default=["topdown4"], choices=["topdown4", "iso8"])
    ap.add_argument("--cycles", nargs="+", default=["idle", "walk", "run"], choices=["idle", "walk", "run"])
    ap.add_argument("--chromas", nargs="+", default=["green", "magenta"], choices=["green", "magenta"])
    ap.add_argument("--with-actions", action="store_true", help="Also build smooth 16:9 1x4 cards for 14 NPC actions")
    args = ap.parse_args()

    cat_path = build_locomotion_cards(args.perspectives, args.cycles, args.chromas)
    print(f"Built locomotion smooth pose cards -> {cat_path}")
    if args.with_actions:
        n = build_action_cards(args.chromas)
        print(f"Built {n} smooth NPC action pose cards.")


if __name__ == "__main__":
    main()
