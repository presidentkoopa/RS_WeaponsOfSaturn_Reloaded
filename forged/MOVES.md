# What moves on each gun of this set

The skill, "What moves on a gun" (his word, 2026-12-24 19:06 and 19:14), gone through line by line. The names are the parts' own, in `<gun>/make.py`; what hangs is in `tools/hangs.py` and comes out as `HUNG.sways`, ready for `Gun(sways=[Sway(**q) for q in ...])`. **Nothing of this has been seen moving yet: it is wired when the set file is written.**

## What hangs and rides its momentum
All of it is tied to the **body**, so it stays when a part is swapped.
| Gun | What | Held | `sways` |
|---|---|---|---|
| Riot Gun | a cut leather sling behind the hand, a buckle, and its loose half | by one end; the half hangs on the first | `sling1` + `sling1st` + `slingbuckle`; `sling2` + `sling2st` on it |
| Coach Gun | a leather lace; a shorter one with a shell's brass head on it | by one end each | `laceknot` + `lace1`; `lace2` + `laceshell` |
| 1911, Beretta | nothing: "it is not touched again" (11:25, 11:45). If he wants a lanyard on them, it is an attachment (`hangs=`) | | |
| MP40 | three empties, each on its own cord, behind the magazine | by one end each | `tally1..3` + `tallycord1..3` |
| Maschine Rifle | two blank tags on a chain, between the magazine and the launcher | by one end; the second tag hangs on the chain | `tagchain` + `tag1`; `tag2` on it |
| Rotary Cannon | the motor's red cord | by both ends | `cable`, stiff .6 |
| Saturn V | the loose end of the chain that holds the lid (the tight part of it is as it was) | by one end | `chaintail` |
| Nova Rifle | an earth lead along its right; a webbing pull under the cell | by both ends; by one, on the cell | `lead`; `celltab` + `celltabst`, `rides='mag'` |
| Titan | a ribbed hose over the tread plate; an earth chain in two lengths | by both ends; by one end | `hose`; `earth1`, `earth2` on it |
| Chain Saw | the fuel line; two corners of a red rag | by both ends; by one end each | `fuelline`; `rag1`; `rag2` |
| Knuckles | five links of a broken chain, at the little finger | by one end | `broken` |

On swapped parts something hangs that is a mesh of its own but cannot move by itself yet, because the kit swings an attachment whole or not at all (`Attachment(hangs=)`): the ring on the Coach Gun's cap, the rings on the steel caps (`stock_none` of the Riot Gun, MP40, Maschine Rifle, Saturn V), the ring in the Beretta's beak, the bull's ring (Knuckles), the flap on the saw's stack. **Asked of the kit: `Attachment(sways=[...])`.**

## The rest of the list
| | Riot | Coach | 1911, Beretta | MP40 | Maschine | Rotary | Saturn V | Nova | Titan | Saw | Knuckles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Slide, bolt, handle, pump, lever | `bolt`; pump: `front` + `bars` | nothing here: it breaks open | slide with its barrel and sight | `bolt` + `handle` | `bolt` + `handle` | nothing here | nothing here | nothing here | nothing here | `pull` + `cord`, to start it | nothing here |
| Trigger, hammer, catches | `trigger`, `lifter` | `trigger` | `trigger`, hammer, slide stop, catch | `trigger`, `catch` | `trigger`, `catch`, `lever`; `gltrigger` | `trigger` | `trigger` | `trigger` | `trigger` | `trigger`, `button` | nothing here |
| Turns | nothing here | nothing here | nothing here | nothing here | nothing here | `armature`, `rotor`, the barrels | `drum`, a twelfth a shot | nothing here | nothing here | the chain, 63 links | nothing here |
| Rounds that go | `brass1..8` + `red1..8` in the tube | two shells | in the magazine | `brass` + `lead` | `brass1..30` + `lead1..30` | `brass1..9`, `cap1..20` | twelve rockets | `pip1..10` | `window1..8` | nothing here: it eats nothing | nothing here |
| The reload | shells by hand | breaks open, two shells | magazine | magazine | magazine; launcher slides ahead, `glbarrel` | the box comes off | rockets into the drum | the cell, downward | the wheel, to the left | nothing here | nothing here |
| Glows, crawls | nothing here | nothing here | nothing here | nothing here | the arch's `lamps` | nothing here | `redglass` in the seeker | `coil`, `ringlight`, `glow`, `lamps`, `taillamp` | `core`, `tubes`, `tips`, `lens`, `slit`, `lamps` | `engine` | `hot`, with Berserk |
| Heat | barrel | nothing here | nothing here | barrel | barrel | barrels | bell | nothing here: it is cold | nothing here | `engine` | nothing here |
| Kick, twirl, toss, lag | the kit | the kit | the kit | the kit | the kit | the kit | the kit | the kit | the kit | the kit | the kit |

## The avatar
In this set as in every set: `python -m forge2.avatar fetch`, then `python -m forge2.avatar <set.pk3> <out.pk3> --number <n>`, before the one launch. Every grip is made for his hand.
