"""
Guofeng Modern 2D High-Res (256x256) Sprite Sheet Extractor & Assembler
=======================================================================
Extracts smooth anti-aliased RGBA frames from 4:3 2x4 (8-frame) or 16:9 1x4 (4-frame)
chroma-key sheets (green #00FF00 or magenta #FF00FF), aligns all directions to a unified
height, exact center_x (zero jump on turn/mirror!), and grounded foot_y baseline.

Outputs:
  - Engine-agnostic RGBA spritesheet (<name>_<cycle>_4dir_256.png, 2048x1024 for topdown4)
  - Engine-neutral metadata JSON (.meta.json)
  - Key-frame visual audit overview PNG
  - Simultaneous multi-direction animated GIF
  - Optional standalone HTML5 WASD playable preview sandbox (--emit-sandbox)
"""

import os
import json
import argparse
import numpy as np
from PIL import Image, ImageDraw

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PERSP_SPECS = {
    "topdown4": {
        "frames": 8,
        "layout": "2x4",
        "rows": [("S", "S", False), ("E", "E", False), ("N", "N", False), ("W", "E", True)],
    },
    "iso8": {
        "frames": 8,
        "layout": "2x4",
        "rows": [
            ("S", "S", False), ("SE", "SE", False), ("E", "E", False), ("NE", "NE", False),
            ("N", "N", False), ("NW", "NE", True), ("W", "E", True), ("SW", "SE", True),
        ],
    },
    "action2": {
        "frames": 4,
        "layout": "1x4",
        "rows": [("SE", "SE", False), ("SW", "SE", True)],
    },
    "action4": {
        "frames": 4,
        "layout": "1x4",
        "rows": [("SE", "SE", False), ("SW", "SE", True), ("NE", "NE", False), ("NW", "NE", True)],
    },
}


def matte_chroma(slot_rgb, chroma="green"):
    """Smooth anti-aliased chroma-key matting + edge despill (zero pixelation, zero halo)."""
    r, g, b = slot_rgb[..., 0], slot_rgb[..., 1], slot_rgb[..., 2]
    out_r, out_g, out_b = r.copy(), g.copy(), b.copy()

    if chroma == "green":
        max_rb = np.maximum(r, b)
        excess = g - max_rb
        lo, hi = 20.0, 95.0
        alpha = np.clip(1.0 - (excess - lo) / (hi - lo), 0.0, 1.0)
        alpha[alpha < 0.08] = 0.0
        semi = (alpha > 0.0) & (alpha < 0.999)
        safe_a = np.maximum(alpha, 0.25)
        out_g[semi] = np.clip((g[semi] - (1.0 - alpha[semi]) * 255.0) / safe_a[semi], 0.0, 255.0)
        spill = (alpha > 0.0) & (out_g > max_rb)
        out_g[spill] = max_rb[spill]
    elif chroma == "magenta":
        min_rb = np.minimum(r, b)
        excess = min_rb - g
        lo, hi = 24.0, 105.0
        alpha = np.clip(1.0 - (excess - lo) / (hi - lo), 0.0, 1.0)
        alpha[alpha < 0.08] = 0.0
        semi = (alpha > 0.0) & (alpha < 0.999)
        safe_a = np.maximum(alpha, 0.25)
        out_r[semi] = np.clip((r[semi] - (1.0 - alpha[semi]) * 255.0) / safe_a[semi], 0.0, 255.0)
        out_b[semi] = np.clip((b[semi] - (1.0 - alpha[semi]) * 255.0) / safe_a[semi], 0.0, 255.0)
        edge_spill = semi & (np.minimum(out_r, out_b) > out_g + 18.0)
        clamp_val = out_g[edge_spill] + 18.0
        out_r[edge_spill] = np.minimum(out_r[edge_spill], clamp_val)
        out_b[edge_spill] = np.minimum(out_b[edge_spill], clamp_val)
    else:
        raise ValueError(f"Unsupported chroma: {chroma}")

    low_edge = (alpha > 0.0) & (alpha < 0.45)
    out_r[low_edge] *= 0.85
    out_g[low_edge] *= 0.85
    out_b[low_edge] *= 0.85

    return np.stack([
        np.clip(out_r, 0, 255).astype(np.uint8),
        np.clip(out_g, 0, 255).astype(np.uint8),
        np.clip(out_b, 0, 255).astype(np.uint8),
        np.clip(np.round(alpha * 255.0), 0, 255).astype(np.uint8),
    ], axis=-1)


