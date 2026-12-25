"""Weapons of Saturn's Saturn V, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Its drawings: SATVA0 / SATVD0 (from behind: a great black bell of a mouth with a U cut in the top of its rim to aim through, ring after ring after ring of rib running up to it; two bright rods either side of the middle of its back; at the
right a black tube with a glass in it, and under that a drum with a shine on it; his left hand out to the left on a grip under a grey bar), LAWNA0 (from the side: a hook at the back with red in it, a hump of a breech, ribs under the
barrel, a bulb of a mouth), MSLEA3A7 (its rocket: near black, bright rings, a red band). It holds twelve and shoots them in two sixes. Sizes: rockets 32 mm across and 125 long; 83 cm with its bell.
x = 0 at the trigger, z = 0 at the bore, y to its left, cm. Joints: ../tools/joints.py (LAUNCHER).

What is its own and why:
  drum       twelve rockets in the open, like a revolver's: the ones that are gone are holes he can see through, from where his eye is.
  ribs       the drawing's: a barrel that is all cooling rings, each one wider than the last, till it opens.
  seeker     the black tube at the right: a red glass eye that looks where the rockets are to go.
  chain      the lid over the breech has lost its hinge, and somebody has put a chain round it and pulled it tight with a bolt.
No words on it."""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import counters  # noqa: E402
import hangs  # noqa: E402
import sections  # noqa: E402
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import join, spline, turned  # noqa: E402
from joints import LAUNCHER as J_  # noqa: E402
from shapes import ROUGH, both, fat, fil, full, hole, holes, knurl, lathe, line_round, rounded, ss, vol  # noqa: E402

BACK, J, MUZZLE = -14.0, 27.0, 64.0
HW, Z0, LAND, RC = 3.70, -4.00, 3.90, 1.35
T0, EYE = -1.6, 6.15
RR, RL, N = 1.55, 12.3, 12                       # a rocket: its radius, how long
DR, DX = 6.30, (7.3, 20.0)                       # the drum: how far its rockets stand from its axle, and from where to where
AX = (-DR * math.sqrt(.5), -DR * math.sqrt(.5))  # its axle (y, z): one rocket always lies on the bore
DO = 8.05
FX = 23.6
AT = dict(barrel=(J, 0, 0), front=(FX, 0, 0), stock=(BACK, 0, 0), top=(T0, 0, LAND))
COUNTER = dict(look='Number in the Gun', at=(-9.55, 0, 4.18), size=1.70, says='12', face=((-10.95, 3.38), (-8.15, 4.98), 3.3), why='the hump of its breech ends in a slope that faces him, right under the line he aims along: a black glass sunk in it, two big figures')
SIX = dict(k=1.0, d=2, left=(2.2, 3.4), metal=((-10.95, 3.38), (-8.15, 4.98), 3.3), plate=(-6.6, 8.2, 4.0), side=(-4.0, .4, 3.9, 1.7), tube=(-2.0, 5.4, 3.9, .36), arc=(14.0, 1.1, 12))
seat = lambda k: (AX[0] + DR * math.sin(math.radians(45 + 360 * k / N)), AX[1] + DR * math.cos(math.radians(45 + 360 * k / N)))      # seat 0 is the bore


# ================================================================ the body
def breech():
    v = vol((BACK - .1, 20.7), (-3.9, 3.9), (-4.2, 5.4), .038)
    s = rounded(v, HW, Z0, LAND, RC)
    v.add(v.meet(s, np.minimum(v.X - np.float32(BACK), np.float32(20.6) - v.X), .20))
    v.add(v.plate(fil([(BACK + .9, 3.0), (BACK + 1.9, 3.35), (-11.4, 3.42), (-7.9, 5.12), (-6.3, 5.12), (-5.0, 3.6), (-5.0, 3.0)], (.1, .4, .3, .3, .5, .4, .1)), 2.45, r=.35), .25)
    counters.cut(v, COUNTER, rim=.24, up=.16, deep=1.6)
    # the bed for the sight, and a long rail of notches ahead of it
    v.add(v.box((T0 - 2.45, T0 + 2.45), (-1.30, 1.30), (LAND - .5, LAND), .06))
    for i in range(8):
        x = 2.6 + i * 2.05
        v.cut(v.box((x, x + .85), (-1.15, 1.15), (LAND - .32, 9), .08), .06)
    for sg in both:                                                                                 # two channels the bright rods lie in
        v.cut(v.capsule((-4.4, sg * 2.32, LAND - .05), (19.0, sg * 2.32, LAND - .05), .58), .07)
        v.cut(v.box((BACK + 1.0, 5.6), *[sorted((sg * 3.52, sg * 9))], (.95, 1.09), 0), .03)
        v.cut(v.box((BACK + 1.0, 5.6), *[sorted((sg * 3.52, sg * 9))], (-2.20, -2.06), 0), .03)
    for i in range(6):                                                                               # leaning vents on the left, over the drum's side
        x = -9.4 + i * 1.5
        for sg in both:
            v.cut(v.capsule((x - .45, sg * 3.75, -1.55), (x + .45, sg * 3.75, .35), .26), .07)
    # the drum turns in it: open to the right and below, a wall left above and on the left; through that the set's holes
    v.cut(v.meet(full(v, np.float32(DO + .10) - np.hypot(v.Y - np.float32(AX[0]), v.Z - np.float32(AX[1]))), full(v, np.minimum(v.X - np.float32(DX[0] - .22), np.float32(DX[1] + .22) - v.X)), .10), .08)
    for i in range(4):
        v.cut(v.rody(9.05 + i * 3.05, .20, 1.08, 0, 99), .14)
    for i in range(3):
        v.cut(v.rody(10.58 + i * 3.05, -2.25, .55, 0, 99), .10)
    v.cut(v.rodx(0, 0, RR + .16, 2.0, 99, .05), .08)                                                   # the bore
    v.cut(v.rodx(0, 0, .62, -4, 3.0), .05)
    # its back, finished: a sunk face, a ring, a stud, four sockets
    v.cut(v.rodx(0, 0, 2.95, -99, BACK + .18), .05)
    v.cut(full(v, np.minimum(.12 - np.abs(np.hypot(v.Y, v.Z) - np.float32(1.75)), np.float32(BACK + .36) - v.X)), .03)
    v.add(v.rodx(0, 0, .85, BACK - .02, BACK + .8, .10), .06)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        v.cut(full(v, np.minimum(.30 - np.hypot(v.Y - np.float32(2.36 * math.sin(a)), v.Z - np.float32(2.36 * math.cos(a))), np.float32(BACK + .7) - v.X)), .04)
    return v.mesh()


