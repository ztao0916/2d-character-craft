# 2026 Modern Guofeng 2D Prompt Templates & Troubleshooting

Battle-tested prompt templates for `2d-character-craft` (smooth high-resolution 2026 modern Chinese mythology 2D hand-painted cel-shaded style — **STRICTLY ZERO pixelation**).

Replace `<PLACEHOLDERS>` with your character and chroma settings:
- `<CHROMA_NAME>`: `pure bright chroma green (#00FF00)` (for red/gold/purple/dark characters) OR `pure flat magenta (#FF00FF)` (for aqua/teal/jade/green characters)
- `<NO_CHROMA_TINT>`: `ZERO green tint on the character` (when green screen) OR `ZERO pink/magenta tint on the character` (when magenta screen)

---

## 1. Template A — Restyle a Bundled Starter into Your Character (`ref1`)

- **Input**: `Image 1 = <SKILL_DIR>/starters/<closest_starter>.jpg`
- **Aspect Ratio**: `1:1`

```text
Create a brand-new companion RPG game character sprite matching Image 1's EXACT 2026 modern guofeng (新中式国风) 2D art style, EXACT warm-ink brush lineart weight, EXACT luminous cel-shading + subtle painterly silk & metal rendering, EXACT ~3.5-head stylized RPG game proportions, EXACT camera angle (3/4 front-right standing RPG stance), and EXACT warm-parchment flat background (#F4EEE2) with subtle soft oval ground contact shadow. STRICTLY NOT pixel art — ultra-smooth high-resolution 2D game art.

NEW CHARACTER DESIGN — <CHARACTER NAME & ROLE>:
- Hair & Face: <hairstyle, hairpins/crown/horns/beard, eye color, expression>.
- Outfit & Palette (3-4 signature colors): <layered Chinese mythological/wuxia attire, armor/robes, compact sash/ribbon, trousers/boots>.
- Pose & Rigging Readiness: Full-body standing 3/4 front-right stance matching Image 1's scale and foot placement, arms relaxed and cleanly separated from torso, no huge polearm/weapon sticking far out sideways so silhouette stays compact.
- Presentation: Centered full-body character with generous margin on flat solid #F4EEE2 background, tiny soft oval ground shadow beneath feet only, ZERO scenery, ZERO text, ZERO UI.
```

---

## 2. Template B-E (Pilot First!) — Strict Side-Profile East Walk / Idle / Run (`4:3 2×4`)

Always run `E` first as the Pilot Gate to verify zero head-twisting!

- **Inputs**: `Image 1 = <char>_ref1.jpg`, `Image 2 = pose_cards/topdown4/<chroma>/pose_<cycle>_E_2x4.png`
- **Aspect Ratio**: `4:3`

```text
Dress ALL 8 greyscale mannequin poses in Image 2 (2 rows x 4 columns:
Top row = Frames 1-4, Bottom row = Frames 5-8 opposite stride) as the EXACT character
from Image 1, matching every frame's exact position on the 2x4 grid, limb angles, stride width,
foot placement, and gentle vertical walk bob from Image 2.

CRITICAL STRICT SIDE-PROFILE HEAD RULE (DO NOT TURN HEAD TOWARD CAMERA!):
- Camera & Facing: STRICT TRUE SIDE PROFILE facing RIGHT (East, 90 degrees right) on ALL 8 frames — head, face, gaze, torso, hips, and feet ALL face strictly straight RIGHT in the walking direction!
- HEAD & FACE PROFILE: Pure anime-guofeng side profile looking straight ahead to the RIGHT. ONLY ONE EYE (the right eye) is visible in side profile; nose tip and chin point cleanly to the RIGHT; right ear is visible near the center-back of the head; hair ornaments/buns/horns align naturally front-to-back in side profile.
- STRICTLY FORBIDDEN: NEVER turn the head or face toward the viewer/camera, NEVER show two eyes, NEVER twist the neck! Match the single eye dot facing strictly right on Image 2's mannequin head!

STRICT 2026 MODERN 2D ART STYLE (NOT PIXEL ART!):
- Render in Image 1's EXACT high-resolution smooth 2026 modern guofeng (新中式国风) 2D hand-painted cel-shaded illustration style: crisp smooth warm-ink brush lineart, smooth curved edges, luminous silk & gold-metal shading.
- STRICTLY ZERO PIXEL ART, ZERO PIXELATION, ZERO MOSAIC BLOCKS! Ignore any rough edges on Image 2 — use Image 2 purely for pose, profile direction, and slot layout.
- Output a 4:3 image (2 rows x 4 columns = 8 full-body frames) on a 100% flat solid <CHROMA_NAME> background.
- ZERO ground shadows, ZERO floor reflections, ZERO grid lines, ZERO text or labels, <NO_CHROMA_TINT>.

STRICT IDENTITY, POSE & SLOT SEPARATION:
- Limb color guide in Image 2: Bright Silver = character's NEAR (RIGHT) arm/leg & torso; Deep Slate = character's FAR (LEFT) arm/leg; Mid Grey = side-profile head. Follow the exact opposite-limb swing across Top Row (F1-F4) and Bottom Row (F5-F8) accurately so the 8-frame cycle loops seamlessly!
- Keep all 8 frames 100% identical in character height, proportions, colors, and outfit details from Image 1.
- Keep flowing ribbons, sleeves, or capes compact enough inside each frame's slot that NO part ever touches an adjacent frame or image edge.
```

