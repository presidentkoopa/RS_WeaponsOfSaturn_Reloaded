"""The Beretta in sections (his word, 2026-12-24 14:01). The gun is the one he passed ("god damn BEAUTIFUL"): ../beretta_forged/weapon.py's shapes, parted where something comes off.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

  barrel    its last centimetre is a thread inside the slide's nose now, the same as the 1911's. Others: a long one with a knurled nut; a compensator, holed.
  top       the back sight, out of a slot across the slide. Others: a ghost ring; a red dot window.
  magazine  nothing, or a sleeve round its foot: Saturn's backpack gives this gun sixteen."""
import importlib.util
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
from forge2.forged.kit.solids import Vol, join  # noqa: E402
from joints import PISTOL as J_  # noqa: E402

ROUGH = Q.ROUGH
_s = importlib.util.spec_from_file_location('beretta_bones', os.path.join(HERE, '..', 'beretta_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
V, K = W.V, W.K
W.V.vol = lambda x, y, z, vox: W.Cutting(x, y, z, vox * ROUGH[0])
with_last = W.with_last
FACE = V.FRONT * K
P_ = dict(J=FACE - J_['NOSE'], BORE=.45 * K, FACE=FACE, TOP=V.BLOCK * K, REAR=-5.85 * K, EYE=1.72 * K, BLOCK=(1.30, 1.24, -1.36))
AT = dict(barrel=(P_['J'], 0, 0), top=(P_['REAR'], 0, P_['TOP']), magazine=W.MOUNTS['magazine'][0])
# a socket in the frame, left, ahead of the takedown lever: the line of light comes out of it and the number stands on that
COUNTER = dict(look='Number on a Line', at=(6.95, 1.475, -2.02), size=.80, says='11', port=.30, why='the same as the 1911\'s: the two are a pair, one in each hand')
# all six looks of the menu, measured on this gun: forge2/ammo_looks.py's PLACE, in the gun's own cm (arc: how far ahead, its size, how many marks). Looked at: ../tools/six.py
SIX = dict(k=.70, d=2, left=(5.95, -1.22), metal=((-4.0, 1.26), (-1.5, 1.70), 1.6), ride=1, plate=(-5.2, 3.7, 1.6), side=(9.6, -1.95, 1.8, .90), tube=(.2, 10.4, .30, .22), arc=(1.5, .62, 11))
grown = lambda q: ((np.asarray(q[0], float) * K).astype(np.float32), *q[1:])
in_cm = lambda v, do, *a: Q.in_cm(v, K, do, *a)


def rear():
    """The back sight as he passed it (the first half of the bones' sights()), on a foot of its own; its two dots with it."""
    a = Vol((-6.9, -4.9), (-.9, .9), (.9, 1.95), .016 * ROUGH[0])
    a.add(a.plate(V.fil([(-6.62, 1.0), (-6.42, 1.40), (-6.22, 1.84), (-5.72, 1.84), (-5.55, 1.45), (-5.12, 1.12), (-5.05, 1.0)], .09), a.map(lambda x, z: .86 - .20 * V.ss(1.35, 1.80, z)), r=.05))
    a.cut(a.box((-9, -4), (-.17, .17), (1.52, 3), r=.03), r=.015)
    for y in (.38, -.38):
        a.cut(a.capsule((-6.6, y, 1.66), (-6.10, y, 1.66), .10))
    a.F = np.where(np.abs(a.X + 5.85) > J_['SLOT'] / K, np.minimum(a.F, V.full(a, a.Z - (V.BLOCK - .035))), a.F).astype(np.float32)
    in_cm(a, Q.tail, P_, .84 * K)
    dots = join([B.turned([(0, 0), (.0, .080), (.05, .092), (.16, .092)], (-6.325, y, 1.66), 'x', 24) for y in (.38, -.38)])
    return dict(sight=grown(a.mesh()), dots=grown(dots))


def blade():
    b = Vol((10.1, 12.1), (-.4, .4), (.95, 1.75), .014 * ROUGH[0])
    b.add(b.plate(V.fil([(10.72, .95), (10.74, 1.30), (10.98, 1.60), (11.30, 1.60), (11.66, 1.30), (11.86, .95)], .10), .155, r=.035))
    b.cut(b.capsule((10.4, 0, 1.44), (10.86, 0, 1.44), .078))
    return b.mesh(), B.turned([(0, 0), (.0, .062), (.05, .070), (.16, .070)], (10.83, 0, 1.44), 'x', 24)


def body():
    def slide(v):
        W.flutes(v)
        in_cm(v, Q.slot, P_)

    def barrel(v):
        W.ports(v)
        in_cm(v, Q.thread, P_['J'])
    keep, frame_ = (V.sights, V.dots), V.frame
    try:
        V.sights, V.dots = lambda: blade()[0], lambda: blade()[1]
        old = W.with_last
        W.with_last = lambda make, last: old(make, slide if make is V.slide else barrel if make is V.barrel else last) if make in (V.slide, V.barrel) else make()
        V.frame = lambda f=frame_: old(f, lambda v: in_cm(v, counters.cut, COUNTER))
        out = W.build()
    finally:
        (V.sights, V.dots), V.frame = keep, frame_
        W.with_last = old
    out['dial'] = counters.dial(COUNTER, ROUGH[0])
    return out


def brass(x, z):
    return [grown(q) for q in V.round_at(x / K, 0, z / K)]


def mag_long():
    return Q.longer(P_, lambda z: V.MX(z / K) * K + .06, 2.02 * K, 1.12 * K, -12.58 * K, 4.6, brass, 4)


M_ = W.MADE
ALL = dict(
    body=(body, None, dict(M_, dial=('steel', 500), sights=('blued', 1600), dots=('white_paint', 160)), {}, W.SAME),
    barrel=(lambda: Q.tip(P_, V.MUZZLE * K), 'barrel', dict(tip=('steel', 5500)), {}),
    barrel_long=(lambda: Q.long_(P_), 'barrel', dict(tip=('steel', 14000)), {}),
    barrel_comp=(lambda: Q.comp(P_), 'barrel', dict(comp=('steel', 16000), compscrews=('steel', 1400)), {}),
    sight=(rear, 'top', dict(sight=('blued', 4500), dots=('white_paint', 300)), {}),
    sight_ghost=(lambda: Q.ghost(P_), 'top', dict(sight=('blued', 6000), sightdots=('white_paint', 400)), {}),
    sight_dot=(lambda: Q.dot(P_), 'top', dict(sight=('blued', 8000), sightdots=('steel', 1200)), {}),
    mag_long=(mag_long, 'magazine', dict(sleeve=('blued', 13000), xbrass=('brass', 2000), xlead=('copper', 1200)), {}))
DIMS = dict(body=sections.DIM % ('beretta_forged', (0.0, 0.0, 0.0), {}))
PANES = dict(sight_dot=lambda: Q.dotpane(P_))
HID = ('cbrass', 'clead')
_c = (3.6, 0, -5.4)
CAMS = dict(hero=((.22, 1, .24), _c, 41, 0, .62), right=((-.26, -1, .30), _c, 41, 0, .62), back=((-1, .42, .50), (-3, 0, -1.6), 28, 0, .85))
STAGE = 'dict(fstop=9,wall=48,exp=1.0,nearer=1.2)'
WHOLE = dict(whole_own=('barrel', 'sight'), whole_comp=('barrel_comp', 'sight_ghost', 'mag_long'), whole_long=('barrel_long', 'sight_dot'), whole_apart=())

if __name__ == '__main__':
    sections.run(globals())
