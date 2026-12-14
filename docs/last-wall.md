# Last Wall

Portrait wall-defense roguelite for mobile. Monsters march down the road at your castle wall; heroes on the wall shoot on their own. Between waves you pick 1 of 3 cards, and the cards stack into a build. Ten waves per chapter, an elite on wave 5 and a boss on wave 10.

Unity 6000.4.6f1, URP, legacy Input. Everything is built in code at runtime; the scene is empty.

## How it plays

- **Battle**: heroes auto-attack the monster closest to the wall. Tap a monster to make every hero focus it. Each hero has an ultimate that charges over time; tap the portrait to cast (or leave AUTO on).
- **Cards**: one pick before wave 1 and after every wave. Common / Rare / Epic / Legendary. Two rerolls per battle. Heroes you own but did not start with show up as *Recruit* cards.
- **Wall**: if its health hits zero the battle is lost. Stars depend on wall health at the end (75% = 3, 40% = 2).
- **Home**: gold buys permanent upgrades, hero hires and hero levels. The GOAL bar always shows the next mission and its reward.
- **Chapters**: Greenfold, Mirewood, Frostgate, Ashlands, Dragon's Maw, Sunscar, Hollow Night, World's End. Each has its own monster mix and boss.
- **Endless**: unlocks after chapter 1. Waves never stop, an elite arrives every wave ending in 5 and a boss every 10th wave (bosses rotate through the chapters). Your best wave is saved.
- **Champions**: from wave 3, some monsters spawn larger with triple health and one affix: swift (yellow), armoured (blue) or regenerating (green). They pay triple gold.

## Heroes

| Hero | Attack | Ultimate |
|---|---|---|
| Ranger | fast single arrows | Arrow Storm |
| Wizard | fireballs with splash | Meteor |
| Warrior | axes that pierce and knock back | War Cry (double attack speed) |
| Cleric | holy bolts, slowly mends the wall | Sanctuary (repair + shield) |
| Rogue | rapid daggers, high crit, hunts weak targets | Fan of Knives |
| Monk | chi wave through a whole lane, slows | Stillness (freeze) |

## Monsters with a trick

Slime splits in two, Thornhopper leaps forward every few seconds, Shellback has armour, Wraith turns untargetable, Sporecap heals its neighbours, Spitter and Cyclops shoot from range, Hexskull explodes on the wall, Brute enrages at half health, Treant shields monsters near it. Bosses summon minions; the Frost Yeti halves your attack speed with a roar.

## Code map (`Assets/Scripts`)

| File | What it holds |
|---|---|
| `Data.cs` | All definitions (heroes, monsters, cards, chapters, upgrades, missions) and the save file |
| `Battle.cs` | The simulation: waves, monsters, heroes, shots, card effects, ultimates |
| `World.cs` | Ground, road, castle wall, scenery, lighting per chapter |
| `Art.cs` | Model loading and sizing, texture repair, icon rendering, clip playback |
| `Fx.cs` | Particles, rings, lightning, camera shake, synthesised sound |
| `Ui.cs` | Every screen |
| `App.cs` | Entry point and frame loop |
| `Bot.cs` | Test driver |

Balance numbers live at the top of `Data.cs`; wave size and scaling are in `Battle.StartWave` and `Battle.Spawn`.

## Build and test

Unity Hub must be open and signed in.

```bash
/Applications/Unity/Hub/Editor/6000.4.6f1/Unity.app/Contents/MacOS/Unity -batchmode -quit -projectPath . -executeMethod LastWall.EditorTools.WallSetup.BuildMac
```

The Mac test build lands at `~/Desktop/LastWall.app`. To let the bot play and save screenshots:

```bash
~/Desktop/LastWall.app/Contents/MacOS/"Last Wall" -screen-width 540 -screen-height 960 -screen-fullscreen 0 -autoplay -smart -wipe -autotime 240 -autospeed 6 -shotdir /tmp/lastwall
```

Bot flags: `-wipe` clears the save, `-gold N` grants gold, `-chapter N` unlocks and selects a chapter, `-smart` picks sensible cards instead of random ones.

## Art credits (all CC0)

- Kenney: Castle Kit, Tower Defense Kit
- Quaternius: RPG Characters, Animated Monster Pack, Cute Animated Monsters, Medieval Weapons Pack

Downloaded from opengameart.org.
