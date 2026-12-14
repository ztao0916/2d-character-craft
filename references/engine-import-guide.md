# Engine-Agnostic Sprite Sheet Import Parameters

All sprite sheets exported by `scripts/assemble_modern2d_sheet.py` are **100% engine-neutral standard RGBA PNGs** paired with a JSON `.meta.json` descriptor. They work identically across **Godot, Unity, Cocos Creator, Phaser, TapTap Maker, Love2D, or custom HTML5/Canvas runtimes** with zero platform lock-in.

---

## 1. Standard Grid & Pivot Contract

| Parameter | Default Value | Notes |
|---|---|---|
| **Cell Size** | `256 × 256` px | Uniform square cells (configurable via `--cell`) |
| **Sheet Size (`topdown4`)** | `2048 × 1024` px | `8` columns × `4` rows |
| **Sheet Size (`iso8`)** | `2048 × 2048` px | `8` columns × `8` rows |
| **Sheet Size (`action2` / `action4`)** | `1024 × 512` / `1024 × 1024` | `4` columns × `2` or `4` rows |
| **Foot Ground Pivot (`x, y`)** | `(128, 236)` px from top-left | Centered horizontally (`x = 0.5`), `20px` bottom margin |
| **Normalized Pivot (Top-Down Y)** | `(0.5, 0.92188)` | For Canvas / Phaser / Cocos (top-origin) |
| **Normalized Pivot (Bottom-Up Y)** | `(0.5, 0.07813)` | For Unity / bottom-origin coordinates |
| **Centered Sprite Offset Y** | `-108` px | `-(foot_y - cell/2)` for center-anchored renderers |

---

## 2. Row Index Order (Matches `.meta.json`)

- **`topdown4`** (`4 rows × 8 cols`): Row `0 = S (Down)`, `1 = E (Right)`, `2 = N (Up)`, `3 = W (Left)`
- **`iso8`** (`8 rows × 8 cols`): Row `0 = S`, `1 = SE`, `2 = E`, `3 = NE`, `4 = N`, `5 = NW`, `6 = W`, `7 = SW`
- **`action2`** (`2 rows × 4 cols`): Row `0 = SE`, `1 = SW`
- **`action4`** (`4 rows × 4 cols`): Row `0 = SE`, `1 = SW`, `2 = NE`, `3 = NW`

---

## 3. Rendering & Playback Recommendations

| Cycle | Frame Count | Recommended FPS | Idle / Stop Frame |
|---|---|---|---|
| **Walk** | `8` | `8–10 FPS` (`9 FPS` sweet spot) | Frame index `2` (neutral passing pose) |
| **Run** | `8` | `11–13 FPS` (`12 FPS` sweet spot) | Frame index `2` |
| **Idle** | `8` | `5–7 FPS` (`6 FPS`) | Loop continuously |
| **Everyday Actions** | `4` | `4–6 FPS` | Loop or hold last frame |

- **Texture Filtering**: Use **`Linear` / bilinear with Mipmaps enabled** (NOT `Nearest` pixel-art filtering) so smooth ink-brush curves stay crisp without shimmering when scaled down to `0.5x–0.75x` in-game.
- **Depth Sorting (Y-Sort)**: Sort sprites and environment props by each object's **ground foot pivot `Y`** (`foot_y = 236`) and place a subtle semi-transparent oval contact shadow directly at that ground anchor.
