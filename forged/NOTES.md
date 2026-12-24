# Weapons of Saturn, forged: his words, and where it stands

- 2026-12-24 10:21: "deliver an arresting visual appearance in a doom voice but a few steps to the left of Vanilla, WoS is loud, punchy, tough. also our player avatar has quick kicks" (so the set has no kick of its own).
- 2026-12-24 10:47: "remove the word RIOT, stop putting jargon on our guns". **No words, no numbers, no maker's marks on any gun of this set.** What a flat place needs is wear, not lettering.
- 2026-12-24 11:07: "be careful on shotgun shell textures. the back of them need to be centered". Checked on the game's mesh with its baked picture: `tools/shell_backs.py`. Every round of every gun gets it before it is handed over. Centred: Riot Gun, Coach Gun, 1911, Beretta.
- 2026-12-24 11:07: "update to the skill to add on weapon ammo displays, confirm you see it". Read whole at 11:24 ("Fitting the ammo display", "So that Rip Van Tear can carry the set's guns", and the sideways, avatar and sections parts that came with them).
- The engine is not started without his say so (2026-12-24 10:08). The finished pack goes to Desktop, folder WEAPONTEST (same message).
- **2026-12-24 11:48: "i am baking a test rifle. we have to wait until test is complete. cancal alarms, commit and push to Wos online Repo". THE SET WAITS until he says the test rifle feels good. No alarm is set; his card is his.**
- 2026-12-24 11:45: "From the next gun on, make barrel, front end, stock and sight whole pieces of their own: each one closed at the joint, with nothing of the body fused to it, and the body finished behind it, so a longer or shorter one can go in its place. Keep joints the same size within a class (pistol, shotgun, rifle). Do not forge the Riot Gun, Coach Gun or 1911 again; their pieces are already apart. Do not make extra barrels or stocks yet, and do not wire sections, until the owner says the test rifle feels good." (`docs/ATTACHMENTS.md`, "Sections"; `examples/uac_sections.py`.) The MP40 is the first gun this holds for.

What the set shares, so that it is one set: round holes with fire or red shells behind them, black skin beaten back to bare steel, one iron repair a gun. What differs: each gun has its own black (crinkle paint, browned iron, ...), its own wood.

## Rip Van Tear (RSQ Companion) carries this set too: his page and checker, 2026-12-24 10:51
The short way, because Forge2 builds it: the finished pack, avatar inside, goes to the Companion lane (`python -m forge2.companion`, `docs/COMPANION_GUNS.md`; again after every rebuild), with three lists:
1. **A stock to put to a shoulder:** Riot Gun, Maschine Rifle, Nova Rifle (its drawing decides). Not the Coach Gun: it is sawn off.
2. **Melee:** Chain Saw, Knuckles.
3. **Missiles of the set's own, and how far they reach:** the Saturn V's rocket (explodes), the Maschine Rifle's grenade (explodes), the Nova Rifle's shot and its charged ball, the Titan's ball. The numbers go here when they are ported.
Then his `packcheck.py <pack>`: GOOD, LOOK or NO for each gun. It starts no engine.

## Where each gun stands
**"ALL OF THIS IS GREAT" (2026-12-24 11:45), with the Riot Gun, Coach Gun, 1911 and Beretta in front of him. The four stay as they are; a change to one only on his word. The rest of the set is made to them.**
| Gun | Forged | Baked at 4096 on his card | Hero | Known |
|---|---|---|---|---|
| Riot Gun | `riot_forged/` | yes (`work\forge\f2_wosriot`) | sent 2026-12-24 11:02 | dents taken off on his word, 2026-12-24 11:25: "yes dents out"; baked again as `f2_wosriot2` |
| Coach Gun | `coach_forged/` | yes (`work\forge\f2_woscoach`) | sent 2026-12-24 11:06 | the red behind the three holes over each chamber is too dark to see in the hero |
| 1911 | `m1911_forged/` | yes (`work\forge\f2_wos1911`) | sent 2026-12-24 11:15 | **"1911 looks great" (2026-12-24 11:25): it is not touched again** |
| Beretta | `beretta_forged/` (the measured bones of Vanilla's 92FS, everything seen is its own) | yes (`work\forge\f2_wosberetta`) | sent 2026-12-24 11:44 | **"god damn BEAUTIFUL" (2026-12-24 11:45): it is not touched again.** The barrel's tip is darker than the drawing's; ten rounds in the magazine as Saturn has, and its backpack's sixteen not provided for; ports and magazine pictures not looked at |
| MP40, Maschine Rifle, Rotary Cannon, Saturn V, Nova Rifle, Titan, Chain Saw, Knuckles | not begun | | | the pistols are real ones: real sizes first |

Nothing is wired yet: no hands, reload, sounds or script on any of them. The avatar's hand file is made with `python -m forge2.suit` from RS_Avatar and the avatar's tools.
**Before the pack:** the bridge between a set and the avatar is written for Vanilla by name (RSQ_VanillaDoomGuns `avatar/FOR_THE_FORGE.md`, section 5). A second set needs it made general, and one list in RSQ Avatar (`own.zs`, `ArmPieces`) is the Avatar lane's to change.
A bake folder on his PC keeps old files: a job that drops a picture (the Riot Gun's lettering) gets a new name, or its bakes are called old.

## Out of the skill as it stood 2026-12-24 11:24, for this set
- **Ammo display: the set is not finished without it.** Every gun's places are measured on that gun, none copied. No lit tile behind a number, and no Small Box. Judged large, from where the eye is, before he has it.
- **Nothing a wrist sets off answers a hand rolled past 30 degrees** (`Canted()`): that is RSQ Distance Grab's.
- **A live round racked out is gone** (`Eject()`, in the kit).
- **Order at the end:** build, avatar and dressing, ammo display, the one launch on his word, then Rip (`forge2.companion --stock`, `forge2/packcheck.py`: no NO, no LOOK), and Rip again after every rebuild.

MP40, before the first cut: real one 630 mm folded, 833 with the stock out, 251 mm barrel, 32 rounds. Its drawings: `MPGNA0` (from behind: the round end cap, the folded stock's plate, a ringed front sight), `PWHPD0`, `MP4RD0`, side `MPICA0`.
