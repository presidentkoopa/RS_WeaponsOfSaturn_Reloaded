"""The 1911 in sections (his word, 2026-12-24 14:01). The gun is the one he passed ("1911 looks great"): ../m1911_forged/weapon.py's shapes, parted where something comes off.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

  barrel    its last centimetre is a thread inside the bushing now. Others: a long one with a knurled nut; a compensator as big as the slide's nose, holed.
  front     the strip under the frame's nose. Others: a leg to hold it by; a weight with teeth.
  stock     the heel of the grip. Others: a stock of bent rod; the walnut one it was once carried in.
  top       the back sight, out of a slot across the slide. Others: a ghost ring; a red dot window.
  magazine  nothing, or a sleeve round its foot with three more in it."""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import pistols as Q  # noqa: E402
import counters  # noqa: E402
import sections  # noqa: E402
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import Vol  # noqa: E402
from joints import PISTOL as J_  # noqa: E402

ROUGH = Q.ROUGH
W, with_last = sections.bones(HERE, 'm1911_forged', ROUGH)
K = W.K
FACE = 12.98 * K
P_ = dict(J=FACE - J_['NOSE'], BORE=.573 * K, FACE=FACE, TOP=1.12 * K, REAR=-5.26 * K, EYE=1.60 * K, BLOCK=(1.17 * K, 1.17 * K, -2.28 * K))
F_ = dict(x0=4.1 * K, x1=8.62 * K, z=-2.13 * K, w=1.05 * K)
H_ = dict(x=-8.135 * K, z=-9.35 * K, w=1.02 * K, low=-11.5 * K, back=-9.2 * K)
AT = dict(front=(F_['x0'], 0, F_['z']), stock=(H_['x'], 0, (H_['z'] + H_['low']) / 2), barrel=(P_['J'], 0, 0), top=(P_['REAR'], 0, P_['TOP']), magazine=W.MOUNTS['magazine'][0])
# a socket in the frame, left, ahead of the slide stop: the line of light comes out of it and the number stands on that
COUNTER = dict(look='Number on a Line', at=(3.42, 1.12 * K, -1.80 * K), size=.80, says='8', port=.30, why='a pistol has no flat an eye can read: one lamp socket in the black frame, and the light does the rest')
# all six looks of the menu, measured on this gun: forge2/ammo_looks.py's PLACE, in the gun's own cm (arc: how far ahead, its size, how many marks). Looked at: ../tools/six.py
SIX = dict(k=.70, d=2, left=(2.42, -1.18), metal=((-3.75, 1.26), (-1.25, 1.70), 1.5), ride=1, plate=(-5.2, 3.5, 1.6), side=(6.55, -1.84, 1.8, .80), tube=(.2, 10.4, .72, .22), arc=(1.5, .62, 8))
grown = lambda q: ((np.asarray(q[0], float) * K).astype(np.float32), *q[1:])


life = lambda q: ((q[0] / K).astype(np.float32), *q[1:])                  # (body() grows everything at its end)
in_cm = lambda v, do, *a: Q.in_cm(v, K, do, *a)


def rear():
    """The back sight, as he passed it, on a foot of its own. (weapon.py's sights(), its first half.)"""
    a = Vol((-6.1, -4.4), (-1.0, 1.0), (.75, 1.85), .015 * ROUGH[0])
    a.add(a.plate(W.fil([(-5.92, .95), (-5.92, 1.56), (-5.62, 1.66), (-5.30, 1.62), (-4.62, 1.18), (-4.60, .95)], .07), a.map(lambda x, z: .80 - .12 * W.ss(1.2, 1.66, z)), r=.05))
    a.cut(a.box((-9, -4), (-.16, .16), (1.36, 3), r=.03), r=.015)
    a.cut(a.box((-9, -5.84), (-.52, .52), (1.02, 1.24), r=.03))
    a.F = np.where(np.abs(a.X + 5.26) > J_['SLOT'] / K, np.minimum(a.F, W.full(a, a.Z - 1.085)), a.F).astype(np.float32)
    in_cm(a, Q.tail, P_, .80 * K)
    return a.mesh()


def front_blade():
    b = Vol((11.0, 12.3), (-.3, .3), (.95, 1.75), .012 * ROUGH[0])
    b.add(b.plate(W.fil([(11.2, .98), (11.42, 1.44), (11.62, 1.58), (11.86, 1.58), (12.08, 1.40), (12.12, .98)], .08), .135, r=.035))
    return b.mesh()