def nose():
    """The round end of it, that the band goes round and the barrel goes into."""
    v = vol((19.8, J + .1), (-5.0, 5.0), (-5.0, 5.2), .036)
    v.add(lathe(v, [(20.05, 4.55), (20.9, 4.55), (21.1, 4.12), (J - .9, 4.12), (J - .9, 4.12), (J - .15, 4.12), (J, 3.98)], .07))
    v.add(v.box((20.05, 21.0), (-3.6, 3.6), (1.5, 4.55), .2), .15)
    v.cut(v.rodx(0, 0, RR + .16, -99, 99, 0), .05)
    v.cut(v.rodx(0, 0, J_['PLUG'] + .06, J - J_['PLUG_L'] - .08, 99), .08)
    v.cut(full(v, np.minimum(np.minimum(np.float32(3.62) - np.hypot(v.Y, v.Z), np.hypot(v.Y, v.Z) - np.float32(2.95)), v.X - np.float32(J - .16))), .04)
    line_round(v, J - .55, 4.12, .06, .10)
    return v.mesh()


def rods():
    """Copper, bright where a sleeve has gone over it: the drawing's two lines."""
    out = []
    for s in both:
        out.append(B.tube([(-3.9, s * 2.32, LAND - .02), (7.0, s * 2.32, LAND - .02), (18.5, s * 2.32, LAND - .02)], .40, 18))
    return join(out)


def clips():
    v = vol((-4.8, 19.4), (-3.2, 3.2), (2.9, 4.9), .030)
    for s in both:
        for x in (-4.2, 3.1, 10.4, 18.4):
            v.add(v.box((x - .48, x + .48), sorted((s * 1.66, s * 2.98)), (3.3, 4.55), .16))
            v.cut(v.box((x - .06, x + .06), (-9, 9), (4.42, 9), 0), .02)
    return v.mesh()


def lid():
    """The lid over the breech's left half, that the chain holds down."""
    v = vol((-3.4, 5.9), (3.2, 4.6), (-3.3, 3.2), .030)
    P = fil([(-3.0, -3.0), (5.5, -3.0), (5.5, 2.2), (4.6, 2.9), (-2.2, 2.9), (-3.0, 2.2)], .3)
    v.add(v.plate(P, .36, r=.12, y=3.86))
    v.cut(full(v, np.minimum(.06 - np.abs(v.side(P)[:, None, :] - .42), v.Y - 4.13)), .03)
    for i in range(2):
        v.cut(v.rody(-.6 + i * 3.7, .1, .75, 3.95, 9), .10)
    m = v.mesh()
    h = join([turned([(x, 0), (x, .42), (x + 1.5, .42), (x + 1.5, 0)], (0, 4.0, 2.98), 'x', 20) for x in (-2.4, 3.4)])           # two dead knuckles of a hinge
    return m, h


def chain():
    """Right round the breech, over the lid."""
    x = 1.25
    a = np.linspace(0, 2 * math.pi, 200, endpoint=False)
    hw, z0, z1, r = HW + .62, Z0 - .30, LAND + .36, 1.5
    P = []
    for t in a:                                                                                    # a round-cornered box, walked by angle
        d = np.array((math.sin(t), math.cos(t)))
        lo, hi = 0.0, 12.0
        for _ in range(40):
            m = (lo + hi) / 2
            y, z = d[0] * m + .22, d[1] * m
            q = np.array((abs(y - .22) - hw + r, abs(z - (z0 + z1) / 2) - (z1 - z0) / 2 + r))
            s = r - math.hypot(*np.maximum(q, 0)) - min(max(q), 0)
            lo, hi = (m, hi) if s > 0 else (lo, m)
        P.append((x + .35 * math.sin(2 * t + .6), d[0] * lo + .22, d[1] * lo))
    P.append(P[0])
    c = B.chain(P, link=.92, wire=.17)
    q = [B.at(B.at(B.screw(.55, 'hex', 20), mirror=True), (x + .3, 4.92, -.6)), turned([(0, 0), (0, .75), (.16, .75), (.16, 0)], (0, 0, 0), 'x', 28)]
    w = q[1]
    W = np.c_[w[0][:, 1] + x + .3, w[0][:, 0] + 4.62, w[0][:, 2] - .6].astype(np.float32)
    return c, join([q[0], (W, w[1][:, ::-1], w[2])])


def cradle():
    """What the drum's axle runs in: an arm behind it and an arm ahead, out from the body to the lower right."""
    v = vol((5.4, 22.4), (-7.2, 1.6), (-7.2, 1.6), .040)
    c = lambda x, w: v.meet(full(v, np.maximum(1.62 - np.hypot(v.Y - np.float32(AX[0]), v.Z - np.float32(AX[1])), v.capsule((x, AX[0], AX[1]), (x, -1.2, -1.2), 1.25))), full(v, w - np.abs(v.X - np.float32(x))), .14)
    v.add(c(6.35, .62)), v.add(c(20.95, .62))
    v.cut(v.rodx(AX[0], AX[1], .55, -99, 99), .05)
    for x in (6.35, 20.95):
        v.cut(v.rodx(AX[0] * .48, AX[1] * .48, .50, x - 1, x + 1), .08)
    v.cut(v.rodx(0, 0, RR + .16, -99, 99))
    return v.mesh()


def axle():
    y, z = AX
    return join([turned([(5.45, 0), (5.45, .40), (5.55, .50), (21.75, .50), (21.85, .40), (21.85, 0)], (0, y, z), 'x', 28)] +
                [turned([(x, 0), (x, .86), (x + .4, .86), (x + .4, 0)], (0, y, z), 'x', 6) for x in (5.30, 21.60)])


LOWER = [(BACK + 1.0, -3.4), (6.0, -3.4), (6.0, -5.2), (5.2, -5.9), (-8.6, -5.9), (-11.0, -5.3), (BACK + 1.0, -4.5)]


