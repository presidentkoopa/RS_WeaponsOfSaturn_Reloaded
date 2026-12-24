# Weapons of Saturn, forged, in parts

The new set: every gun sculpted from Saturn's drawings, with barrels, front ends, stocks and sights that come off and others that go on, and all six ammo looks measured on it. It is not the pack in this repo (WoS_Reloaded 1.3.3) and changes nothing in it. 

<p align="center"><img src="heroes/riot_gun.jpg" alt="Riot Gun" width="900"><br><b>Riot Gun</b></p>

<p align="center"><img src="heroes/coach_gun.jpg" alt="Coach Gun" width="900"><br><b>Coach Gun</b></p>

<p align="center"><img src="heroes/1911.jpg" alt="1911" width="900"><br><b>1911</b></p>

<p align="center"><img src="heroes/beretta.jpg" alt="Beretta" width="900"><br><b>Beretta</b></p>

<p align="center"><img src="heroes/mp40.jpg" alt="MP40" width="900"><br><b>MP40</b></p>

<p align="center"><img src="heroes/mp40_other_parts.jpg" alt="MP40, other parts on it" width="900"><br><b>MP40, other parts on it</b></p>

**Nothing here is wired into a game yet.** The MP40 is baked in parts; the Riot Gun, Coach Gun, 1911 and Beretta above are the whole guns he passed, and go into the oven again in parts, with the rest of the set.

```
saturn (HEAD)
  beretta      14 pieces, light copy 14, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  coach        10 pieces, light copy 10, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  knuckles      5 pieces, light copy 5, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31. No barrels, stocks
  m1911        14 pieces, light copy 14, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  maschine     13 pieces, light copy 13, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  mp40         13 pieces, light copy 13, baked 13, ammo counter PLANNED, wired no, last touched 12-24 18:31
  nova         13 pieces, light copy 13, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  riot         12 pieces, light copy 12, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  rotary       13 pieces, light copy 13, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  saturnv      13 pieces, light copy 13, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  saw          10 pieces, light copy 10, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
  titan        13 pieces, light copy 13, baked 0, ammo counter PLANNED, wired no, last touched 12-24 18:31
```

- `<gun>/make.py`: its shape, its joints, its ammo counter (`COUNTER`, `SIX`). `<gun>/look_all.py`: its surfaces. A folder a part: `low.npz` (the light copy the game gets), `detail_n.png`, `bend.png`.
- `riot_forged/`, `coach_forged/`, `m1911_forged/`, `beretta_forged/`: the four as he passed them on 2026-12-24. The guns in parts take their shapes from these.
- `heroes/`: the showpieces above, full size, for the front page.
- `renders/`: pictures. Those called rough are small ones from before the bake.
- `NOTES.md`: the owner's words for this set, his rules, where each gun stands.
- **Worked on in RS_Forge2, `examples/saturn/`**: the scripts need that repo round them. The textures, 4K and 1K, come here after the bake.
