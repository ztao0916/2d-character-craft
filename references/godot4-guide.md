# Godot 4 Import & Party-Follower Guide (2026 Modern 2D)

All spritesheets built by `scripts/assemble_modern2d_sheet.py` output **smooth anti-aliased RGBA PNGs** (`256×256` per cell by default, `2048×1024` for `topdown4`), with every direction centered at `x = 128` and every planted foot locked to `foot_y = 236`.

---

## 1. Godot 4 Import Settings (10 Seconds)

1. **Project Settings → Rendering → Textures → Default Texture Filter**: **`Linear`** *(unlike retro pixel art, smooth modern 2D hand-painted sprites MUST use `Linear` or `Linear Mipmap` for crisp curves at any scale!)*.
2. **Import Dock (select `<char>_walk_4dir_256.png`)**:
   - `Mipmaps → Generate`: **`ON`** *(prevents lineart shimmering when scaling down to `0.5x–0.7x` on a 1080p RPG map!)*
   - `Compress → Mode`: `Lossless` (or `VRAM Uncompressed` for ultra-clean ink lines).
3. **Sprite2D Setup (under `CharacterBody2D`)**:
   - `Texture`: `<char>_walk_4dir_256.png`
   - `Animation → Hframes`: **`8`** (`4` for `action2/action4`)
   - `Animation → Vframes`: **`4`** (`topdown4`) or **`8`** (`iso8`)
   - `Offset → Centered`: **`ON`**
   - `Offset → Y`: **`-108`** (`-(foot_y 236 - cell/2 128) = -108`, putting the node's `(0, 0)` directly between the character's feet!)
   - `Scale`: `Vector2(0.6, 0.6)` to `Vector2(0.75, 0.75)` (yields ~125–160px on-screen height at 1080p).
4. **Y-Sort Occlusion**:
   - Enable **`Y Sort Enabled = true`** on your World / Map parent node (containing characters, buildings, pillars, trees, and `TileMapLayer`). Because `(0, 0)` sits at `foot_y`, walking behind pillars/roofs/tables sorts automatically!

### Row Index Order (Matches `.meta.json`)
- **`topdown4`** (`4 rows × 8 cols`): Row `0 = S (Down)`, `1 = E (Right)`, `2 = N (Up)`, `3 = W (Left)`
- **`iso8`** (`8 rows × 8 cols`): Row `0 = S`, `1 = SE`, `2 = E`, `3 = NE`, `4 = N`, `5 = NW`, `6 = W`, `7 = SW`
- **Recommended FPS**: Walk = **`9 FPS`**, Run = **`12 FPS`**, Idle = **`6 FPS`**, Everyday Actions = **`5–6 FPS`**.

---

## 2. Single-Character Controller (`player_controller.gd`)

```gdscript
extends CharacterBody2D

@export var move_speed: float = 185.0
@export var walk_fps: float = 9.0
@export var sprite_scale: float = 0.65

@onready var sprite: Sprite2D = $Sprite2D

var dir_row: int = 0  # 0:S, 1:E, 2:N, 3:W
var _anim_time: float = 0.0
var is_moving: bool = false

# Shared trail history for Fengshen-style 4-hero party followers!
var trail: Array[Dictionary] = []
const MAX_TRAIL := 160

func _ready() -> void:
	sprite.hframes = 8
	sprite.vframes = 4
	sprite.centered = true
	sprite.offset = Vector2(0, -108)
	sprite.scale = Vector2(sprite_scale, sprite_scale)
	sprite.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS

func _physics_process(delta: float) -> void:
	var input_vec := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	velocity = input_vec * move_speed
	move_and_slide()

	is_moving = input_vec.length_squared() > 0.001
	if is_moving:
		if abs(input_vec.x) >= abs(input_vec.y):
			dir_row = 1 if input_vec.x > 0.0 else 3
		else:
			dir_row = 0 if input_vec.y > 0.0 else 2

		_anim_time += delta * walk_fps
		sprite.frame_coords = Vector2i(int(_anim_time) % 8, dir_row)

		# Record leader breadcrumb for followers
		if trail.is_empty() or trail[0]["pos"].distance_to(global_position) >= 3.0:
			trail.push_front({"pos": global_position, "dir": dir_row})
			if trail.size() > MAX_TRAIL:
				trail.pop_back()
	else:
		_anim_time = 0.0
		sprite.frame_coords = Vector2i(2, dir_row)
```

---

## 3. Classic JRPG 4-Hero Party Follower (`party_follower.gd`)

Attach this to Xiao Longnü, Yang Jian, and Jiang Taigong (`slot_index = 1, 2, 3`) so they trail behind Nezha smoothly just like classic *Fengshen Yanyi* RPGs:

```gdscript
extends Node2D

@export var leader: Node2D
@export var slot_index: int = 1        # 1 = 2nd hero, 2 = 3rd hero, 3 = 4th hero
@export var spacing_steps: int = 18    # Trail samples behind previous hero (~54px)
@export var walk_fps: float = 9.0
@export var sprite_scale: float = 0.65

@onready var sprite: Sprite2D = $Sprite2D

var _dir_row: int = 0
var _anim_time: float = 0.0

func _ready() -> void:
	sprite.hframes = 8
	sprite.vframes = 4
	sprite.centered = true
	sprite.offset = Vector2(0, -108)
	sprite.scale = Vector2(sprite_scale, sprite_scale)
	sprite.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS

func _physics_process(delta: float) -> void:
	if leader == null or leader.trail.is_empty():
		return
	var idx := mini(slot_index * spacing_steps, leader.trail.size() - 1)
	var sample: Dictionary = leader.trail[idx]
	var target_pos: Vector2 = sample["pos"]
	var dist := global_position.distance_to(target_pos)

	if dist > 2.0:
		global_position = global_position.lerp(target_pos, clampf(delta * 14.0, 0.0, 1.0))
		_dir_row = sample["dir"]
		_anim_time += delta * walk_fps
		sprite.frame_coords = Vector2i(int(_anim_time) % 8, _dir_row)
	else:
		_anim_time = 0.0
		sprite.frame_coords = Vector2i(2, _dir_row)
```
