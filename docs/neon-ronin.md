# NeonRonin

A Katana Zero–style one-hit samurai action prototype, built with Python + pygame.
You die in one hit, enemies die in one hit, time bends to your will.

## Run

```bash
cd ~/Desktop/NeonRonin
python3 run.py
```

Or double-click **NeonRonin.command** (in this folder) / **NeonRonin.app** (on the Desktop).

If pygame isn't installed:

```bash
python3 -m pip install -r requirements.txt
```

## Controls

| Action    | Keys                |
|-----------|---------------------|
| Move      | A / D  or  ← / →    |
| Jump      | Space  or  K        |
| Slash     | J  or  X            |
| Dash/roll | Shift  or  L        |
| Slow-mo   | Ctrl  or  U (hold)  |
| Restart   | R                   |
| Back/Quit | Esc                 |

## Mechanics

- **Katana combat** — slash kills enemies in one hit; you also die in one hit.
- **Slow-mo** — hold to slow time; drains a meter that recharges over time.
- **Dash/roll** — quick burst with brief invulnerability (dash through bullets!).
- **Wall slide + wall jump** — hold toward a wall to slide, jump to kick off.
- **Bullet deflect** — slash an incoming bullet to send it back; deflected
  bullets kill enemies.
- **Instant restart** — one life; death reloads the stage immediately.

## Project layout

```
NeonRonin/
  run.py                 # launcher
  requirements.txt
  assets/
    sprites/             # drop Pixel Lab PNGs here (see ASSETS.md)
    audio/
  src/
    config.py            # ALL tuning: physics, combat, controls, colors
    main.py              # window + main loop + state stack
    inputs.py            # action-based input
    assets.py            # asset loader w/ placeholders
    camera.py            # follow camera + screen shake
    entities/            # entity, player, enemy, projectile, slash
    world/               # tilemap, level data
    states/              # menu, play, clear
    ui/                  # hud
```

## Adding art

The game runs on colored placeholders until you add real sprites. Drop a PNG
named `<key>.png` into `assets/sprites/` and it replaces the placeholder
automatically — no code changes. Keys and target sizes are in
[ASSETS.md](ASSETS.md) and `src/assets.py` (`PLACEHOLDERS`).

## Tuning

Everything that affects feel — jump height, dash distance, slow-mo strength,
slash reach — lives in `src/config.py`. Tweak numbers, re-run, iterate.
