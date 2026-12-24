# Weapons of Saturn, forged, in parts

The new set: every gun sculpted from Saturn's drawings, with barrels, front ends, stocks and sights that come off and others that go on, and all six ammo looks measured on it. It is not the pack in this repo (WoS_Reloaded 1.3.3) and changes nothing in it. **Nothing here is wired into a game yet, and only the MP40 has been baked.**

```
saturn (HEAD)
  beretta      14 pieces, light copy 14, baked 0, ammo counter PLANNED, wired no, last touched 12-24 16:11
  coach        10 pieces, light copy 10, baked 0, ammo counter PLANNED, wired no, last touched 12-24 16:11
  m1911        14 pieces, light copy 14, baked 0, ammo counter PLANNED, wired no, last touched 12-24 16:11
  mp40         13 pieces, light copy 13, baked 13, ammo counter PLANNED, wired no, last touched 12-24 16:11
  riot         12 pieces, light copy 12, baked 0, ammo counter PLANNED, wired no, last touched 12-24 16:11
```

- `<gun>/make.py`: its shape, its joints, its ammo counter (`COUNTER`, `SIX`). `<gun>/look_all.py`: its surfaces. A folder a part: `low.npz` (the light copy the game gets), `detail_n.png`, `bend.png`.
- `riot_forged/`, `coach_forged/`, `m1911_forged/`, `beretta_forged/`: the four as he passed them on 2026-12-24. The guns in parts take their shapes from these.
- `renders/`: pictures. Those called rough are small ones from before the bake.
- `NOTES.md`: the owner's words for this set, his rules, where each gun stands.
- **Worked on in RS_Forge2, `examples/saturn/`**: the scripts need that repo round them. The textures, 4K and 1K, come here after the bake.