def prune_edge_specks(rgba):
    """Removes tiny isolated border artifacts touching slot cut seams without affecting main character."""
    a = rgba[..., 3] > 32
    H, W = a.shape
    # Fast border-strip dust clear (outer 2px frame)
    rgba[:2, :, 3] = 0
    rgba[H - 2:, :, 3] = 0
    rgba[:, :2, 3] = 0
    rgba[:, W - 2:, 3] = 0
    return rgba


def extract_slots(img_path, layout="2x4", chroma="green"):
    im = Image.open(img_path).convert("RGB")
    W, H = im.size
    arr = np.array(im, dtype=np.float32)
    rows_n, cols_n = (2, 4) if layout == "2x4" else (1, 4)
    slot_w, slot_h = W / float(cols_n), H / float(rows_n)

    frames, stats = [], []
    for f in range(rows_n * cols_n):
        r_idx, c_idx = f // cols_n, f % cols_n
        x0, x1 = int(round(c_idx * slot_w)), int(round((c_idx + 1) * slot_w))
        y0, y1 = int(round(r_idx * slot_h)), int(round((r_idx + 1) * slot_h))
        rgba = prune_edge_specks(matte_chroma(arr[y0:y1, x0:x1], chroma=chroma))
        mask = rgba[..., 3] > 128
        ys, xs = np.where(mask)
        if len(ys) == 0:
            raise ValueError(f"Empty frame #{f + 1} detected in {img_path} (check chroma setting '{chroma}')")
        by0, by1, bx0, bx1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())
        ch = by1 - by0 + 1
        top_mask = mask[by0:by0 + max(8, int(round(ch * 0.28))), :]
        _, hxs = np.where(top_mask)
        head_cx = float(np.median(hxs)) if len(hxs) else (bx0 + bx1) / 2.0
        frames.append(rgba)
        stats.append({
            "f": f + 1, "by0": by0, "by1": by1, "bx0": bx0, "bx1": bx1,
            "h": ch, "w": bx1 - bx0 + 1, "head_cx": round(head_cx, 1)
        })
    return frames, stats