def body():
    out = dict(slide=with_last(W.slide, lambda v: in_cm(v, Q.slot, P_)), bushing=W.bushing(), spring=W.spring(), barrel=with_last(W.barrel, lambda v: in_cm(v, Q.thread, P_['J'])), blade=front_blade(), extractor=W.extractor(), frame=with_last(W.frame, lambda v: (in_cm(v, counters.cut, COUNTER), in_cm(v, Q.part, F_, H_))), dial=life(counters.dial(COUNTER, ROUGH[0])), tang=W.tang(),
               trigger=W.trigger(), hammer=W.hammer(), stop=W.stop(), button=W.button(), safety=W.safety(), gripl=W.grip(1), gripr=W.grip(-1), plate=W.plate(), screws=W.screws(), bigscrew=W.bigscrew(), magazine=W.magazine(), base=W.base())
    out['cbrass'], out['clead'] = W.round_at(W.BREECH + .03, 0, 0)
    for k, (y, z) in enumerate(W.ROUNDS, 1):
        out['brass%d' % k], out['lead%d' % k] = W.round_at(W.MX(z) - 1.62, y, z)
    return {n: grown(q) for n, q in out.items()}


def brass(x, z):
    return [grown(q) for q in W.round_at(x / K, 0, z / K)]


def mag_long():
    return Q.longer(P_, lambda z: W.MX(z / K) * K, 2.03 * K, .92 * K, -12.16 * K, 3.9, brass)


M_ = W.MADE
BODY = {k: v for k, v in M_.items() if k not in ('sights', 'whitebar')}
BODY['blade'], BODY['dial'] = ('blued', 1500), ('steel', 500)
ALL = dict(
    body=(body, None, BODY, {}, W.SAME),
    barrel=(lambda: Q.tip(P_, W.MUZZLE * K), 'barrel', dict(tip=('steel', 5000)), {}),
    barrel_long=(lambda: Q.long_(P_), 'barrel', dict(tip=('steel', 14000)), {}),
    barrel_comp=(lambda: Q.comp(P_), 'barrel', dict(comp=('steel', 16000), compscrews=('steel', 1400)), {}),
    front=(lambda: dict(strip=grown(with_last(W.frame, lambda v: in_cm(v, Q.split_front, F_)))), 'front', dict(strip=('blued', 2500)), {}),
    front_grip=(lambda: Q.foregrip(F_), 'front', dict(strip=('blued', 2200), knuckle=('steel', 2200), leg=('steel', 9000), frontscrews=('steel', 1500)), {}),
    front_weight=(lambda: Q.weight(F_), 'front', dict(strip=('steel', 7500), frontscrews=('steel', 600)), {}),
    stock=(lambda: dict(heel=grown(with_last(W.frame, lambda v: in_cm(v, Q.split_heel, H_)))), 'stock', dict(heel=('blued', 2500)), {}),
    stock_wire=(lambda: Q.wire(H_), 'stock', dict(shoe=('steel', 2600), rods=('steel', 3000), plate=('steel', 5000), stockscrews=('steel', 900)), {}),
    stock_wood=(lambda: Q.paddle(H_), 'stock', dict(shoe=('steel', 2600), wood=('walnut', 14000), ferrule=('steel', 3500), plate=('steel', 5000), stockscrews=('steel', 1200)), {}),
    sight=(lambda: dict(sight=grown(rear()), whitebar=grown(W.whitebar())), 'top', dict(sight=('blued', 4500), whitebar=M_['whitebar']), {}),
    sight_ghost=(lambda: Q.ghost(P_), 'top', dict(sight=('blued', 6000), sightdots=('white_paint', 400)), {}),
    sight_dot=(lambda: Q.dot(P_), 'top', dict(sight=('blued', 8000), sightdots=('steel', 1200)), {}),
    mag_long=(mag_long, 'magazine', dict(sleeve=('blued', 12000), xbrass=('brass', 1500), xlead=('copper', 900)), {}))
DIMS = dict(body=sections.DIM % ('m1911_forged', (0.0, 0.0, 0.0), dict(blade='sights')))
PANES = dict(sight_dot=lambda: Q.dotpane(P_))
HID = ('cbrass', 'clead')
_c = (4.4, 0, -5.4)
CAMS = dict(all=((.20, 1, .22), (-3.5, 0, -4.6), 66, 0, .50), hero=((.20, 1, .22), _c, 40, 0, .62), right=((-.24, -1, .26), _c, 40, 0, .62), back=((-1, .42, .50), (-3, 0, -1.6), 28, 0, .85))
STAGE = 'dict(fstop=9,wall=48,exp=.80,nearer=1.2)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_comp=('barrel_comp', 'front_weight', 'stock_wire', 'sight_ghost', 'mag_long'), whole_long=('barrel_long', 'front_grip', 'stock_wood', 'sight_dot'), whole_apart=())

if __name__ == '__main__':
    sections.run(globals())