def lower():
    v = vol((BACK + .8, 6.3), (-2.9, 2.9), (-6.2, -3.0), .034)
    s_, h, d = fat(v, fil(LOWER, (.1, .1, .5, .6, 1.2, 1.0, .5)), 2.55, .9, .14, low=.80)
    v.add(s_)
    v.cut(full(v, rounded(v, HW - .02, Z0, LAND, RC)))
    skin = np.abs(v.Y) - h[:, None, :]
    f = np.abs((v.x[:, None] / .95 + .5) % 1 - .5) * .95
    m = np.minimum(np.minimum(.24 - f, d - .42), np.minimum(v.x[:, None] + 10.4, 4.4 - v.x[:, None])).astype(np.float32)
    v.cut(full(v, np.minimum(m[:, None, :], skin + .20)), .06)
    return v.mesh()


DZ = -.15
GRIP = [(a, b + DZ) for a, b in [(-1.8, -5.5), (-2.15, -7.0), (-3.4, -9.6), (-4.7, -12.6), (-5.35, -14.2), (-6.2, -14.8), (-9.9, -13.8), (-10.3, -12.9), (-9.3, -10.2), (-7.95, -7.6), (-7.2, -6.4), (-7.3, -5.5)]]
GA = np.array([-3.55, -8.9]) / np.hypot(3.55, 8.9)


def grip():
    """Black, with the set's round holes sunk in rows down each side for a wet hand."""
    v = vol((-10.7, -1.4), (-2.1, 2.1), (-15.3, -5.5), .030)
    s_, h, d = fat(v, fil(GRIP, (.05, .8, 2, 2, .5, .7, .7, .6, 2, 1.2, .5, .05)), 1.86, 1.6, .16, low=.42)
    v.add(s_)
    X, Z = v.x[:, None], v.z[None, :]
    al, ac = (X + 4.6) * GA[0] + (Z + 5.8) * GA[1], (X + 4.6) * -GA[1] + (Z + 5.8) * GA[0]
    skin = np.abs(v.Y) - h[:, None, :]
    p = 1.02
    row = np.round(al / p)
    q = np.hypot(al - row * p, ((ac / p + .5 * (row % 2) + .5) % 1 - .5) * p)
    m = np.minimum(np.minimum(.30 - q, d - .62), np.minimum(al - .9, 7.9 - al)).astype(np.float32)
    v.cut(full(v, np.minimum(m[:, None, :], skin + .17)), .07)
    v.cut(full(v, np.minimum(.05 - np.abs(d - .40)[:, None, :], skin + .07)), .02)
    return v.mesh()


def guard():
    v = vol((-3.3, 6.0), (-1.0, 1.0), (-10.3, -5.4), .024)
    L = spline([(-2.6, -7.3), (-1.6, -8.6), (.3, -9.5), (2.6, -9.4), (4.3, -8.3), (4.9, -6.9), (5.1, -5.6)], 12)
    v.add(v.plate(L, .84, r=.14, width=np.interp(np.linspace(0, 1, len(L)), [0, .3, .8, 1], [.58, .50, .52, .74])))
    return v.mesh()


def trigger():
    v = vol((-2.4, 1.5), (-.6, .6), (-9.3, -5.4), .017)
    p = spline([(-.75, -5.7), (-1.05, -6.7), (-1.02, -7.6), (-.55, -8.4), (.25, -8.9)], 12)
    v.add(v.plate(p, .44, r=.12, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.92, .64, .34])))
    for y in (-.18, 0, .18):
        v.cut(v.plate(p + (.31, 0), .032, r=0, y=y, width=.12), .015)
    return v.mesh()


def screws():
    out = [B.both(B.screw(.42, 'hex', a), (x, -3.68, z)) for x, z, a in ((BACK + 1.6, 2.2, 10), (BACK + 1.6, -2.9, 30), (-5.9, 2.2, 5))]
    out += [B.both(B.screw(.40, 'slot', a), (x, -2.52, z)) for x, z, a in ((-11.6, -4.65, 20), (5.2, -4.8, 70))]
    out += [B.both(B.screw(.36, 'slot', 60), (-5.2, -1.74, -6.6))]
    out += [B.at(B.at(B.screw(.42, 'hex', a), (x, -3.68, z)), mirror=True) for x, z, a in ((7.0, 2.4, 0), (19.6, 2.4, 40), (19.6, -2.6, 12))]
    return join(out)


# ---------------------------------------------------------------- what it eats
def drum():
    """A steel cage: a plate behind, a plate ahead, twelve arches between them that the rockets lie in, a holed hub. Its rim is open where each rocket goes: he passed it so."""
    x0, x1 = DX
    y0, z0 = AX
    v = vol((x0 - .1, x1 + .1), (y0 - DO, y0 + DO), (z0 - DO, z0 + DO), .046)
    r, a = np.hypot(v.Y - np.float32(y0), v.Z - np.float32(z0)), np.arctan2(v.Y - np.float32(y0), v.Z - np.float32(z0))
    for p, q in ((x0, x0 + 1.05), (x1 - 1.25, x1), ((x0 + x1) / 2 - .1, (x0 + x1) / 2 + .7)):
        v.add(v.meet(full(v, np.float32(DO - .12) - r), full(v, np.minimum(v.X - np.float32(p), np.float32(q) - v.X)), .16))
    v.add(full(v, np.minimum(np.minimum(3.9 - r, v.X - np.float32(x0 + .2)), np.float32(x1 - .2) - v.X)))
    for k in range(N):                                                                                # staves
        t = math.radians(45 + 360 * (k + .5) / N)
        v.add(v.capsule((x0 + .4, y0 + (DO - 1.05) * math.sin(t), z0 + (DO - 1.05) * math.cos(t)), (x1 - .4, y0 + (DO - 1.05) * math.sin(t), z0 + (DO - 1.05) * math.cos(t)), .62), .22)
    for k in range(N):
        y, z = seat(k)
        v.cut(v.rodx(y, z, RR + .07, -99, 99), .07)
    v.cut(v.rodx(y0, z0, .56, -99, 99), .05)
    for k in range(6):
        t = math.radians(45 + 60 * k + 15)
        v.cut(v.rodx(y0 + 2.35 * math.sin(t), z0 + 2.35 * math.cos(t), .72, -99, 99), .12)
    v.cut(full(v, np.minimum(.07 - np.abs(r - 3.62), np.float32(x0 + .10) - v.X)), .02)
    return v.mesh()