def assemble(name, cycle, perspective, dir_inputs, out_dir, chroma="green", cell=256, foot_y=236, target_h=210.0, emit_sandbox=False):
    os.makedirs(out_dir, exist_ok=True)
    spec = PERSP_SPECS[perspective]
    n_frames = spec["frames"]
    layout = spec["layout"]

    canonical_codes = []
    for _, src_code, _ in spec["rows"]:
        if src_code not in canonical_codes:
            canonical_codes.append(src_code)

    raw_dirs, all_stats = {}, {}
    for code in canonical_codes:
        if code not in dir_inputs or not dir_inputs[code]:
            raise ValueError(f"Missing input image for canonical direction '{code}' (perspective={perspective})")
        raw_dirs[code], all_stats[code] = extract_slots(dir_inputs[code], layout=layout, chroma=chroma)

    placed = {}
    qc_summary = {}
    center_x = cell / 2.0

    for code in canonical_codes:
        med_h = float(np.median([s["h"] for s in all_stats[code]]))
        max_w = max(s["w"] for s in all_stats[code])
        sc = target_h / med_h
        if max_w * sc > cell - 12:
            sc = (cell - 12) / float(max_w)

        placed[code] = []
        hs_out, ws_out, head_xs_out = [], [], []
        for f in range(n_frames):
            rgba = raw_dirs[code][f]
            st = all_stats[code][f]
            my, mx = np.where(rgba[..., 3] > 16)
            cy0, cy1 = max(0, int(my.min()) - 2), min(rgba.shape[0], int(my.max()) + 3)
            cx0, cx1 = max(0, int(mx.min()) - 2), min(rgba.shape[1], int(mx.max()) + 3)
            crop = Image.fromarray(rgba[cy0:cy1, cx0:cx1], "RGBA")
            nw = max(1, int(round(crop.width * sc)))
            nh = max(1, int(round(crop.height * sc)))
            resized = crop.resize((nw, nh), Image.LANCZOS)

            head_cx_scaled = (st["head_cx"] - cx0) * sc
            foot_in_crop = (st["by1"] - cy0) * sc
            tx = int(round(center_x - head_cx_scaled))
            ty = int(round(foot_y - foot_in_crop))
            tx = max(2, min(cell - 2 - nw, tx))
            ty = max(2, min(cell - 2 - nh, ty))

            fr_canvas = Image.new("RGBA", (cell, cell), (0, 0, 0, 0))
            fr_canvas.alpha_composite(resized, (tx, ty))
            placed[code].append(fr_canvas)
            hs_out.append(int(round(st["h"] * sc)))
            ws_out.append(int(round(st["w"] * sc)))
            head_xs_out.append(round(tx + head_cx_scaled, 1))

        qc_summary[code] = {
            "scale": round(sc, 4),
            "heightRangePx": [min(hs_out), max(hs_out)],
            "widthRangePx": [min(ws_out), max(ws_out)],
            "headCenterXRange": [min(head_xs_out), max(head_xs_out)],
        }

    # Build mirrored rows & assemble final spritesheet
    row_order = [r[0] for r in spec["rows"]]
    for out_code, src_code, flip_h in spec["rows"]:
        if flip_h:
            placed[out_code] = [fr.transpose(Image.FLIP_LEFT_RIGHT) for fr in placed[src_code]]
            qc_summary[out_code] = {"mirroredFrom": src_code}

    sheet = Image.new("RGBA", (cell * n_frames, cell * len(row_order)), (0, 0, 0, 0))
    for r_idx, code in enumerate(row_order):
        for f in range(n_frames):
            sheet.paste(placed[code][f], (f * cell, r_idx * cell))

    tag = f"{name}_{cycle}_{len(row_order)}dir_{cell}"
    sheet_fname = f"{tag}.png"
    sheet_path = os.path.join(out_dir, sheet_fname)
    sheet.save(sheet_path)

    fps_map = {"walk": 9, "run": 12, "idle": 6}
    rec_fps = fps_map.get(cycle, 6 if n_frames == 4 else 9)

    meta = {
        "character": name,
        "cycle": cycle,
        "style": "2026_modern_guofeng_2d",
        "perspective": perspective,
        "chromaUsed": chroma,
        "cellSize": cell,
        "columns": n_frames,
        "rows": len(row_order),
        "sheetSize": [cell * n_frames, cell * len(row_order)],
        "rowOrder": row_order,
        "pivot": {
            "x": cell // 2,
            "y": foot_y,
            "normalizedX": 0.5,
            "normalizedYFromTop": round(foot_y / float(cell), 5),
            "normalizedYFromBottom": round((cell - foot_y) / float(cell), 5),
            "centeredOffsetY": -(foot_y - cell // 2),
        },
        "renderHints": {
            "textureFilter": "Linear",
            "mipmaps": True,
            "recommendedFps": rec_fps,
            "ySortByFootPivot": True,
        },
        "qc": qc_summary,
    }
    meta_path = os.path.join(out_dir, f"{tag}.meta.json")
    with open(meta_path, "w", encoding="utf-8") as fp:
        json.dump(meta, fp, indent=2, ensure_ascii=False)

    # Overview key-frame sheet
    key_fs = [0, 2, 4, 6] if n_frames == 8 else [0, 1, 2, 3]
    pad, thumb = 14, 192
    ov_w = 110 + pad + len(key_fs) * (thumb + pad)
    ov_h = 30 + pad + len(row_order) * (thumb + pad)
    ov = Image.new("RGBA", (ov_w, ov_h), (236, 229, 216, 255))
    draw = ImageDraw.Draw(ov)
    for c_i, kf in enumerate(key_fs):
        draw.text((110 + pad + c_i * (thumb + pad) + 64, 8), f"Frame {kf + 1}", fill=(50, 44, 38, 255))
    for r_i, code in enumerate(row_order):
        y0 = 28 + pad + r_i * (thumb + pad)
        draw.text((12, y0 + thumb // 2 - 8), f"Row {r_i}: {code}", fill=(40, 35, 30, 255))
        for c_i, kf in enumerate(key_fs):
            x0 = 110 + pad + c_i * (thumb + pad)
            draw.rectangle([x0, y0, x0 + thumb - 1, y0 + thumb - 1], fill=(244, 238, 226, 255), outline=(195, 185, 168, 255))
            fy_t = int(round(foot_y * thumb / cell))
            draw.line([x0, y0 + fy_t, x0 + thumb - 1, y0 + fy_t], fill=(210, 110, 110, 140), width=1)
            draw.ellipse([x0 + 62, y0 + fy_t - 8, x0 + 130, y0 + fy_t + 8], fill=(178, 166, 148, 95))
            ov.alpha_composite(placed[code][kf].resize((thumb, thumb), Image.LANCZOS), (x0, y0))
    ov_path = os.path.join(out_dir, f"{name}_{cycle}_overview.png")
    ov.convert("RGB").save(ov_path)

    # Multi-direction simultaneous GIF (up to 4 columns per row)
    g_cols = min(4, len(row_order))
    g_rows = (len(row_order) + g_cols - 1) // g_cols
    panel_w, panel_h = 232, 272
    gif_frames = []
    for f in range(n_frames):
        bg = Image.new("RGBA", (panel_w * g_cols, panel_h * g_rows), (244, 238, 226, 255))
        d = ImageDraw.Draw(bg)
        for idx, code in enumerate(row_order):
            gr, gc = idx // g_cols, idx % g_cols
            px0, py0 = gc * panel_w, gr * panel_h
            d.rectangle([px0, py0 + 224, px0 + panel_w, py0 + panel_h], fill=(232, 224, 208, 255))
            d.line([px0, py0 + 224, px0 + panel_w, py0 + 224], fill=(205, 195, 178, 255), width=2)
            if gc > 0:
                d.line([px0, py0, px0, py0 + panel_h], fill=(212, 202, 186, 255), width=1)
            d.text((px0 + 88, py0 + 10), f"Dir: {code}", fill=(50, 44, 38, 255))
            d.ellipse([px0 + 78, py0 + 224, px0 + 154, py0 + 242], fill=(175, 162, 144, 105))
            bg.alpha_composite(placed[code][f].resize((216, 216), Image.LANCZOS), (px0 + 8, py0 + 24))
        gif_frames.append(bg.convert("P", palette=Image.ADAPTIVE, colors=256))
    gif_path = os.path.join(out_dir, f"{name}_{cycle}_{rec_fps}fps.gif")
    gif_frames[0].save(gif_path, save_all=True, append_images=gif_frames[1:], duration=int(round(1000 / rec_fps)), loop=0)

    sandbox_path = None
    if emit_sandbox and perspective == "topdown4":
        tpl_path = os.path.join(SKILL_ROOT, "scripts", "sandbox_template.html")
        if os.path.exists(tpl_path):
            with open(tpl_path, "r", encoding="utf-8") as fp:
                html = fp.read()
            html = (
                html.replace("__CHAR_NAME__", name)
                .replace("__SPRITE_FILE__", sheet_fname)
                .replace("__CELL__", str(cell))
                .replace("__FOOT_Y__", str(foot_y))
                .replace("__DEFAULT_FPS__", str(rec_fps))
            )
            sandbox_path = os.path.join(out_dir, f"sandbox_{name}.html")
            with open(sandbox_path, "w", encoding="utf-8") as fp:
                fp.write(html)

    res = {"sheet": sheet_path, "meta": meta_path, "overview": ov_path, "gif": gif_path, "sandbox": sandbox_path, "qc": qc_summary}
    print(json.dumps(res, indent=2, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="Character ID (e.g. nezha, xiaolongnv)")
    ap.add_argument("--cycle", default="walk", help="Cycle or action name (walk/run/idle/uni_chat)")
    ap.add_argument("--perspective", default="topdown4", choices=list(PERSP_SPECS.keys()))
    ap.add_argument("--s", default=None, help="Raw South (S) sheet path")
    ap.add_argument("--se", default=None, help="Raw Southeast (SE) sheet path")
    ap.add_argument("--e", default=None, help="Raw East (E) sheet path")
    ap.add_argument("--ne", default=None, help="Raw Northeast (NE) sheet path")
    ap.add_argument("--n", default=None, help="Raw North (N) sheet path")
    ap.add_argument("--out-dir", required=True, help="Output directory inside user workspace")
    ap.add_argument("--chroma", default="green", choices=["green", "magenta"])
    ap.add_argument("--cell", type=int, default=256)
    ap.add_argument("--foot-y", type=int, default=236)
    ap.add_argument("--target-h", type=float, default=210.0)
    ap.add_argument("--emit-sandbox", action="store_true", help="Emit playable HTML5 WASD sandbox (topdown4)")
    args = ap.parse_args()

    dir_inputs = {"S": args.s, "SE": args.se, "E": args.e, "NE": args.ne, "N": args.n}
    assemble(
        name=args.name, cycle=args.cycle, perspective=args.perspective,
        dir_inputs=dir_inputs, out_dir=args.out_dir, chroma=args.chroma,
        cell=args.cell, foot_y=args.foot_y, target_h=args.target_h,
        emit_sandbox=args.emit_sandbox,
    )


if __name__ == "__main__":
    main()
