# Weapons of Saturn, forged: his words, and where it stands

- 2026-12-24 10:21: "deliver an arresting visual appearance in a doom voice but a few steps to the left of Vanilla, WoS is loud, punchy, tough. also our player avatar has quick kicks" (so the set has no kick of its own).
- 2026-12-24 10:47: "remove the word RIOT, stop putting jargon on our guns". **No words, no numbers, no maker's marks on any gun of this set.** What a flat place needs is wear, not lettering.
- 2026-12-24 11:07: "be careful on shotgun shell textures. the back of them need to be centered". Checked on the game's mesh with its baked picture: `tools/shell_backs.py`. Every round of every gun gets it before it is handed over. Centred: Riot Gun, Coach Gun, 1911, Beretta.
- 2026-12-24 11:07: "update to the skill to add on weapon ammo displays, confirm you see it". Read whole at 11:24 ("Fitting the ammo display", "So that Rip Van Tear can carry the set's guns", and the sideways, avatar and sections parts that came with them).
- The engine is not started without his say so (2026-12-24 10:08). The finished pack goes to Desktop, folder WEAPONTEST (same message).
- **2026-12-24 11:48: "i am baking a test rifle. we have to wait until test is complete. cancal alarms, commit and push to Wos online Repo". THE SET WAITS until he says the test rifle feels good. No alarm is set; his card is his.**
- 2026-12-24 11:45: "From the next gun on, make barrel, front end, stock and sight whole pieces of their own: each one closed at the joint, with nothing of the body fused to it, and the body finished behind it, so a longer or shorter one can go in its place. Keep joints the same size within a class (pistol, shotgun, rifle). Do not forge the Riot Gun, Coach Gun or 1911 again; their pieces are already apart. Do not make extra barrels or stocks yet, and do not wire sections, until the owner says the test rifle feels good." (`docs/ATTACHMENTS.md`, "Sections"; `examples/uac_sections.py`.) The MP40 is the first gun this holds for.
- **2026-12-24 14:01: "I am sorry to make you restart, please check the skill it has been finalized with modularity rules and ammo display".** The test rifle is passed (13:35, "we're good with the rifle"); the wait is over; other barrels, front ends, stocks and sights are made now.
- **2026-12-24 14:11: "did i build the first three what the fuck do you mean i said they are in opieces".** The line "their pieces are already apart" (11:45) was another lane's, pasted. Checked: it is not so. Riot Gun, Coach Gun, 1911 and Beretta share one bake each and are open at their joints. **All four are made again in sections: the shapes, sizes and surfaces he passed stay as they are; every piece closed at its joint, the body finished behind it, a bake of its own, and others to put in its place.** Order: MP40, then these four, then the rest.
- 2026-12-24 14:12: "whatever gets us the best and most badass Weapons of Saturn is what i want you to do, im paying for this". Between quick and best: best.
- **2026-12-24 14:42, new kinds of shot** (`docs/WORK_ORDER_NEW_WEAPONS.md`): 1. no beam, rail, flame or lightning of our own: the set file says it (`comes='rail'` ..., `reach=`, `glow=`, `does=[Hit('burn', 3)]`). 2. Nova Rifle: the mod's own file first; a rail only if it fires one. 3. Titan, Saturn V, the Maschine Rifle's grenade: missiles. 4. A gun that shoots a line: `muzzle` exactly in the middle of the bore's mouth, the mouth open and dark. **5. The set is not built until the skill has the section "New kinds of shot".**
  Read 14:46: **the Nova Rifle fires no rail.** Its shot is `Plasma` (a missile, speed 40, damage 8), its charged one `NovaBall` (a missile, speed 40, damage 10, blast 80 over 96, then a spray). Both are missiles.