def rocket(y, z, x=None):
    """(its dark body, its bright rings, its red band, its nozzle), its back at the drum's back."""
    x = DX[0] + .12 if x is None else x
    b = turned([(x + .55, 0), (x + .55, RR - .28), (x + .05, RR - .12), (x, RR), (x + .5, RR), (x + .55, RR - .09), (x + .95, RR - .09), (x + 1.0, RR), (x + 9.0, RR), (x + 9.05, RR - .10), (x + 9.25, RR - .10), (x + 9.3, RR), (x + 9.9, RR - .02), (x + 11.1, RR * .72), (x + 11.9, RR * .44),
                (x + 12.2, RR * .30), (x + RL, .20), (x + RL, 0)], (0, y, z), 'x', 40)
    g = join([turned([(x + q, RR - .2), (x + q, RR + .035), (x + q + w, RR + .035), (x + q + w, RR - .2)], (0, y, z), 'x', 40) for q, w in ((2.5, .34), (7.8, .34))])
    d = turned([(x + 4.6, RR - .2), (x + 4.6, RR + .03), (x + 6.2, RR + .03), (x + 6.2, RR - .2)], (0, y, z), 'x', 40)
    n = turned([(x + .62, 0), (x + .62, .42), (x + .10, .78), (x + .06, .92), (x + .30, .95), (x + .58, .95)], (0, y, z), 'x', 32)
    return b, g, d, n


def body():
    ld, hg = lid()
    c, cb = chain()
    out = dict(breech=breech(), nose=nose(), dial=counters.dial(COUNTER, ROUGH[0]), rods=rods(), clips=clips(), lid=ld, hinge=hg, chain=c, chainbolt=cb, cradle=cradle(), axle=axle(), lower=lower(), grip=grip(), guard=guard(), trigger=trigger(), screws=screws(), drum=drum())
    for k in range(1, N + 1):
        out['rocket%d' % k], out['bright%d' % k], out['band%d' % k], out['nozzle%d' % k] = rocket(*seat(k - 1))
    return out


# ================================================================ barrels
def plug(v):
    v.add(v.rodx(0, 0, J_['PLUG'], J - J_['PLUG_L'], J + .6, .14))
    line_round(v, J - .6, J_['PLUG'], .07, .12)
    v.cut(v.rodx(0, 0, RR + .16, -99, 99), .08)


def bore_(v, x0, M, r=RR + .16):
    """A little way in it stops being seen: six grooves, and dark."""
    for k in range(8):
        a = 2 * math.pi * k / 8
        v.cut(v.capsule((x0, r * math.cos(a), r * math.sin(a)), (M, r * math.cos(a + .8), r * math.sin(a + .8)), .17), .02)


def barrel():
    """Its own: nine rings, each wider than the one before, and the bell; a U in its rim to aim through."""
    M = MUZZLE
    v = vol((J - 1.8, M - 9.6), (-5.4, 5.4), (-5.4, 5.4), .044)
    n, p = 9, 2.55
    prof = [(J, 3.55)]
    for i in range(n):
        x, r = J + 1.0 + i * p, 3.80 + i * .135
        prof += [(x - .06, 2.62 + i * .16), (x, r), (x + 1.02, r + .02), (x + 1.10, 2.72 + i * .16)] if i else [(x, 3.60), (x + .02, r), (x + 1.02, r), (x + 1.10, 2.72)]
    prof += [(J + 1.0 + n * p, 3.95), (M - 9.7, 3.95)]
    v.add(lathe(v, prof, .10))
    plug(v), bore_(v, J + 4, M - 9)
    b = vol((M - 13.4, M + .1), (-6.9, 6.9), (-6.9, 7.3), .046)
    out_ = lambda x: np.interp(x, [M - 13.2, M - 12.9, M - 11.9, M - 11.6, M - 10.2, M - 7.5, M - 4.6, M - 1.9, M - 1.7, M - .3, M], [4.75, 4.95, 4.95, 4.25, 4.15, 4.55, 5.35, 6.28, 6.55, 6.55, 6.30])
    b.add(b.rodx(0, 0, lambda x: out_(x), M - 13.2, M, .12))
    b.cut(b.rodx(0, 0, lambda x: np.interp(x, [M - 13, M - 8.5, M - 6.5, M - 2.4, M - .6, M + 1], [RR + .16, RR + .16, 2.55, 5.05, 5.90, 6.05]), -99, 99), .06)
    for k in range(12):                                                                                # flutes down the outside of the bell, and a hole at the foot of each
        a = 2 * math.pi * (k + .5) / 12
        s_, c_ = math.sin(a), math.cos(a)
        b.cut(b.capsule((M - 8.4, 5.05 * s_, 5.05 * c_), (M - 3.4, 6.45 * s_, 6.45 * c_), .52), .10)
        b.cut(b.capsule((M - 9.7, 3.0 * s_, 3.0 * c_), (M - 9.7, 9 * s_, 9 * c_), .42), .08)
    b.add(b.box((M - 3.3, M - .35), (-1.35, 1.35), (5.2, 6.95), .20), .20)                                # the U
    b.cut(b.rodx(0, 0, lambda x: np.interp(x, [M - 13, M - 8.5, M - 6.5, M - 2.4, M - .6, M + 1], [RR + .16, RR + .16, 2.55, 5.05, 5.90, 6.05]), -99, 99))
    b.cut(full(b, np.maximum(.72 - np.hypot(b.Y, b.Z - np.float32(EYE + .1)), np.minimum(.72 - np.abs(b.Y), b.Z - np.float32(EYE + .1)))), .08)
    bore_(b, M - 13.4, M - 8)
    return dict(ribs=v.mesh(), bell=b.mesh())


