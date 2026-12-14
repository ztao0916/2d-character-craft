---
name: 2d-character-craft
description: >-
  Use this skill whenever the user wants to create, restyle, animate, or assemble
  2026 modern high-resolution 2D hand-painted Guofeng (新中式国风 / 封神 / 仙侠 / 武侠)
  game character sprite sheets (NON-PIXEL ART — smooth ink-brush cel-shaded 256x256
  RGBA sprites, engine-agnostic for any 2D game engine or mini-game runtime) with
  4-direction Top-Down (topdown4) or 8-direction Isometric (iso8) idle/walk/run cycles,
  turn-based battle portraits, or everyday NPC actions. Combines 4 unified Guofeng
  body-archetype Style Starters with smoothed CC0 2-Bone IK gait skeletons, automatic
  green/magenta chroma-key selection, anti-neck-twist side-profile rules, smooth
  anti-aliased alpha matting + despill, auto-mirroring sprite assembly, and an
  interactive HTML5 WASD preview sandbox.
---

# Modern 2D Character Craft (`2d-character-craft`)

**Pick a 2026 Modern Guofeng 2D Starter → Restyle into Your Character → Stamp onto Smoothed CC0 2-Bone IK Pose Cards (ZERO Pixelation!) → Anti-Aliased Alpha Matte & Auto-Assemble an Engine-Agnostic `256×256` RGBA Sprite Sheet.**

- **What makes this different from pixel-art pipelines?** It reuses the exact analytic **CC0 2-Bone IK gait skeletons** (Richard Williams Contact/Down/Passing/Up curves, Bright Silver = Right limb / Deep Slate = Left limb) smoothed into non-pixelated `1600×1200` `2×4` pose guides — keeping **100% smooth 2026 modern hand-painted Guofeng ink-brush & cel-shaded illustration craft** (`256×256` RGBA per cell, `Linear` texture filter) with **ZERO pixelation**!
- **Generation Budget**: Only **1 image call per canonical direction** (`4:3` `2×4` = all 8 frames in one shot):
  - Full `topdown4` (`S, E, N` + auto-mirrored `W ← E`): **3 calls** (+ 1 call for `ref1` = **4 calls total per character**)
  - Full `iso8` (`S, SE, E, NE, N` + 3 mirrored dirs): **5 calls** (+ 1 call for `ref1` = **6 calls total**)
- **4 Bundled 2026 Modern Guofeng Starters** (`starters/STARTER_CATALOG.json`):
  - `youth_warrior_nezha` (~3.5 heads, agile young fighter)
  - `maiden_immortal_longnv` (~3.5 heads, graceful maiden/healer)
  - `tall_general_yangjian` (~3.7 heads, tall armored general/hero)
  - `elder_daoist_taigong` (~3.5 heads, Daoist sage/elder NPC)

---

## 0. Mandatory Agent Protocol

