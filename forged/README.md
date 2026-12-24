# Weapons of Saturn, forged

The new set: every gun sculpted from Saturn's drawings, turned into a game mesh and baked at 4K. It is not the pack in this repo (WoS_Reloaded 1.3.3) and changes nothing in it. Nothing here is wired into a game yet.

**2026-12-24 11:48: the set waits until the owner says the test rifle feels good.**

| Gun | |
|---|---|
| Riot Gun | forged, baked, passed |
| Coach Gun | forged, baked, passed |
| 1911 | forged, baked, passed |
| Beretta | forged, baked, passed |
| MP40 | next. The first one with barrel, front end, stock and sight as whole pieces of their own |
| Maschine Rifle, Rotary Cannon, Saturn V, Nova Rifle, Titan, Chain Saw, Knuckles | not begun |

<img src="renders/Riot_Gun.jpg" width="49%"> <img src="renders/Coach_Gun.jpg" width="49%">
<img src="renders/1911.jpg" width="49%"> <img src="renders/Beretta.jpg" width="49%">

- `<gun>_forged/`: `weapon.py` (its shape), `look.py` (its surfaces and cameras), `low.npz` (the finished game mesh), `bend.png`, `detail_n.png` (what the bake is laid on).
- `NOTES.md`: the owner's words for this set, his rules, where each gun stands and what is known to be weak.
- **Worked on in RS_Forge2, `examples/saturn/`.** These are copies: the scripts need that repo round them, and the Beretta stands on its `examples/vanilla/pistol_forged`.
- **The 4K bakes are not in here**, they are too big: on the owner's PC, under `E:\DOOMWork\_tools\claude_bridge_UZDXREMA\work\forge\`, in `f2_wosriot2`, `f2_woscoach`, `f2_wos1911`, `f2_wosberetta`.
