# NeonRonin — Asset Guide & Detailed Prompts (Gemini / general image models)

Drop finished PNGs into `assets/sprites/` named exactly `<key>.png`. The game
swaps them in automatically (see `src/assets.py` → `PLACEHOLDERS`).

> **Neden bu kadar uzun?** Pixel Lab gibi özel pixel-art modelleri kısa
> etiketlerle çalışır. Gemini / Imagen / Nano-Banana gibi **genel** görsel
> modeller ise tam cümleli, açık tarif ister: ne çizeceğini VE ne
> çizmeyeceğini (negatifler), arka planı, çerçevelemeyi ve stili tek tek
> söylemen gerekir. Aşağıdaki prompt'lar buna göre yazıldı — olduğu gibi
> kopyala-yapıştır.

## Sprite keys & target sizes

| key (filename)     | hedef boyut            | hitbox | açıklama |
|--------------------|------------------------|--------|----------|
| `player.png`       | 16×24 (32×40'a kadar)  | 12×22  | ronin |
| `enemy_melee.png`  | 16×22                  | 13×21  | bıçaklı düşman |
| `enemy_gunner.png` | 16×22                  | 13×21  | tabancalı düşman |
| `projectile.png`   | 6×6                    | 6×6    | mermi |
| `tile.png`         | 16×16                  | 16×16  | platform bloğu (seamless) |

Sprite hitbox'tan büyük olabilir — renderer alt-orta hizalar, collision dar kalır.

> **Gemini çıktısını kullanma adımları:** (1) Görseli üret. (2) Arka plan
> şeffaf değilse pembe (#FF00FF) zemini bir araçla sil (remove.bg, Photopea,
> veya Gemini'ye "remove background, transparent PNG" de). (3) Hedef boyuta
> küçült — **nearest-neighbor** ile (bulanıklaşmasın). (4) `assets/sprites/`
> içine doğru isimle at.

---

## 1) Player — `player.png`

```
Create a single 2D video-game character sprite in clean retro pixel-art style,
designed for a side-scrolling action platformer inspired by the game Katana Zero.

SUBJECT: a lone samurai assassin (a "ronin"). He wears a long, worn, open
trench-coat in deep charcoal-blue over a black martial-arts gi, with a single
red scarf around his neck that hangs to one side. Short, messy black hair. A
katana in a black sheath rests at his left hip. Lean, athletic, agile build.

POSE: a calm idle standing pose, shown from a SIDE VIEW (profile), the whole
body clearly facing to the RIGHT. Weight slightly lowered, knees soft, arms
relaxed — a quiet "ready for action" stance.

ART STYLE: crisp pixel art with hard pixel edges, NO anti-aliasing, NO blur,
NO gradients. Limited palette of about 12–16 colors. Neon-noir night mood: dark
base tones, a bright CYAN rim light along his left/front edge and a subtle
MAGENTA-pink bounce light on the back edge, as if standing in a rainy neon city.

FRAMING: the FULL body must fit inside the image with a few pixels of empty
padding on every side. Exactly ONE character, centered. Tall, slim proportion
(roughly 3 wide to 4 tall).

BACKGROUND: fully transparent. If transparency is impossible, use a single flat
solid magenta (#FF00FF) background with no texture, so it can be removed later.

DO NOT INCLUDE: any text, letters, numbers, watermark, logo, signature, UI,
health bars, ground, floor, cast shadow, motion lines, multiple poses, multiple
frames, or a sprite-sheet grid. Just one clean isolated sprite.
```

## 2) Melee enemy — `enemy_melee.png`

```
Create a single 2D video-game enemy sprite in clean retro pixel-art style for a
side-scrolling action platformer inspired by Katana Zero.

SUBJECT: a street-thug enemy. Bulky, heavier silhouette than a slim hero. He
wears a dark tactical jacket and combat trousers, with a faceless black
balaclava / visor that has a single glowing RED horizontal eye-slit. He holds a
short combat knife in one hand, point forward, in a menacing forward lean.

POSE: idle combat-ready stance, SIDE VIEW (profile), body facing to the RIGHT,
shoulders hunched aggressively forward.

ART STYLE: crisp pixel art, hard edges, NO anti-aliasing, NO blur. Limited
palette of about 12 colors. Dark base tones with a RED rim light along his edges
(threatening), small magenta neon reflections.

FRAMING: full body inside the frame with a few pixels of padding, ONE enemy,
centered. Slightly stocky proportion.

BACKGROUND: fully transparent, or a flat solid magenta (#FF00FF) fill if not.

DO NOT INCLUDE: text, numbers, watermark, logo, UI, health bar, ground, floor,
shadow, multiple poses, frames, or a sprite-sheet grid. One clean isolated sprite.
```

## 3) Gunner enemy — `enemy_gunner.png`

```
Create a single 2D video-game enemy sprite in clean retro pixel-art style for a
side-scrolling action platformer inspired by Katana Zero.

SUBJECT: a pistol-wielding enemy. Lean, alert build. He wears a dark coat over
light tactical armor and a faceless visor helmet with a glowing ORANGE/amber
eye-slit. He holds a handgun in one hand, arm extended forward and level, aiming
straight ahead.

POSE: alert shooting-ready stance, SIDE VIEW (profile), body facing to the
RIGHT, gun arm extended forward.

ART STYLE: crisp pixel art, hard edges, NO anti-aliasing, NO blur. Limited
palette of about 12 colors. Dark base tones lit by an ORANGE/amber rim light,
with faint cyan neon reflections.

FRAMING: full body inside the frame with padding, ONE enemy, centered. Lean,
upright proportion.

BACKGROUND: fully transparent, or a flat solid magenta (#FF00FF) fill if not.

DO NOT INCLUDE: text, numbers, watermark, logo, UI, health bar, ground, floor,
shadow, muzzle flash, bullets, multiple poses, frames, or a sprite-sheet grid.
One clean isolated sprite.
```

## 4) Bullet — `projectile.png`

```
Create a single tiny 2D video-game projectile sprite in clean retro pixel-art
style. It is a small glowing energy bullet: a hot yellow-white core surrounded
by a thin warm glow, with a very short horizontal motion streak trailing behind
it to the left. Crisp pixels, NO anti-aliasing, NO blur. The bullet is tiny and
centered in the frame, roughly round, only a few pixels across.

BACKGROUND: fully transparent, or a flat solid magenta (#FF00FF) fill if not.

DO NOT INCLUDE: text, watermark, characters, ground, UI, or any extra objects.
Just the single small glowing bullet, isolated.
```

## 5) Platform tile — `tile.png`

```
Create a single seamless, tileable 2D video-game terrain tile in clean retro
pixel-art style, a perfect square. It is an industrial neon-noir platform block:
a dark metal panel surface with subtle rivets and panel lines, and a thin glowing
CYAN neon trim running along the TOP edge only. The texture must TILE SEAMLESSLY
when repeated horizontally and vertically — the left edge matches the right edge,
the top matches the bottom (except the bright neon trim which sits on top).

ART STYLE: crisp pixel art, hard edges, NO anti-aliasing, NO blur, limited dark
palette with one cyan accent. Fill the whole square edge-to-edge (this is a solid
block, no transparency inside).

DO NOT INCLUDE: text, watermark, characters, props, lighting glow that bleeds
past the tile edges, or anything that breaks seamless tiling.
```

## 6) Background skyline (optional, not wired yet) — `bg_skyline.png`

```
Create a wide 2D video-game parallax background layer in clean retro pixel-art
style for a neon-noir samurai action game. It shows a distant rain-soaked
cyberpunk city skyline as a mostly dark SILHOUETTE: rows of tall buildings with
scattered tiny magenta and cyan neon window/sign glows, a faint hazy night sky
behind. Low contrast, atmospheric, meant to sit far in the background.

It must TILE SEAMLESSLY left-to-right (the left edge matches the right edge).
Crisp pixels, NO anti-aliasing, NO blur. Wide horizontal aspect ratio.

DO NOT INCLUDE: text, watermark, characters, foreground objects, ground, or UI.
```

---

## Animasyon istersen (sprite sheet)

Gemini'ye tek tek frame de yaptırabilirsin. Aynı karakteri sabit tutmak için her
prompt'a şunu ekle: *"the EXACT same character as before, same colors, same
proportions, same style, only the pose changes"*. Önerilen setler:

- **idle**: 4 frame, hafif nefes alma
- **run**: 6 frame, koşu döngüsü
- **jump / fall**: 2 frame
- **attack**: 4 frame, katana öne savruluyor
- **dash**: 2 frame, öne eğik hız pozu

(Animasyon sistemi henüz kodda yok — istersen bir sonraki adımda frame-based
animation loader ekleriz; şimdilik tek `player.png` yeter.)