---

## 3. Template B-S — Strict Straight South Front View (`4:3 2×4`)

- **Inputs**: `Image 1 = <char>_ref1.jpg`, `Image 2 = pose_cards/topdown4/<chroma>/pose_<cycle>_S_2x4.png`
- **Aspect Ratio**: `4:3`

```text
Dress ALL 8 greyscale mannequin poses in Image 2 (2 rows x 4 columns:
Top row = Frames 1-4, Bottom row = Frames 5-8 opposite stride) as the EXACT character
from Image 1, matching every frame's exact position on the 2x4 grid, limb angles, forward-stepping foot depth,
and gentle vertical walk bob from Image 2.

CRITICAL STRICT STRAIGHT FRONT-VIEW RULE (FACING STRAIGHT SOUTH TOWARD CAMERA):
- Camera & Facing: STRICT SYMMETRICAL FRONT VIEW facing straight SOUTH (walking straight toward the camera) on ALL 8 frames — head, face, nose, both eyes, symmetric hair ornaments, shoulders, and torso ALL face straight forward toward the viewer!
- Do NOT tilt or turn the body into a 3/4 side angle — align shoulders and face straight forward matching Image 2's symmetrical front-facing mannequin!

STRICT 2026 MODERN 2D ART STYLE (NOT PIXEL ART!):
- Render in Image 1's EXACT high-resolution smooth 2026 modern guofeng (新中式国风) 2D hand-painted cel-shaded illustration style: crisp smooth warm-ink brush lineart, smooth curved edges, luminous silk & gold-metal shading.
- STRICTLY ZERO PIXEL ART, ZERO PIXELATION, ZERO MOSAIC BLOCKS! Ignore any rough edges on Image 2 — use Image 2 purely for pose, scale, and slot layout.
- Output a 4:3 image (2 rows x 4 columns = 8 full-body frames) on a 100% flat solid <CHROMA_NAME> background.
- ZERO ground shadows, ZERO floor reflections, ZERO grid lines, ZERO text or labels, <NO_CHROMA_TINT>.

STRICT IDENTITY, POSE & SLOT SEPARATION:
- Limb color guide in Image 2: Bright Silver = character's RIGHT arm/leg (viewer's left side); Deep Slate = character's LEFT arm/leg (viewer's right side); Mid Grey = front-facing head. Follow the exact alternating leg stride & opposite arm swing across Top Row (F1-F4) and Bottom Row (F5-F8) accurately!
- Keep all 8 frames 100% identical in character height, proportions, colors, and outfit details from Image 1.
- Keep flowing ribbons or sleeves draped symmetrically and compactly so NO part ever touches an adjacent frame or image edge.
```

---

## 4. Template B-N — Strict Pure Back View North (`4:3 2×4`)

- **Inputs**: `Image 1 = <char>_ref1.jpg`, `Image 2 = pose_cards/topdown4/<chroma>/pose_<cycle>_N_2x4.png`
- **Aspect Ratio**: `4:3`

```text
Dress ALL 8 greyscale mannequin poses in Image 2 (2 rows x 4 columns:
Top row = Frames 1-4, Bottom row = Frames 5-8 opposite stride) as the EXACT character
from Image 1 seen purely FROM BEHIND, matching every frame's exact position on the 2x4 grid, limb angles,
foot stride placement, and gentle vertical walk bob from Image 2.

CRITICAL STRICT BACK-VIEW ZERO-EYES RULE (WALKING AWAY FROM CAMERA):
- Camera & Facing: STRICT PURE BACK VIEW facing straight NORTH (walking directly away from the camera) on ALL 8 frames!
- Show ONLY the BACK of the character's hair, hair ornaments/ribbons, neck, back of armor/robes/collar, back of waist sash, back of flowing ribbons, back of trousers, and heels of boots.
- STRICTLY FORBIDDEN: ZERO eyes, ZERO face, ZERO nose, ZERO mouth, NEVER look back over the shoulder! Match Image 2's featureless back-of-head mannequin 100%!

STRICT 2026 MODERN 2D ART STYLE (NOT PIXEL ART!):
- Render in Image 1's EXACT high-resolution smooth 2026 modern guofeng (新中式国风) 2D hand-painted cel-shaded illustration style: crisp smooth warm-ink brush lineart, smooth curved edges, luminous silk & gold-metal shading.
- STRICTLY ZERO PIXEL ART, ZERO PIXELATION, ZERO MOSAIC BLOCKS! Ignore any rough edges on Image 2 — use Image 2 purely for pose, scale, and slot layout.
- Output a 4:3 image (2 rows x 4 columns = 8 full-body frames) on a 100% flat solid <CHROMA_NAME> background.
- ZERO ground shadows, ZERO floor reflections, ZERO grid lines, ZERO text or labels, <NO_CHROMA_TINT>.

STRICT IDENTITY, POSE & SLOT SEPARATION:
- Limb color guide in Image 2: Deep Slate = character's LEFT arm/leg (viewer's left side); Bright Silver = character's RIGHT arm/leg (viewer's right side); Mid Grey = back of head. Follow the exact alternating leg stride & opposite arm swing across Top Row (F1-F4) and Bottom Row (F5-F8) accurately!
- Keep all 8 frames 100% identical in character height, proportions, outfit colors, and clean compact ribbon draping so NO part touches an adjacent frame.
```