1. **Confirm 4 Inputs Before Generating** (skip already-specified ones):
   - **Character Design & Closest Starter** (`youth_warrior_nezha` / `maiden_immortal_longnv` / `tall_general_yangjian` / `elder_daoist_taigong`, or user's own `ref1`).
   - **Perspective & Cycle**: `topdown4` (default for classic JRPG like *Fengshen Yanyi*) or `iso8`; `walk` (default), `run`, `idle`, or `action2`/`action4`.
   - **Chroma-Key Color** (auto-selected by palette — see Law 1 below!).
   - **Output Folder Inside User Workspace**: e.g. `./art_chars/<char_id>/{raw,out}`. **NEVER write user character files into `<SKILL_DIR>`!**
2. **Mandatory Pilot Gate (Anti-Waste Brake)**:
   - First generate & visually inspect (`read_file`) **`ref1` standing design** and confirm with the user.
   - Next generate & visually inspect **`E` (East side-profile walk) FIRST** before batching `S` and `N` — `E` is the direction most sensitive to head-turn ("neck twist"), so validating `E` first guarantees clean side profile and prevents wasted calls!
3. **Dual-Channel Execution**:
   - **Mode A (Agent has image generation tool / subagent)**: Call Nano Banana / image-generator directly (`1:1` for `ref1`; `4:3` for `2×4` locomotion sheets; `16:9` for `1×4` NPC actions), inspect every generated sheet visually via `read_file`, then run `scripts/assemble_modern2d_sheet.py`.
   - **Mode B (No image tool — Web Relay)**: Give the user exact paths for Image 1 (`starters/...` or `ref1`) and Image 2 (`pose_cards/...`), copy-ready prompt from `references/prompt-templates.md`, and run `scripts/assemble_modern2d_sheet.py` once saved in `raw/`.

---

## 1. The 4 Iron Laws of 2026 Modern 2D Sprites

1. **Opposite Chroma-Key Selection (Zero Color Spill)**:
   - Character wears **red, gold, orange, purple, pink, navy, white, or dark armor** (e.g. Nezha, Yang Jian) → use **Green Screen (`chroma = green`, `#00FF00`)** pose cards (`pose_cards/topdown4/green/...`).
   - Character wears **green, aqua, teal, jade, turquoise, or olive robes** (e.g. Xiao Longnü, Jiang Taigong) → use **Magenta Screen (`chroma = magenta`, `#FF00FF`)** pose cards (`pose_cards/topdown4/magenta/...`).
2. **Zero Pixelation Lock**:
   - Always use our **smoothed** pose cards in `pose_cards/` (never raw blocky pixel cards) and explicitly state in every prompt: `STRICTLY ZERO PIXEL ART, ZERO PIXELATION, ZERO MOSAIC BLOCKS — render in Image 1's smooth 2026 modern guofeng ink-brush cel-shaded 2D style.`
3. **Strict Directional Head Locks (Prevents Twisted Necks & Back-View Eyes)**:
   - **`E` (East side walk)**: Enforce **Template B-E** — strict side profile looking straight RIGHT along the walking direction, ONLY ONE EYE visible, nose tip & chin pointing right, NEVER turn head toward the camera!
   - **`S` (South front walk)**: Enforce **Template B-S** — symmetrical straight-forward front view (both shoulders and face facing straight toward viewer, not lingering in `ref1`'s 3/4 turn).
   - **`N` (North back walk)**: Enforce **Template B-N** — pure back view only (back of hair/buns/armor/ribbons, ZERO eyes, ZERO face, NEVER look over shoulder).
4. **Unified Height, Exact Center X (`128`), and Grounded Foot Baseline (`foot_y = 236`)**:
   - Always assemble through `scripts/assemble_modern2d_sheet.py`, which performs smooth anti-aliased alpha matting + edge despill, normalizes character height across all directions (`target_h = 210px`), locks head center strictly to `x = 128` (eliminating horizontal jumping on `E ↔ W` flip or `S/E/N/W` turns), and pins planted feet to `foot_y = 236`.

---

## 2. End-to-End 4-Step Workflow

### Step 1 — Restyle Starter into Character `ref1`
- Inspect [STARTER_CATALOG.json](./starters/STARTER_CATALOG.json) and choose the closest body archetype.
- Pass `Image 1 = <SKILL_DIR>/starters/<starter>.jpg` with **Template A** from [prompt-templates.md](./references/prompt-templates.md) (`1:1`, warm parchment `#F4EEE2` studio background).
- Save to `./art_chars/<char>/raw/<char>_ref1.jpg`, inspect with `read_file`, and confirm character design + chroma color (`green` or `magenta`).

### Step 2 — Pilot Gate: Generate East (`E`) Side-Profile Walk First
- Pick `Image 1 = <char>_ref1.jpg` and `Image 2 = <SKILL_DIR>/pose_cards/topdown4/<chroma>/pose_<cycle>_E_2x4.png` (`4:3`).
- Use **Template B-E** (Strict Side-Profile Anti-Neck-Twist Rule), save to `./art_chars/<char>/raw/<char>_E_2x4.jpg`, and **visually inspect via `read_file`** to confirm:
  - Head faces straight RIGHT (no staring at camera);
  - All 8 frames show alternating opposite-limb swing with clean margins (no ribbons touching neighboring frames);
  - Zero pixelation and zero chroma-color contamination on clothes.

### Step 3 — Generate Remaining Canonical Directions (`S` & `N` for `topdown4`)
- Generate `S` (`pose_<cycle>_S_2x4.png` + **Template B-S**) and `N` (`pose_<cycle>_N_2x4.png` + **Template B-N**) in parallel (`4:3`), save to `./art_chars/<char>/raw/`, and inspect both with `read_file`.
- For `iso8`, generate `pose_cards/iso8/` first using `scripts/build_smooth_pose_cards.py --perspectives iso8`, then generate `S, SE, E, NE, N`.

### Step 4 — Extract, Auto-Mirror, Assemble & Verify
```bash
python <SKILL_DIR>/scripts/assemble_modern2d_sheet.py \
  --name <char> \
  --cycle walk \
  --perspective topdown4 \
  --s ./art_chars/<char>/raw/<char>_S_2x4.jpg \
  --e ./art_chars/<char>/raw/<char>_E_2x4.jpg \
  --n ./art_chars/<char>/raw/<char>_N_2x4.jpg \
  --chroma <green|magenta> \
  --out-dir ./art_chars/<char>/out \
  --emit-sandbox
```
- Inspect the generated `<char>_walk_overview.png` (`read_file`) to confirm zero green/magenta halo, consistent height across rows, and grounded feet on the red `foot_y=236` line.
- Hand the user `<char>_walk_4dir_256.png`, `<char>_walk_4dir_256.meta.json`, `<char>_walk_9fps.gif`, `sandbox_<char>.html`, and generic slicing/pivot parameters from [engine-import-guide.md](./references/engine-import-guide.md).

---

## 3. Optional Extensions
- **Generate `iso8` or 14 Everyday NPC Action Pose Cards**:
  ```bash
  python <SKILL_DIR>/scripts/build_smooth_pose_cards.py --perspectives topdown4 iso8 --with-actions
  ```
- **Turn-Based Battle Enemies / Boss Portraits**: Use **Template D** in [prompt-templates.md](./references/prompt-templates.md) to keep battle enemies in the exact same 2026 modern Guofeng 2D style as your map characters.