def frontpost(x, foot):
    v = vol((x - 1.6, x + 1.6), (-1.1, 1.1), (foot - .6, EYE + .6), .024)
    v.add(v.plate(fil([(x - 1.4, foot - .5), (x + 1.4, foot - .5), (x + .5, EYE - .5), (x - .3, EYE - .5)], (.05, .05, .3, .2)), .70, r=.10))
    v.add(v.box((x - .1, x + .35), (-.16, .16), (EYE - .8, EYE), .05))
    for s in both:
        v.add(v.plate(fil([(x - .4, EYE - .8), (x + .5, EYE - .8), (x + .35, EYE + .4), (x - .1, EYE + .4)], .12), .13, r=.04, y=s * .56), .04)
    return v


def barrel_long():
    """A plain long tube in a holed jacket: it carries further, and looks it."""
    M = MUZZLE + 9
    v = vol((J - 1.8, M + .1), (-4.1, 4.1), (-4.1, 4.1), .048)
    v.add(lathe(v, [(J, 3.55), (J + 1.6, 3.55), (J + 1.8, 3.30), (M - 6.6, 3.30), (M - 6.4, 3.75), (M - 4.9, 3.75), (M - 4.7, 3.20), (M - .9, 3.20), (M - .7, 3.62), (M, 3.50)], .08))
    v.cut(full(v, v.meet(full(v, np.minimum(3.0 - np.hypot(v.Y, v.Z), np.hypot(v.Y, v.Z) - 2.35)), full(v, np.minimum(v.X - np.float32(J + 2.4), np.float32(M - 7.2) - v.X)), .05)))
    for i in range(9):
        for k in range(8):
            hole(v, J + 4.6 + i * 3.05, 45 * k + 22.5 * (i % 2), .92, 2.7, .11)
    plug(v), bore_(v, M - 8, M)
    v.cut(v.rodx(0, 0, lambda x: RR + .16 + .8 * ss(M - 1.0, M, x), M - 1.1, 99), .05)
    for q in (M - 6.0, M - 5.3):
        line_round(v, q, 3.75, .08, .12)
    p = frontpost(M - 5.65, 3.7)
    return dict(tube=v.mesh(), post=p.mesh())


def barrel_short():
    """Cut back to a fist: a square block of a brake with holes out of both sides."""
    M = J + 17.0
    v = vol((J - 1.8, J + 6.0), (-4.1, 4.1), (-4.1, 4.1), .042)
    v.add(lathe(v, [(J, 3.55), (J + 1.0, 3.55), (J + 1.15, 2.75), (J + 5.9, 2.75)], .08))
    plug(v)
    b = vol((J + 4.2, M + .1), (-5.0, 5.0), (-4.2, 4.3), .046)
    b.add(b.meet(full(b, rounded(b, 4.6, -3.9, 3.9, 1.1)[0:1] * np.ones((len(b.x), 1, 1), np.float32)), full(b, np.minimum(b.X - np.float32(J + 4.4), np.float32(M) - b.X)), .45))
    b.cut(b.rodx(0, 0, RR + .16, -99, 99), .06)
    for i in range(3):
        b.cut(b.rody(J + 7.2 + i * 3.35, 0, 1.28, -99, 99), .18)
        for s in both:
            b.cut(full(b, np.minimum(np.minimum(.11 - np.abs(np.abs(b.Z) - 2.75), 1.1 - np.abs(b.X - np.float32(J + 7.2 + i * 3.35))), np.abs(b.Y) - 4.45)), .04)
            break
    b.cut(b.rodx(0, 0, lambda x: RR + .16 + 1.5 * ss(M - 2.4, M, x), M - 2.5, 99), .06)
    p = frontpost(M - 2.2, 4.2)
    return dict(tube=v.mesh(), brake=b.mesh(), post=p.mesh())


# ================================================================ front ends
def band(v, extra=0):
    w = J_['BAND'] / 2
    v.add(lathe(v, [(FX - w, 4.55), (FX - w + .2, 4.80), (FX + w - .2, 4.80), (FX + w, 4.55)], .07))
    for s in both:
        line_round(v, FX + s * (w - .55), 4.80, .07, .10)


def clampbolts(a=180):
    out = []
    for s in both:
        q = B.at(B.screw(.42, 'hex', 15), (FX + s * 1.25, -5.42, 0))
        out.append(q)
    return join(out)


def clamp(v):
    v.add(v.box((FX - 2.1, FX + 2.1), (-5.35, -3.9), (-1.0, 1.0), .15), .2), v.cut(v.box((-99, 99), (-99, -4.3), (-.08, .08), 0), .03)