---

## 5. Template C — Everyday NPC Action (4-Frame `16:9 1×4` Loop)

- **Inputs**: `Image 1 = <char>_ref1.jpg`, `Image 2 = pose_cards/actions/<chroma>/pose_<action_id>[_NE]_1x4.png`
- **Aspect Ratio**: `16:9`

```text
Dress the 4-frame greyscale action mannequin strip in Image 2 as the EXACT character from Image 1 performing "<ACTION LABEL>", rendered in Image 1's smooth 2026 modern guofeng 2D hand-painted cel-shaded style (STRICTLY ZERO pixel art).

STRICT RULES:
- Match Image 2's exact posture, torso tilt, seated/standing knee bend, and hand gestures across all 4 frames on a 100% flat solid <CHROMA_NAME> background, ZERO ground shadow, ZERO grid lines, ZERO text, <NO_CHROMA_TINT>.
- PROP SCOPE RULE:
  * If propScope == "none": Draw ONLY the character. STRICTLY ZERO chairs, stools, tables, beds, cushions, or room furniture so the sprite slots cleanly behind Y-sorted scene furniture!
  * If propScope == "handheld": Draw ONLY the character plus the tiny handheld <cup/bowl/snack> in their hand; strictly ZERO chairs or tables!
- <IF _NE CARD: Back-right 3/4 view — show back of hair and shoulders, ZERO front eyes/face!>
```

---

## 6. Template D — Turn-Based Battle Monster / Boss Portrait (Bonus for Classic JRPGs)

- **Input**: `Image 1 = <SKILL_DIR>/starters/youth_warrior_nezha.jpg` (for unified lineart & shading harmony)
- **Aspect Ratio**: `1:1`

```text
Create a dramatic full-body 2026 modern guofeng (新中式国风) 2D hand-painted RPG battle enemy sprite matching Image 1's EXACT warm-ink brush lineart weight, luminous cel-shading, and color harmony (STRICTLY NOT pixel art!).

ENEMY DESIGN: <e.g., East Sea Shrimp General / Demon Ox Guard / Shang Dynasty Armored Commander / Nine-Tailed Fox Spirit>.
POSE: Dynamic front-facing 3/4 battle stance ready to face the player's party in a classic first-person turn-based RPG battle screen.
BACKGROUND: 100% flat solid <CHROMA_NAME> background, ZERO floor shadow, ZERO scenery, ZERO text or UI, crisp silhouette for clean transparent alpha extraction.
```

---

## 7. Quick Troubleshooting

| Symptom | Root Cause | Fix |
|---|---|---|
| **Side walk (`E`) head twists toward camera** | Prompt mentioned "3/4" or plural "eyes" / centered forehead mark | Use **Template B-E** verbatim: `STRICT TRUE SIDE PROFILE`, `ONLY ONE EYE visible`, `NEVER turn head toward viewer`, remove center-forehead adjectives |
| **Eyes appear on back view (`N`)** | Model copied `ref1` face | Use **Template B-N** verbatim; remove ALL facial/eye/expression adjectives from character summary |
| **Green or magenta holes inside clothes** | Character palette matched chroma key (e.g. aqua/jade character on `#00FF00`) | Switch to the opposite chroma (`magenta` for green/aqua/jade outfits; `green` for red/pink/purple outfits) |
| **Horizontal pop when flipping `E ↔ W`** | Manual horizontal offset shifted head away from `x = 128` | Always assemble with `scripts/assemble_modern2d_sheet.py` (locks `head_cx = cell / 2` across all 4 rows!) |
| **Character looks pixelated** | Used raw pixel mannequin instead of smoothed `pose_cards/` | Always pass `pose_cards/topdown4/<chroma>/pose_*.png` (smoothed 5× BICUBIC + Gaussian blur) |
