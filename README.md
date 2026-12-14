# 🎨 Modern 2D Character Craft (`2d-character-craft`)

> **2026 Modern High-Resolution Guofeng 2D Hand-Painted Game Character Pipeline (ZERO Pixelation!) — Combining 4 Unified Style Starters + Smoothed CC0 2-Bone IK Gait Skeletons + Dual Chroma-Key (Green/Magenta) Anti-Aliased Alpha Matting + Auto-Mirroring Engine-Agnostic Sprite Assembly.**  
> **告别粗糙马赛克像素！以 4 档 2026 现代国风 2D 手绘母版锁画风 → 嫁接平滑化 CC0 2-Bone IK 步态骨架（绿幕/品红幕双色防溢色）→ 抗锯齿无损抠图并自动镜像合图，3 次生图直出全引擎通用 4 向 × 8 帧高清手绘 RGBA 精灵表（`2048×1024`）+ WASD 试走预览沙盒。**

---

## ✨ Visual Showcase / 实机效果展示

### 1. 4 Unified 2026 Modern Guofeng Starters (`starters/`)
All 4 body archetypes share identical warm-ink brush lineart, ~3.5-head game-readable proportions, and luminous cel-shaded silk & metal craft:

![4 Modern Guofeng Archetype Starters](./starters/showcase_4_archetypes.png)

### 2. End-to-End 4-Direction × 8-Frame Smooth HD 2D Walk (`samples/`)
Only **3 image calls** (`S`, `E`, `N`; `W` auto-mirrored from `E`) generate a complete `2048×1024` (`256×256` per cell) engine-agnostic RGBA spritesheet with **zero pixelation**, **zero neck-twist on side walks**, **zero green fringe**, and **`±0.6px` head stability across all 4 directions**:

![Nezha 4-Direction Simultaneous 9 FPS Walk](./samples/nezha_4dir_walk_9fps.gif)

![Nezha 4-Direction Key-Frame Overview](./samples/nezha_4dir_overview.png)

---

## 📦 What's Included / 仓库包含什么

| Module | Contents | License |
|---|---|---|
| **`starters/`** | 4 unified 2026 Modern Guofeng 2D body-type starters (`youth_warrior`, `maiden_immortal`, `tall_general`, `elder_daoist`) + `STARTER_CATALOG.json` | MIT / User-editable |
| **`mannequins_src/` & `pose_cards/`** | Clean-room CC0 2-Bone IK gait skeletons (`topdown4`, `iso8`, + 14 everyday NPC actions) + **18 pre-built smoothed `1600×1200` `2×4` pose cards** in both **Green (`#00FF00`)** and **Magenta (`#FF00FF`)** | **CC0-1.0** |
| **`scripts/`** | `build_smooth_pose_cards.py` (smooth pose card builder), `assemble_modern2d_sheet.py` (anti-aliased chroma matte + despill + height normalization + `center_x=128` alignment + auto-mirror + GIF + sandbox), and `sandbox_template.html` (HTML5 WASD courtyard sandbox with Y-Sort pillars) | **MIT** |
| **`references/`** | Battle-tested `prompt-templates.md` (with **Anti-Neck-Twist `E` Side-Profile** & **Zero-Eyes `N` Back-View** rules) and engine-agnostic `engine-import-guide.md` (grid specs, pivot coordinates, FPS & linear-filter parameters for any 2D engine) | **MIT** |
| **`samples/`** | Verified Nezha `2048×1024` RGBA spritesheet, `.meta.json`, overview PNG, and 9 FPS animated GIF | Reference sample |

---

## 🚀 Install as an Agent Skill / 安装为 Agent Skill

Works with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, or standalone Python CLI (`pillow` + `numpy`).

```bash
# Antigravity (global)
git clone https://github.com/ztao0916/2d-character-craft.git ~/.gemini/config/skills/2d-character-craft

# Or project-local inside your game repo (shared with team via Git)
git clone https://github.com/ztao0916/2d-character-craft.git ./.agents/skills/2d-character-craft
```

### 💬 Example Prompts After Installing
- *"用 `2d-character-craft` 给小龙女生成一套 2026 现代国风 4 向走路精灵表（自动切品红幕避开青绿色服饰），先跑朝右 `E` 侧走给我验收再补齐 `S/N`。"*
- *"Use `2d-character-craft` to restyle the `tall_general_yangjian` starter into a white-robed thunder swordsman and assemble a `2048×1024` `topdown4` walk spritesheet + WASD preview sandbox."*

---

## 🛠️ CLI Quickstart

Requires Python 3.9+ with `pillow` and `numpy` (or zero-setup via `uv run --with pillow --with numpy`):

```bash
# 1. Assemble 4-dir (S, E, N -> auto-mirror W) 256x256 smooth RGBA sheet + GIF + WASD sandbox
python scripts/assemble_modern2d_sheet.py \
  --name nezha \
  --cycle walk \
  --perspective topdown4 \
  --s ./art_chars/nezha/raw/nezha_S_2x4.jpg \
  --e ./art_chars/nezha/raw/nezha_E_2x4.jpg \
  --n ./art_chars/nezha/raw/nezha_N_2x4.jpg \
  --chroma green \
  --out-dir ./art_chars/nezha/out \
  --emit-sandbox

# 2. (Optional) Also build smoothed iso8 and 14 everyday NPC action pose cards
python scripts/build_smooth_pose_cards.py --perspectives topdown4 iso8 --with-actions
```

---

## 🙏 Credits & License

- **2-Bone IK Mannequin Skeletons (`mannequins_src/`, `pose_cards/`)**: Derived from the 100% clean-room **CC0-1.0** procedural 2-Bone IK mannequins in [`cayden970207/nb3-pixel-character-craft`](https://github.com/cayden970207/nb3-pixel-character-craft) (dedicated to Public Domain under CC0 1.0 Universal).
- **Scripts, Skill Runbook, Prompt Templates, Engine Spec & Sandbox (`scripts/`, `references/`, `SKILL.md`, `README.md`)**: **MIT License** (see [LICENSE](./LICENSE)).