- His card, 14:45: big pictures failed because drive C: could not be written to (Blender keeps the tiles of a big picture there). The pictures of a gun in sections are taken in one go now (`tools/sections.py`, `tile_size`).
- **2026-12-24 14:57: "lets bake at the end please". Nothing more goes to his card until every gun of the set is made: then all of them in one batch.** (The MP40 was out of the oven already.) Till then a shape is looked at in the flat view and, small and rough, on the cloud machine.
- 2026-12-24 14:55: the skill has "New kinds of shot" now. Its code has never been compiled or run: this set's one launch is its first test, so what breaks is written down.
- **2026-12-24 15:18: "set reminders to finish the set and pause before baking".** Every gun is cut; then stop, tell him, wait for his go. The reminder is set.
- 2026-12-24 15:19: "New kinds of shot" in the skill also covers how a shot flies, bolt, lever and bow, mixed shells, charge and heat, blades, thrown things and shields. Those words in the set file, none of our own; what breaks at the one launch is written down.
- 2026-12-24 15:25: "wait isn't there an ammo on gun counter", "that shoiuld be in the skill". 15:33: every gun's counter is planned with its shape, on the body, before anything is baked: `COUNTER` in its make.py; every gun has its barrel, front end and stock as pieces with others to swap in, the pistols too; `python -m forge2.lanes saturn` before he is told a gun is done.
- **15:38: "there shoulkd be six of them in total": every gun has places for all six looks (Number in the Gun, Screen, Side Counter, Light Bar, Number on a Line, Big Arc): `SIX` in its make.py, looked at with `tools/six.py`.** "and modular parts with several looks to them as well".
- **15:41: "be sure you are committing and pushing to the weapons of saturn online repo": after every finished piece, `forged/` there, as well as here. "4k and 1k textures": the set comes in both, and both go into that repo after the bake.**
- **For the one batch at the end: every piece of every gun, bodies and the long shotgun barrels at 4096, the rest at 2048 (the pistols' small ones at 1024, which is over 100 dots a cm).** The MP40's twelve loose pieces are baked and stay; its body goes again (counter, rounder top rounds). What is cut now, light copies and detail made, looked at rough: MP40, Riot Gun, Coach Gun, 1911, Beretta.
- **17:08, on the Rotary Cannon: "i like it but the handle is in fron of the sight? so when i aim down the sight im holding it strangely." A rule for every gun now: no handle, and no hand on a handle, in the line of sight or right under it.** The bar and the other top handle lean 62 degrees to the left. Saturn V: its hoop starts lower.
- 16:29: `python -m forge2.lanes saturn` before he is told a gun is done; the set goes on the app's shelf when it is baked (`gui/README.md`, "For a lane"); new kinds of shot compile now, nobody has seen one at work: what each does is written down at the launch.
- **The Rotary Cannon's barrels ride what turns**: at the wiring the kit must let a section sit `on='spin'` (it knows body, charge, mag).
- **17:14: "save all hero showpiece renders for the readme": `heroes/`, one a gun, from the bake, at full size; it goes to his Saturn repo with the rest.** At the bake every gun gets one, and one with its other parts on.
- **17:33, the Saturn V's rough picture in front of him: "GOOD GOD THAT IS AMAZING". Its look stays exactly as in that picture (`renders/2026-12-24/saturn_saturnv_rough.jpg`), the open rim of its drum too.**
- **17:33: "when it comes to baking we will stop, commit, and push. give a handoff so that baking can be done locally by an agent on my computer."** So: every gun cut, committed, pushed; then `examples/saturn/HANDOFF_BAKE.md`. Nothing is baked from the cloud.
- 19:02: a fresh README for his Saturn repo in the style of RSQ_VanillaDoomGuns, with the rough renders in the place of the final ones: `readme_pictures.py` fills `pictures/` there; after the bake, once more.
- **19:14: "Pull main and read the top of the skill again ... The avatar goes in every set. Straps, cords, hoses, tags and chains are parts of their own."** `HANGS` in each make.py says what swings and where it is tied; the avatar goes in at packing (`python -m forge2.avatar`), before the one launch.
- Joints: `tools/joints.py`. What every gun in sections shares: `tools/sections.py`. The first of this set: `mp40/make.py`.

What the set shares, so that it is one set: round holes with fire or red shells behind them, black skin beaten back to bare steel, one iron repair a gun. What differs: each gun has its own black (crinkle paint, browned iron, ...), its own wood.

## Rip Van Tear (RSQ Companion) carries this set too: his page and checker, 2026-12-24 10:51
The short way, because Forge2 builds it: the finished pack, avatar inside, goes to the Companion lane (`python -m forge2.companion`, `docs/COMPANION_GUNS.md`; again after every rebuild), with three lists:
1. **A stock to put to a shoulder:** Riot Gun, Maschine Rifle, Nova Rifle (its drawing decides). Not the Coach Gun: it is sawn off.
2. **Melee:** Chain Saw, Knuckles.
3. **Missiles of the set's own, and how far they reach:** the Saturn V's rocket (explodes), the Maschine Rifle's grenade (explodes), the Nova Rifle's shot and its charged ball, the Titan's ball. The numbers go here when they are ported.
Then his `packcheck.py <pack>`: GOOD, LOOK or NO for each gun. It starts no engine.

## Where each gun stands
**"ALL OF THIS IS GREAT" (2026-12-24 11:45), with the Riot Gun, Coach Gun, 1911 and Beretta in front of him. Their looks stay as they are. The rest of the set is made to them.**
| Gun | Forged | Baked at 4096 on his card | Hero | Known |
|---|---|---|---|---|
| Riot Gun | `riot_forged/` | yes (`work\forge\f2_wosriot`) | sent 2026-12-24 11:02 | dents taken off on his word, 2026-12-24 11:25: "yes dents out"; baked again as `f2_wosriot2` |
| Coach Gun | `coach_forged/` | yes (`work\forge\f2_woscoach`) | sent 2026-12-24 11:06 | the red behind the three holes over each chamber is too dark to see in the hero |
| 1911 | `m1911_forged/` | yes (`work\forge\f2_wos1911`) | sent 2026-12-24 11:15 | **"1911 looks great" (2026-12-24 11:25): it is not touched again** |
| Beretta | `beretta_forged/` (the measured bones of Vanilla's 92FS, everything seen is its own) | yes (`work\forge\f2_wosberetta`) | sent 2026-12-24 11:44 | **"god damn BEAUTIFUL" (2026-12-24 11:45): it is not touched again.** The barrel's tip is darker than the drawing's; ten rounds in the magazine as Saturn has, and its backpack's sixteen not provided for; ports and magazine pictures not looked at |
| MP40 | `mp40/`: body, 3 barrels, 3 front ends, 3 stocks, 3 sights | yes, all 13, at home (`f2_many\\wosmp40a`) | sent 2026-12-24 15:01 | its bolt is thrown forward in the pictures; red inside the tube shows through the holes |
| Riot Gun in sections | `riot/`: body, 3 barrels, 3 pumps, 3 stocks, 2 sights (and the MP40's dot) | | | shapes from `riot_forged/` |
| 1911 in sections | `m1911/`: body, 3 barrels, 3 front ends, 3 stocks (its heel, bent rod, walnut), 3 sights, a longer magazine | | | shapes from `m1911_forged/`; the thread is the same as the Beretta's |
| Beretta in sections | `beretta/`: body, 3 barrels, 3 front ends, 3 stocks (its heel, bent rod, a beak), 3 sights, a longer magazine | | | shapes from `beretta_forged/` |
| Coach Gun in sections | `coach/`: body with its breech block, 3 pairs of barrels, 3 front ends, 3 ends for the grip | | | shapes from `coach_forged/`; it has no sight to change |
| Maschine Rifle | `maschine/`: body, 3 barrels, 3 front ends (its own with the grenade launcher), 3 stocks, 3 sights (its own is the arch over its back) | | rough sent 16:41 | the launcher's barrel slides ahead: `glbarrel`; its shell: `glbrass` + `glnose` |
| Rotary Cannon | `rotary/`: body, 3 sets of barrels, 3 handles, 3 ends, 3 sights | | rough sent 17:04; **"i like it"** (17:08), and the handle out of the line of sight | a hundred and twenty; the box is the magazine |
| Saturn V | `saturnv/`: body with its drum, 3 barrels, 3 grips, 3 ends (its own the shoulder hook), 3 sights (its own with the seeker) | | rough sent 17:30; **"GOOD GOD THAT IS AMAZING" (17:33): it stays as it is** | twelve; Saturn shoots them in two sixes |
| Nova Rifle | `nova/`: body, 3 barrels, 3 front ends (its own the hood), 3 ends, 3 sights | | rough sent 18:03 | sixty; ten green lights in the cell, six shots each |
| Titan | `titan/`: body, 3 barrels, 3 front ends (its own the two towers), 3 ends (its own the loop), 3 sights | | rough sent 18:03 | **a hundred and sixty** (`BFGCell`, MaxAmount 160); eight windows in the wheel, twenty each |
| Chain Saw | `saw/`: body with its chain, 3 bars, 3 handles, 3 exhausts | | rough sent 18:25 | it eats nothing: no counter |
| Knuckles | `knuckles/`: the band on the fist, 4 faces | | rough sent 18:25 | it eats nothing: no counter |

**All twelve are cut (2026-12-24 18:30), 143 pieces, light copies and detail made; what hangs on each is loose (20:05, `MOVES.md`). The bake is done on his PC by an agent there: `HANDOFF_BAKE.md`.**

## For the wiring, written down while it is fresh
Everything is in each `make.py`, in the gun's own cm (x = 0 at the trigger): `AT` the joints, `EYE` the line of sight, `RACK`/`SLOT`/`HZ` the bolt's handle, `PORT` where brass comes out, `COUNTER` and `SIX` the ammo looks.
| Gun | One muzzle, in the middle of the bore's mouth | Moves | Goes away as it is shot |
|---|---|---|---|
| `maschine` | (68, 0, 0); launcher (53, 0, -6.05) | `bolt`, `handle` by RACK; `trigger`; `glbarrel` ahead | `brass1..30`+`lead1..30`, the top first |
| `rotary` | (72, 0, 3.75): the barrel at the top | `armature`, `rotor` and the whole barrel piece turn about (y, z) = (0, 0); **the kit must let a section sit `on='spin'`** | `brass1..9`+`lead`+`link`, the next first; `cap1..20`, six shots each |
| `saturnv` | (64, 0, 0) | `drum`, `rocket1..12` and their `bright`, `band`, `nozzle` turn about `AX`, 30 degrees a shot; `rocket1` lies on the bore | a rocket's four parts |
| `nova` | (62.5, 0, 0) | the `cell` comes out downward | `pip1..10`, the lowest last |
| `titan` | (70, 0, 0) | the `wheel` comes out to the left | `window1..8` |
| `saw` | (68.6, 0, 0) | `link0..62` round `LOOP`, `PITCH`; `pull`+`cord` from `KNOB`, back along x | |
| `knuckles` | on the fist as Vanilla's: `keep`, `suited` as in `vanilla/fist_new.py` | | `blood1..3`, `dry1..3` marks, `hot` with Berserk |
- Give their own light (`lit=`): `lamps`, `pip*`, `coil`, `ringlight`, `glow`, `taillamp` (nova); `core`, `window*`, `lens`, `tubes`, `tips`, `lamps`, `slit`, `screenbars` (titan); `lamps` (the arch of the Maschine Rifle); `redglass` (Saturn V); `engine`, `fuel` (saw).
- **A section must be kept to its own gun or class**: the kit fits by place and size only. `only=` or `kind=` in `forge2/mounts.py` and `kit/parts.zs`.
- Which barrels, front ends and sights fit across guns: MP40 and Maschine Rifle share joints, but their lines of sight are 4.75 and 7.60 over the bore, so a barrel with a sight on it stays with its gun.
- The set file is not written, and `problems()` has not been run on it: that comes with it.

Nothing is wired yet: no hands, reload, sounds or script on any of them. The avatar's hand file is made with `python -m forge2.suit` from RS_Avatar and the avatar's tools.
**Before the pack:** the bridge between a set and the avatar is written for Vanilla by name (RSQ_VanillaDoomGuns `avatar/FOR_THE_FORGE.md`, section 5). A second set needs it made general, and one list in RSQ Avatar (`own.zs`, `ArmPieces`) is the Avatar lane's to change.
A bake folder on his PC keeps old files: a job that drops a picture (the Riot Gun's lettering) gets a new name, or its bakes are called old.

## Out of the skill as it stood 2026-12-24 11:24, for this set
- **Ammo display: the set is not finished without it.** Every gun's places are measured on that gun, none copied. No lit tile behind a number, and no Small Box. Judged large, from where the eye is, before he has it.
- **Nothing a wrist sets off answers a hand rolled past 30 degrees** (`Canted()`): that is RSQ Distance Grab's.
- **A live round racked out is gone** (`Eject()`, in the kit).
- **Order at the end:** build, avatar and dressing, ammo display, the one launch on his word, then Rip (`forge2.companion --stock`, `forge2/packcheck.py`: no NO, no LOOK), and Rip again after every rebuild.

MP40, before the first cut: real one 630 mm folded, 833 with the stock out, 251 mm barrel, 32 rounds. Its drawings: `MPGNA0` (from behind: the round end cap, the folded stock's plate, a ringed front sight), `PWHPD0`, `MP4RD0`, side `MPICA0`.