def front():
    """The drawing's: a grip out to the left with a grey bar over the knuckles."""
    v = vol((FX - 2.6, FX + 2.6), (-5.6, 15.0), (-5.0, 5.0), .044)
    band(v), clamp(v)
    v.add(v.rody(FX, 0, 1.75, 4.0, 6.0, .3), .35)
    v.add(v.rody(FX, 0, 1.45, 5.0, 14.6, .2))
    v.add(v.rody(FX, 0, 1.95, 13.6, 14.7, .22), .10)
    for i in range(7):
        y = 6.9 + i * .98
        v.cut(full(v, np.minimum(.15 - np.abs(v.Y - np.float32(y)), np.hypot(v.X - np.float32(FX), v.Z) - 1.28)), .06)
    v.cut(v.rodx(0, 0, J_['IN'], -99, 99))
    g = vol((FX - 3.4, FX + 3.4), (4.3, 15.4), (2.2, 5.4), .036)                                         # the bar
    P = [(5.0, 3.05), (6.4, 4.10), (13.4, 4.10), (14.6, 3.2)]
    for a, b in zip(P, P[1:]):
        g.add(g.meet(full(g, g.capsule((FX, *a), (FX, *b), .52)[len(g.x) // 2:len(g.x) // 2 + 1] * np.ones((len(g.x), 1, 1), np.float32)), full(g, 1.35 - np.abs(g.X - np.float32(FX))), .18), .1)
    for i in range(3):
        g.cut(full(g, np.minimum(.46 - np.hypot(g.X - np.float32(FX), g.Y - np.float32(8.0 + i * 1.95)), 9)), .08)
    k = vol((FX - 1.4, FX + 1.4), (13.8, 15.4), (-1.0, 4.2), .036)
    k.add(k.box((FX - .85, FX + .85), (14.2, 14.95), (-.9, 3.9), .18))
    return dict(yoke=v.mesh(), knuckle=g.mesh(), strut=k.mesh(), bandbolts=clampbolts())


def front_down():
    """A walnut handle straight down under the nose."""
    v = vol((FX - 2.6, FX + 2.6), (-5.6, 5.0), (-7.4, 5.0), .042)
    band(v), clamp(v)
    v.add(v.box((FX - 1.9, FX + 1.9), (-1.6, 1.6), (-6.4, -4.2), .2), .3), v.cut(v.rodx(0, 0, J_['IN'], -99, 99))
    w = vol((FX - 2.6, FX + 2.4), (-1.9, 1.9), (-17.2, -6.0), .032)
    c = np.float32(FX) + (w.Z + 6.2) * .06
    prof = np.interp(w.z, [-17, -16.2, -14.4, -12.0, -9.4, -7.4, -6.3], [1.20, 1.72, 1.66, 1.45, 1.62, 1.42, 1.62]).astype(np.float32)[None, None, :]
    r = np.hypot((w.X - c) * .92, w.Y)
    w.add(w.meet(full(w, prof - r), full(w, np.minimum(w.Z + 17.0, -6.35 - w.Z)), .3))
    for z in np.arange(-15.2, -8.0, 1.05):
        w.cut(full(w, np.minimum(.14 - np.abs(w.Z - np.float32(z)), r - (prof - .14))), .06)
    return dict(yoke=v.mesh(), wood=w.mesh(), bandbolts=clampbolts())


def front_loop():
    """A stirrup of steel all the way round, to take hold of anywhere."""
    v = vol((FX - 2.6, FX + 2.6), (-5.6, 5.0), (-5.0, 5.0), .042)
    band(v), clamp(v)
    for a in (75, 180 - 15, 255 - 180):
        break
    v.cut(v.rodx(0, 0, J_['IN'], -99, 99))
    t = np.radians(np.linspace(48, 190, 60))
    R_ = 9.3
    P = np.c_[np.full(60, FX), R_ * np.sin(t), R_ * np.cos(t)]
    q = [B.tube(P, .95, 20)]
    for a in (48, 119, 190):
        a = math.radians(a)
        q.append(B.tube([(FX, 4.5 * math.sin(a), 4.5 * math.cos(a)), (FX, 9.3 * math.sin(a), 9.3 * math.cos(a))], .72, 18))
    k = []
    for a in np.radians(np.r_[np.linspace(60, 106, 9), np.linspace(132, 176, 9)]):                       # leather round it, wound
        s, c = math.sin(a), math.cos(a)
        b = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        k.append(B.tube(np.c_[FX + 1.08 * np.cos(b), (R_ + 1.08 * np.sin(b)) * s + .25 * np.cos(b) * c, (R_ + 1.08 * np.sin(b)) * c - .25 * np.cos(b) * s], .36, 10, close=True))
    return dict(yoke=v.mesh(), hoop=join(q), wrap=join(k), bandbolts=clampbolts())


# ================================================================ what stands behind it
def capplate(v, x):
    v.add(v.rodx(0, 0, J_['CAP'], x, BACK, .14)), line_round(v, BACK - .45, J_['CAP'], .08, .12)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        v.add(full(v, np.minimum(.26 - np.hypot(v.Y - np.float32(2.36 * math.sin(a)), v.Z - np.float32(2.36 * math.cos(a))), np.minimum(np.float32(BACK + .6) - v.X, v.X - np.float32(BACK - .8)))))
    v.cut(v.rodx(0, 0, .92, BACK - .3, 99), .05)


def stock():
    """The hook of LAWNA0: it goes up and over the shoulder, and is red leather inside."""
    v = vol((-33.6, BACK + .65), (-3.6, 3.6), (-7.2, 9.4), .050)
    capplate(v, BACK - 1.6)
    q = np.array(spline([(BACK - .9, 0, -.6), (BACK - 4.0, 0, -.9), (BACK - 6.6, 0, .8), (BACK - 8.2, 0, 4.2), (BACK - 11.6, 0, 6.9), (BACK - 15.6, 0, 6.3), (BACK - 17.8, 0, 3.6), (BACK - 18.5, 0, 1.6)], 10))
    w = np.interp(np.linspace(0, 1, len(q)), [0, .15, .4, .8, 1], [2.5, 1.9, 1.55, 1.25, .75])
    d = v.side(q[:, [0, 2]], width=w * 2)
    v.add(v.plate(d, np.interp(v.x, [-33, -27, -18, BACK]).astype(np.float32) if False else np.interp(v.x, [-33, -27, -19, BACK - 1], [1.35, 1.75, 1.55, 2.2]).astype(np.float32)[:, None] * np.ones((1, len(v.z)), np.float32), r=.45), .25)
    for f, r in ((.30, .62), (.42, .70), (.54, .70), (.66, .62), (.78, .52)):                              # holes along it
        p = q[int(f * (len(q) - 1))]
        v.cut(v.rody(p[0], p[2], r, -9, 9), .12)
    s = q[int(.36 * len(q)):]
    t = np.gradient(s[:, [0, 2]], axis=0)
    n = np.c_[t[:, 1], -t[:, 0]] / np.linalg.norm(t, axis=1)[:, None]                                      # toward the shoulder
    n = np.where((n[:, 1] > 0)[:, None], -n, n)
    ws = w[int(.36 * len(q)):]
    g = s[:, [0, 2]] + n * (ws + .45)[:, None]
    p = vol((-33.8, -18.5), (-3.2, 3.2), (-3.6, 7.0), .046)
    p.add(p.plate(g, 2.35, r=.42, width=1.35))
    for i in range(2, len(g) - 2, 5):
        a = g[i]
        k = t[i] / np.linalg.norm(t[i])
        p.cut(full(p, np.minimum(.07 - np.abs((p.X - np.float32(a[0])) * np.float32(k[0]) + (p.Z - np.float32(a[1])) * np.float32(k[1])), 1.6 - np.hypot(p.X - np.float32(a[0]), p.Z - np.float32(a[1])))), .10)
    return dict(hook=v.mesh(), pad=p.mesh(), capbolts=join([B.both(B.screw(.40, 'hex', 20), (BACK - 1.0, -3.32, 0))]))


def stock_cone():
    """A blast cone behind: ribbed, scorched, open."""
    v = vol((BACK - 13.5, BACK + .65), (-5.4, 5.4), (-5.4, 5.4), .046)
    capplate(v, BACK - 2.0)
    v.add(lathe(v, [(BACK - 13.4, 5.05), (BACK - 13.1, 5.25), (BACK - 12.2, 5.25), (BACK - 12.0, 4.80), (BACK - 5.0, 2.45), (BACK - 1.6, 2.45)], .12))
    v.cut(v.rodx(0, 0, lambda x: np.interp(x, [BACK - 13.5, BACK - 5.4, BACK - 4.8], [4.75, 1.90, 1.55]), -99, BACK - 3.0), .08)
    for i in range(4):
        x = BACK - 10.6 + i * 1.75
        v.add(v.meet(full(v, np.interp(v.x, [BACK - 12, BACK - 5], [5.15, 2.9]).astype(np.float32)[:, None, None] - np.hypot(v.Y, v.Z)), full(v, .26 - np.abs(v.X - np.float32(x))), .08), .08)
    v.cut(v.rodx(0, 0, lambda x: np.interp(x, [BACK - 13.5, BACK - 5.4, BACK - 4.8], [4.75, 1.90, 1.55]), -99, BACK - 3.0))
    return dict(cone=v.mesh(), capbolts=join([B.both(B.screw(.40, 'hex', 20), (BACK - 1.1, -3.32, 0))]))


def stock_none():
    v = vol((BACK - 3.6, BACK + .65), (-3.6, 3.6), (-3.6, 3.6), .036)
    capplate(v, BACK - 1.4)
    v.add(lathe(v, [(BACK - 2.5, 1.4), (BACK - 2.2, 2.6), (BACK - 1.2, 3.2)], .3), .2)
    for k in range(5):
        a = math.radians(72 * k)
        v.cut(full(v, np.minimum(.46 - np.hypot(v.Y - np.float32(1.85 * math.sin(a)), v.Z - np.float32(1.85 * math.cos(a))), np.float32(BACK - 1.0) - v.X)), .10)
    a = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    r = B.tube(np.c_[BACK - 3.0 - .1 * np.cos(a), 1.35 * np.sin(a), -1.1 + 1.45 * np.cos(a)], .24, 14, close=True)
    k = vol((BACK - 3.7, BACK - 2.0), (-.9, .9), (-.9, .9), .026)
    k.add(k.rody(BACK - 2.95, .1, .66, -.55, .55, .1)), k.add(k.box((BACK - 2.95, BACK - 2.1), (-.55, .55), (-.55, .75), .1)), k.cut(k.rody(BACK - 3.0, .1, .33, -9, 9), .05)
    return dict(cap=v.mesh(), eyelet=k.mesh(), loop=r)


# ================================================================ sights
def sole(v, tall=.50):
    v.add(v.box((T0 - J_['FOOT_L'] / 2, T0 + J_['FOOT_L'] / 2), (-J_['FOOT_W'], J_['FOOT_W']), (LAND, LAND + tall), .08))


def feet():
    return join([B.both(B.screw(.24, 'hex', 30 * i), (T0 + a, -1.16, LAND + .26)) for i, a in enumerate((-1.85, 1.85))])


def sight():
    """Its own: a square notch to aim with, and the seeker beside it, a black tube with a red glass in front."""
    v = vol((T0 - 2.5, T0 + 2.5), (-3.2, 1.5), (LAND - .05, EYE + .9), .030)
    sole(v)
    v.add(v.plate(fil([(T0 - 2.0, LAND + .3), (T0 + 1.6, LAND + .3), (T0 - .3, EYE + .35), (T0 - 1.5, EYE + .35)], (.1, .1, .4, .25)), 1.0, r=.12), .08)
    v.cut(v.box((-99, 99), (-.44, .44), (EYE - .35, 99), .08), .05)
    v.add(v.box((T0 - 1.6, T0 + 1.6), (-3.0, -.8), (LAND + .15, LAND + 1.35), .2), .2)
    cy, cz = -3.75, 5.10
    t = vol((T0 - 6.3, T0 + 8.2), (cy - 2.35, cy + 2.35), (cz - 2.35, cz + 2.35), .034)
    X0 = T0
    r = np.hypot(t.Y - np.float32(cy), t.Z - np.float32(cz))
    prof = np.interp(t.x, [X0 - 6.1, X0 - 5.8, X0 - 4.4, X0 - 4.1, X0 + 3.0, X0 + 4.4, X0 + 7.3, X0 + 7.6, X0 + 8.0], [1.80, 2.0, 2.0, 1.70, 1.70, 2.10, 2.10, 2.22, 2.10]).astype(np.float32)[:, None, None]
    t.add(t.meet(full(t, prof - r), full(t, np.minimum(t.X - np.float32(X0 - 6.1), np.float32(X0 + 8.0) - t.X)), .10))
    for x in (X0 - 1.2, X0 + 1.2):
        t.add(t.meet(full(t, 1.98 - r), full(t, .42 - np.abs(t.X - np.float32(x))), .08), .06)
    t.cut(full(t, np.minimum(1.50 - r, np.float32(X0 - 4.6) - t.X)), .08), t.cut(full(t, np.minimum(1.78 - r, t.X - np.float32(X0 + 5.6))), .08)
    for i in range(4):
        t.cut(full(t, np.minimum(.12 - np.abs(t.X - np.float32(X0 + 4.9 + i * .55)), r - 2.0)), .05)
    g = join([turned([(T0 + 5.55, 0), (T0 + 5.55, 1.76), (T0 + 5.75, 1.72), (T0 + 6.1, 1.2), (T0 + 6.28, .6), (T0 + 6.33, 0)], (0, cy, cz), 'x', 40)])
    e = turned([(T0 - 4.68, 0), (T0 - 4.62, .8), (T0 - 4.55, 1.48), (T0 - 4.45, 1.48), (T0 - 4.45, 0)], (0, cy, cz), 'x', 40)
    return dict(base=v.mesh(), seeker=t.mesh(), redglass=g, eyeglass=e, tscrews=feet())


def sight_ghost():
    v = vol((T0 - 2.5, T0 + 2.5), (-2.0, 2.0), (LAND - .05, EYE + 1.75), .028)
    sole(v)
    v.add(v.plate(fil([(T0 - 1.9, LAND + .3), (T0 + 1.9, LAND + .3), (T0 + .5, EYE - 1.2), (T0 - .5, EYE - 1.2)], .15), .95, r=.12), .12)
    r = np.hypot(v.Y, v.Z - np.float32(EYE))
    v.add(v.meet(full(v, np.minimum(1.60 - r, r - 1.12)), full(v, .46 - np.abs(v.X - np.float32(T0))), .14), .10)
    return dict(base=v.mesh(), tscrews=feet())


def sight_dot():
    v = vol((T0 - 3.0, T0 + 3.4), (-2.0, 2.0), (LAND - .05, EYE + 1.95), .028)
    sole(v)
    for x in (T0 - 1.55, T0 + 1.55):
        v.add(v.box((x - .52, x + .52), (-1.05, 1.05), (LAND + .3, EYE - .9), .10), .08), v.add(v.rodx(0, EYE, 1.80, x - .45, x + .45, .10), .06)
    v.add(lathe(v, [(T0 - 2.7, 1.60), (T0 - 2.2, 1.66), (T0 - 2.15, 1.52), (T0 + 2.2, 1.52), (T0 + 2.5, 1.74), (T0 + 3.1, 1.74)], .07, EYE), .04)
    v.cut(v.rodx(0, EYE, 1.32, -99, 99), .05)
    v.add(full(v, np.minimum(np.minimum(.62 - np.hypot(v.X - np.float32(T0), v.Y), v.Z - np.float32(EYE + 1.35)), np.float32(EYE + 1.85) - v.Z)), .05)
    v.cut(full(v, np.minimum(np.minimum(.07 - np.abs(v.Y), .45 - np.abs(v.X - np.float32(T0))), v.Z - np.float32(EYE + 1.76))), .02)
    return dict(base=v.mesh(), tscrews=feet())


def pane():
    a, z, x = np.linspace(0, 2 * math.pi, 49)[:-1], EYE - LAND, .4
    disc = lambda r, x: (np.vstack([[(x, 0, z)], np.c_[np.full(48, x), r * np.cos(a), z + r * np.sin(a)]]).astype(np.float32), np.array([(0, i + 1, (i + 1) % 48 + 1) for i in range(48)]))
    return dict(glass=disc(1.31, x), cross=disc(.08, x - .03))


# ================================================================
_I = [1, 0, 0, 0, 1, 0, 0, 0, 1]
_to = lambda n, k: ['%s1' % n, _I, [0, seat(k - 1)[0] - seat(0)[0], seat(k - 1)[1] - seat(0)[1]]]
SAME = {'%s%d' % (n, k): _to(n, k) for n in ('rocket', 'bright', 'band', 'nozzle') for k in range(2, N + 1)}
HUNG = hangs.saturnv()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(breech=36000, nose=6500, dial=400, rods=700, clips=1800, lid=3500, hinge=300, chain=9000, chainbolt=400, cradle=4500, axle=500, lower=8000, grip=16000, guard=2000, trigger=1500, screws=2800, drum=26000,
            **{'rocket%d' % k: 520 for k in range(1, N + 1)}, **{'bright%d' % k: 200 for k in range(1, N + 1)}, **{'band%d' % k: 110 for k in range(1, N + 1)}, **{'nozzle%d' % k: 170 for k in range(1, N + 1)})
ALL = dict(
    body=(body, None, BODY, dict(rocket1=1.4, bright1=1.4, band1=1.4, nozzle1=1.4), SAME),
    barrel=(barrel, 'barrel', dict(ribs=14000, bell=15000), {}),
    barrel_long=(barrel_long, 'barrel', dict(tube=26000, post=1400), {}),
    barrel_short=(barrel_short, 'barrel', dict(tube=2500, brake=8000, post=1400), {}),
    front=(front, 'front', dict(yoke=12000, knuckle=2600, strut=400, bandbolts=700), {}),
    front_down=(front_down, 'front', dict(yoke=7000, wood=6000, bandbolts=700), {}),
    front_loop=(front_loop, 'front', dict(yoke=5500, hoop=3000, wrap=7200, bandbolts=700), {}),
    stock=(stock, 'stock', dict(hook=13000, pad=6500, capbolts=600), {}),
    stock_cone=(stock_cone, 'stock', dict(cone=12000, capbolts=600), {}),
    stock_none=(stock_none, 'stock', dict(cap=5000, eyelet=1200, loop=900), {}),
    sight=(sight, 'top', dict(base=5000, seeker=8000, redglass=400, eyeglass=250, tscrews=600), {}),
    sight_ghost=(sight_ghost, 'top', dict(base=6500, tscrews=600), {}),
    sight_dot=(sight_dot, 'top', dict(base=9000, tscrews=600), {}))
_b = '(np.hypot(y,z) < 1.9) & (x < %g)'
INSIDE = dict(body=dict(breech='(np.hypot(y,z) < 1.8) & (x < 7)', nose='np.hypot(y,z) < 1.8'), barrel=dict(ribs='np.hypot(y,z) < 1.9'), barrel_long=dict(tube='np.hypot(y,z) < 2.36'), barrel_short=dict(tube='np.hypot(y,z) < 1.9'))
PANES = dict(sight_dot=pane)
HID = ()
_c = (17.0, 0, -2.6)
CAMS = dict(all=((.30, 1, .30), (17.0, 0, -2.0), 118, 0, .46), hero=((.34, 1, .32), (17.0, 1.0, -2.4), 104, 0, .46), right=((-.36, -1, .34), (17.0, 0, -2.6), 108, 0, .46), eye=((-1, .26, .55), (10.0, 0, 0.0), 72, 0, .60), close=((-.45, 1, .40), (4.0, 0, 0), 46, 0, .56), port=((-.70, -1, .40), (8, -3, -3.0), 48, 0, .56), mouth=((1, .55, .28), (40, 0, 0), 62, 0, .56))
STAGE = 'dict(fstop=16,wall=95,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_short=('barrel_short', 'front_loop', 'stock_none', 'sight_dot'), whole_long=('barrel_long', 'front_down', 'stock_cone', 'sight_ghost'))

if __name__ == '__main__':
    sections.run(globals())
