"""Weapons of Saturn's Nova Rifle, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Its drawings: PLZGA0 (from behind: a tall faceted hood ahead, louvred across its front end and with two round horns to aim between; a spine up the middle with a sunk panel of lamps, two columns of four; two brown blocks with white faces
nearest him), PLZRB0 / PLZGC0 (from either side: the hood hangs over the body like a helmet's rim, five slats in its bevelled corner; bright blades of steel along the body; a flat cell with a green line of light goes in at its side),
PLASA0 (from the side: no stock, the grip at the very back, a red lamp over it, a box of a cell ahead of the guard, green lights along a silver barrel, a silver head with teeth). Sixty cells. 71 cm: it is drawn short and fat.
x = 0 at the trigger, z = 0 at the bore, y to its left, cm. Joints: ../tools/joints.py (RIFLE).

What is its own and why:
  hood       the drawing's helmet: it keeps the light of the coil off his eyes, and lets it out where he can see it, at the louvres.
  lamps      the ladder is there, either side of the figures: the cells left are read where Saturn drew lamps.
  coil       blue, behind this set's round holes: the one gun of the set whose fire is cold.
  clamp      a corner of the hood is cracked, and a carpenter's screw clamp has been left on it for good.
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
from joints import RIFLE as J_  # noqa: E402
from shapes import ROUGH, both, facets, fat, fil, full, hole, holes, knurl, lathe, line_round, octagon, plug, ss, vol  # noqa: E402

BACK, J = -9.2, 24.0
HW, Z0, LAND = 3.20, -3.40, 3.55
T0, EYE = -3.6, 7.10
HL = 27.0                                        # the hood, from the joint
AT = dict(barrel=(J, 0, 0), front=(J, 0, 0), stock=(BACK, 0, 0), top=(T0, 0, LAND))
COUNTER = dict(look='Number in the Gun', at=(9.0, 0, 5.20), size=1.75, says='60', face=((6.30, 4.32), (11.70, 6.08), 3.0), why='the sunk panel on its spine where Saturn drew the lamps: figures in the middle, the lamps either side of them')
SIX = dict(k=1.0, d=2, left=(2.4, 3.6), metal=((6.30, 4.32), (11.70, 6.08), 3.0), plate=(.8, 6.6, 3.8), side=(17.6, .3, 4.2, 1.7), tube=(1.0, 5.2, 3.45, .34), arc=(13.0, 1.0, 20))
MX = 11.6                                        # the cell's middle
NC = 10
BODY_ = octagon(HW, Z0, LAND, 1.15, 1.5)


# ================================================================ the body
def receiver():
    v = vol((BACK - .1, J + .1), (-3.5, 3.5), (-3.6, 6.7), .036)
    v.add(v.meet(facets(v, BODY_), full(v, np.minimum(v.X - np.float32(BACK), np.float32(J) - v.X)), .16))
    spine_ = v.plate(fil([(1.2, 3.0), (2.6, 3.9), (5.4, 4.0), (12.6, 6.28), (15.2, 6.28), (17.4, 5.0), (21.6, 4.6), (22.6, 3.0)], (.1, .3, .3, .4, .4, .5, .3, .1)), np.interp(v.z, [3, 4, 6.3], [2.75, 2.45, 2.05]).astype(np.float32)[None, :] * np.ones((len(v.x), 1), np.float32), r=.22)
    v.add(spine_, .12)
    counters.cut(v, COUNTER, rim=.20, up=.10, deep=1.2)
    d = np.array((5.40, 1.76)) / math.hypot(5.40, 1.76)                                              # beds for the lamps, either side of the glass
    for s in both:
        for i in range(4):
            x, z = 9.0 + d[0] * (-2.0 + i * 1.33), 5.2 + d[1] * (-2.0 + i * 1.33)
            v.cut(full(v, np.minimum(np.minimum(.28 - np.abs((v.X - np.float32(x)) * np.float32(d[0]) + (v.Z - np.float32(z)) * np.float32(d[1])), .34 - np.abs(v.Y - np.float32(s * 2.16))),
                                     (v.X - np.float32(x)) * np.float32(-d[1]) + (v.Z - np.float32(z)) * np.float32(d[0]) + .28)), .04)
    for i in range(5):                                                                               # slats down the far side of the spine
        x = 16.0 + i * 1.15
        v.cut(v.box((x, x + .5), (-1.4, 1.4), (4.45, 99), .08), .06)
    v.cut(v.box((2.4, 4.7), (-1.55, 1.55), (3.55, 99), .3), .08), v.add(v.box((2.95, 4.15), (-1.0, 1.0), (3.2, 3.86), .16), .05)     # the loop of a slot the drawing has behind the lamps
    v.add(v.box((T0 - 2.4, T0 + 2.4), (-1.35, 1.35), (LAND - .3, LAND), .05))
    for s in both:                                                                                   # a sunk bed for the blades
        e = v.side(fil([(-7.7, 1.75), (12.6, 1.75), (14.4, .2), (14.4, -1.2), (12.9, -2.35), (-6.0, -2.35), (-7.7, -.9)], .15))
        v.cut(full(v, np.minimum(e[:, None, :], s * v.Y - (HW - .16))), .05)
    # hollow ahead: the coil is in it, seen through the set's holes
    v.cut(v.rodx(0, 0, 2.52, 14.8, J - 1.4, .1))
    for s in both:
        for i in range(3):
            v.cut(v.rody(16.55 + i * 2.45, .55, .82, *sorted((s * 1.5, s * 9))), .11)
        for i in range(2):
            v.cut(v.rody(17.78 + i * 2.45, -1.35, .46, *sorted((s * 1.5, s * 9))), .08)
    # its two faces, finished
    v.cut(v.rodx(0, 0, J_['PLUG'] + .05, J - J_['PLUG_L'] - .08, 99), .06), v.cut(v.rodx(0, 0, .62, 20, 99), .04)
    v.cut(full(v, np.minimum(np.minimum(np.float32(2.10) - np.hypot(v.Y, v.Z), np.hypot(v.Y, v.Z) - np.float32(1.72)), v.X - np.float32(J - .14))), .03)
    v.cut(v.rodx(0, 0, 1.95, -99, BACK + .16), .04)
    v.cut(full(v, np.minimum(.10 - np.abs(np.hypot(v.Y, v.Z) - np.float32(1.25)), np.float32(BACK + .30) - v.X)), .03)
    v.add(v.rodx(0, 0, .62, BACK - .02, BACK + .5, .08), .05)
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.cut(full(v, np.minimum(.20 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.float32(BACK + .42) - v.X)), .03)
    return v.mesh()


def lamps():
    d = np.array((5.40, 1.76)) / math.hypot(5.40, 1.76)
    a = math.degrees(math.atan2(d[1], d[0]))
    out = []
    for s in both:
        for i in range(4):
            v = vol((-.27, .27), (-.33, .33), (-.22, .10), .022)
            v.add(v.box((-.24, .24), (-.30, .30), (-.2, .02), .07))
            x, z = 9.0 + d[0] * (-2.0 + i * 1.33), 5.2 + d[1] * (-2.0 + i * 1.33)
            out.append(B.at(B.at(v.mesh(), (0, 0, 0), (0, -a, 0)), (x + d[1] * .06, s * 2.16, z - d[0] * .06)))
    return join(out)


def blades():
    """The drawing's bright steel: a long blade each side, stepped, its edge ground."""
    v = vol((-7.9, 14.6), (2.6, 4.1), (-2.6, 2.0), .028)
    P = fil([(-7.55, 1.62), (4.6, 1.62), (5.6, .85), (8.2, .85), (9.2, 1.62), (12.5, 1.62), (14.25, .15), (14.25, -1.15), (12.85, -2.22), (2.2, -2.22), (.8, -1.2), (-3.2, -1.2), (-4.4, -2.22), (-5.95, -2.22), (-7.55, -.85)], .10)
    d = v.side(P)
    h = (.12 + .62 * np.clip(d / .55, 0, 1)).astype(np.float32)                                       # bevelled all round
    v.add(v.plate(d, h, r=.03, y=3.0))
    v.cut(full(v, np.minimum(.055 - np.abs(d - .95)[:, None, :], v.Y - 3.66)), .02)
    for x in (-6.2, 11.9):
        v.cut(v.rody(x, -.35, .52, -9, 9), .08)
    m = v.mesh()
    return join([m, B.at(m, mirror=True)])


def coil(x0, x1, r=2.0, pitch=.86, w=.30):
    """A tube with rings of light round it: (the dark tube, the rings)."""
    t = turned([(x0, 0), (x0, r - .42), (x1, r - .42), (x1, 0)], n=36)
    n = int((x1 - x0) / pitch)
    q = join([turned([(x0 + pitch * (i + .5) - w, r - .5), (x0 + pitch * (i + .5) - w * .7, r), (x0 + pitch * (i + .5) + w * .7, r), (x0 + pitch * (i + .5) + w, r - .5)], n=36) for i in range(n)])
    return t, q


LOWER = [(BACK + .1, -3.0), (16.8, -3.0), (17.8, -4.1), (17.0, -5.3), (6.0, -5.3), (4.8, -4.9), (-6.4, -4.9), (-8.2, -4.2), (BACK + .1, -3.6)]


def lower():
    v = vol((BACK, 18.0), (-2.9, 2.9), (-5.6, -2.6), .033)
    s_, h, d = fat(v, fil(LOWER, (.05, .05, .3, .5, .4, .5, .8, .5, .05)), 2.55, .7, .12, low=.80)
    v.add(s_)
    v.cut(full(v, facets(v, octagon(HW - .02, Z0, LAND, 1.15, 1.5))))
    for i in range(6):                                                                               # leaning ribs behind the cell
        for s in both:
            x = -5.4 + i * 1.5
            v.cut(v.capsule((x, s * 2.62, -4.55), (x + .5, s * 2.62, -3.75), .22), .06)
    v.cut(v.box((MX - 3.15, MX + 3.15), (-1.72, 1.72), (-99, -3.6), .2), .06)
    v.add(v.box((MX - 3.7, MX + 3.7), (-2.25, 2.25), (-5.45, -4.3), .2), .1), v.cut(v.box((MX - 3.15, MX + 3.15), (-1.72, 1.72), (-99, -3.6), .2), .08)
    return v.mesh()


DZ = .95
GRIP = [(a - .3, b + DZ) for a, b in [(-1.8, -5.6), (-2.15, -7.0), (-3.3, -9.6), (-4.3, -12.6), (-4.75, -14.4), (-5.6, -15.1), (-9.6, -14.6), (-10.2, -13.8), (-9.5, -10.8), (-8.4, -8.0), (-7.7, -6.6), (-7.8, -5.6)]]
GA = np.array([-2.9, -8.9]) / np.hypot(2.9, 8.9)


def grip():
    """Flat-sided and hard-edged like the rest of it; a panel of ribs that lean."""
    v = vol((-10.9, -1.7), (-2.0, 2.0), (-14.4, -4.5), .030)
    s_, h, d = fat(v, fil(GRIP, (.05, .5, .8, .8, .4, .5, .6, .5, .8, .6, .3, .05)), 1.78, .95, .10, low=.50, pw=1.4)
    v.add(s_)
    X, Z = v.x[:, None], v.z[None, :]
    al, ac = (X + 4.9) * GA[0] + (Z + 4.8) * GA[1], (X + 4.9) * -GA[1] + (Z + 4.8) * GA[0]
    f = np.abs((((al + .45 * ac) / .78) + .5) % 1 - .5) * .78
    skin = np.abs(v.Y) - h[:, None, :]
    m = np.minimum(np.minimum(.20 - f, d - .75), np.minimum(al - 1.0, 7.9 - al)).astype(np.float32)
    v.cut(full(v, np.minimum(m[:, None, :], skin + .17)), .06)
    v.cut(full(v, np.minimum(.05 - np.abs(d - .50)[:, None, :], skin + .07)), .02)
    return v.mesh()


def guard():
    v = vol((-3.6, 6.9), (-1.0, 1.0), (-9.7, -4.4), .024)
    L = np.array([(-2.9, -6.3), (-2.2, -8.2), (-.9, -8.95), (3.3, -8.95), (5.1, -7.2), (5.9, -4.7)])
    L = np.vstack([np.linspace(a, b, 12, endpoint=False) for a, b in zip(L, L[1:])] + [L[-1:]])
    v.add(v.plate(L, .74, r=.12, width=np.interp(np.linspace(0, 1, len(L)), [0, .3, .8, 1], [.56, .50, .54, .80])))
    return v.mesh()


def trigger():
    v = vol((-2.4, 1.5), (-.6, .6), (-8.8, -4.6), .017)
    p = spline([(-.75, -4.9), (-1.05, -5.9), (-1.02, -6.9), (-.55, -7.8), (.25, -8.4)], 12)
    v.add(v.plate(p, .40, r=.10, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.92, .62, .34])))
    v.cut(v.rody(-.92, -5.75, .20, -9, 9), .04)
    return v.mesh()


def tail():
    """The red lamp over his hand, in a brown block, one a side."""
    v = vol((BACK + .2, -5.6), (2.6, 3.9), (1.6, 3.6), .024)
    v.add(v.box((BACK + .5, -5.9), (2.3, 3.62), (1.85, 3.15), .22))
    v.cut(v.rody(-7.4, 2.5, .42, 3.45, 9), .06)
    m = v.mesh()
    q = turned([(0, 0), (0, .40), (.10, .37), (.20, .22), (.23, 0)], (0, 0, 0), 'x', 24)
    L = np.c_[q[0][:, 1] - 7.4, q[0][:, 0] + 3.42, q[0][:, 2] + 2.5].astype(np.float32)
    l = (L, q[1][:, ::-1], q[2])
    return join([m, B.at(m, mirror=True)]), join([l, B.at(l, mirror=True)])


def screws():
    out = [B.both(B.screw(.36, 'hex', a), (x, -3.62, -.35)) for x, a in ((-6.2, 10), (11.9, 35))]
    out += [B.both(B.screw(.34, 'hex', a), (x, -2.52, z)) for x, z, a in ((-7.0, -4.0, 0), (4.0, -4.2, 20), (17.0, -4.2, 40))]
    out += [B.both(B.screw(.34, 'slot', 60), (-5.7, -1.68, -5.7))]
    return join(out)


# ---------------------------------------------------------------- what it eats
def cell():
    """A flat black box with a slot down each side, and a line of green lights in the slot: ten, and each is six shots."""
    v = vol((MX - 3.4, MX + 3.4), (-2.0, 2.0), (-14.0, -3.5), .032)
    D = fil([(MX - 3.0, -3.65), (MX + 3.0, -3.65), (MX + 3.0, -11.9), (MX + 1.6, -13.6), (MX - 2.2, -13.6), (MX - 3.0, -12.8)], .12)
    d = v.side(D)
    v.add(v.plate(d, (1.18 + .44 * np.clip(d / .5, 0, 1)).astype(np.float32), r=.05))
    for s in both:
        v.cut(v.box((MX - .62, MX + .62), *[sorted((s * 1.12, s * 9))], (-12.9, -5.9), .18), .06)
        for x in (MX - 1.95, MX + 1.95):
            v.cut(v.box((x - .42, x + .42), *[sorted((s * 1.46, s * 9))], (-11.6, -6.3), .12), .05)
    v.cut(v.box((MX - 2.2, MX + 2.2), (-.5, .5), (-4.1, 99), .1), .04)
    v.cut(v.box((MX - 2.0, MX + 1.4), (-.9, .9), (-99, -13.35), .15), .05)
    return v.mesh()


def pip(k):
    v = vol((-.52, .52), (-1.40, 1.40), (-.27, .27), .024)
    for s in both:
        v.add(v.box((-.46, .46), sorted((s * .9, s * 1.32)), (-.22, .22), .09))
    return B.at(v.mesh(), (MX, 0, -12.42 + .665 * (k - 1)))


def contacts():
    return join([turned([(0, 0), (0, .3), (.4, .3), (.45, .2), (.45, 0)], (0, 0, 0), 'x', 20) and B.at(B.at(turned([(0, 0), (0, .3), (.4, .3), (.45, .2), (.45, 0)], (0, 0, 0), 'x', 20), (0, 0, 0), (0, -90, 0)), (MX + x, 0, -4.15)) for x in (-1.5, 0, 1.5)])


def body():
    ct, cr = coil(15.2, 22.4, 2.15)
    tb, tl = tail()
    out = dict(receiver=receiver(), dial=counters.dial(COUNTER, ROUGH[0]), lamps=lamps(), blades=blades(), core=ct, coil=cr, lower=lower(), grip=grip(), guard=guard(), trigger=trigger(), tailblock=tb, taillamp=tl, screws=screws(), cell=cell(), contacts=contacts())
    for k in range(1, NC + 1):
        out['pip%d' % k] = pip(k)
    return out


# ================================================================ barrels
S = J_['SHANK_R']


def shank(v, x1, r=1.9):
    v.add(lathe(v, [(J, S), (J + 5.2, S), (J + 5.4, r), (x1, r)], .08))
    plug(v, J, J_)


def barrel():
    """Its own: the silver head with teeth."""
    M = J + HL + 11.5
    v = vol((J - 1.0, J + HL + 2.2), (-2.4, 2.4), (-2.4, 2.4), .034)
    shank(v, J + HL + 2.0)
    for i in range(3):
        line_round(v, J + HL - .8 + i * .7, 1.9, .10, .14)
    v.cut(v.rodx(0, 0, 1.0, J + 6, 99))
    b = vol((M - 10.4, M + .1), (-3.4, 3.4), (-3.3, 3.2), .036)
    t = np.interp(b.x, [M - 10.2, M - 9.2, M - 1.2, M], [.80, 1, 1, .88]).astype(np.float32)
    F = [(d * t, a, c) for d, a, c in octagon(2.95, -2.75, 2.75, 1.3)]
    b.add(b.meet(facets(b, F), full(b, np.minimum(b.X - np.float32(M - 10.2), np.float32(M) - b.X)), .16))
    b.cut(b.rodx(0, 0, 1.40, -99, 99), .08), b.cut(b.rodx(0, 0, lambda x: 1.40 + .75 * ss(M - 1.8, M, x), M - 1.9, 99), .05)
    for i in range(5):                                                                                # teeth, over and under
        x = M - 7.9 + i * 1.62
        b.cut(b.box((x, x + .80), (-9, 9), (2.05, 9), .12), .08), b.cut(b.box((x, x + .80), (-9, 9), (-9, -2.05), .12), .08)
    for i in range(3):
        for s in both:
            hole(b, M - 6.9 + i * 2.35, s * 90, .74, 1.3, .12)
    b.cut(full(b, np.minimum(np.minimum(.07 - np.abs(b.Z - 1.25), np.abs(b.Y) - 2.86), np.minimum(b.X - np.float32(M - 8.6), np.float32(M - 1.6) - b.X))), .03)
    c, r = coil(M - 9.0, M - 4.6, 1.36, .80, .20)
    r = join([turned([(M - 8.6 + i * 1.5, 1.42), (M - 8.6 + i * 1.5, 1.12), (M - 8.2 + i * 1.5, 1.05), (M - 7.8 + i * 1.5, 1.12), (M - 7.8 + i * 1.5, 1.42)], n=36) for i in range(3)])
    return dict(tube=v.mesh(), head=b.mesh(), ringlight=r)


def barrel_long():
    """Three rails and five rings: it is thrown harder, and further."""
    M = J + HL + 25.0
    x0 = J + HL
    v = vol((J - 1.0, x0 + 3.2), (-2.6, 2.6), (-2.6, 2.6), .036)
    shank(v, x0 + 1.0), v.add(lathe(v, [(x0 + .6, 1.9), (x0 + 1.0, 2.45), (x0 + 3.0, 2.45)], .10)), v.cut(v.rodx(0, 0, 1.05, J + 6, 99), .06)
    b = vol((x0 + 2.0, M + .1), (-3.0, 3.0), (-3.0, 3.0), .040)
    for k in range(3):
        a = math.radians(120 * k)
        s, c = math.sin(a), math.cos(a)
        u, w = b.Y * np.float32(c) - b.Z * np.float32(s), b.Y * np.float32(s) + b.Z * np.float32(c)
        top = np.interp(b.x, [x0 + 2, x0 + 4, M - 6, M - .2], [2.6, 2.75, 2.75, 1.9]).astype(np.float32)[:, None, None]
        b.add(b.meet(full(b, np.minimum(.52 - np.abs(u), np.minimum(top - w, w - 1.18))), full(b, np.minimum(b.X - np.float32(x0 + 2.1), np.float32(M) - b.X)), .10))
        for i in range(7):
            x = x0 + 5.2 + i * 2.35
            b.cut(full(b, .42 - np.hypot(b.X - np.float32(x), w - 2.0)), .07)
    for i in range(5):
        x = x0 + 4.0 + i * 4.7
        b.add(b.meet(full(b, np.minimum(1.95 - np.hypot(b.Y, b.Z), np.hypot(b.Y, b.Z) - 1.16)), full(b, .48 - np.abs(b.X - np.float32(x))), .08), .06)
    r = join([turned([(x0 + 4.0 + 4.7 * i + q - .3, 1.62), (x0 + 4.0 + 4.7 * i + q - .2, 1.80), (x0 + 4.0 + 4.7 * i + q + .2, 1.80), (x0 + 4.0 + 4.7 * i + q + .3, 1.62), (x0 + 4.0 + 4.7 * i + q + .3, 1.20), (x0 + 4.0 + 4.7 * i + q - .3, 1.20), (x0 + 4.0 + 4.7 * i + q - .3, 1.62)], n=36) for i in range(4) for q in (1.55, 2.35, 3.15)])
    return dict(tube=v.mesh(), head=b.mesh(), ringlight=r)


def barrel_short():
    """A dish: close, wide, and blinding."""
    x0 = J + HL
    M = x0 + 6.0
    v = vol((J - 1.0, x0 + 1.4), (-2.4, 2.4), (-2.4, 2.4), .034)
    shank(v, x0 + 1.2), v.cut(v.rodx(0, 0, 1.0, J + 6, 99))
    b = vol((x0 - .1, M + .1), (-4.3, 4.3), (-4.3, 4.3), .038)
    a = np.arctan2(b.Y, b.Z)
    lob = 1 + .045 * np.cos(8 * a)
    R_ = np.interp(b.x, [x0, x0 + 1.0, x0 + 4.9, x0 + 5.2, M], [2.0, 2.3, 3.7, 4.0, 3.9]).astype(np.float32)[:, None, None]
    b.add(b.meet(full(b, R_ * lob - np.hypot(b.Y, b.Z)), full(b, np.minimum(b.X - np.float32(x0), np.float32(M) - b.X)), .12))
    b.cut(b.rodx(0, 0, 1.0, -99, 99), .05), b.cut(b.rodx(0, 0, lambda x: 1.0 + 2.35 * np.clip((x - x0 - 1.8) / (M - x0 - 1.8), 0, 1) ** .7, x0 + 1.8, 99), .06)
    for k in range(8):
        hole(b, x0 + 2.9, 45 * k + 22.5, .46, 1.4, .08)
    r = join([turned([(x0 + 2.3 + i * 1.05, 1.52 + i * .55), (x0 + 2.45 + i * 1.05, 1.40 + i * .55), (x0 + 2.75 + i * 1.05, 1.58 + i * .55), (x0 + 2.85 + i * 1.05, 1.85 + i * .55)], n=40) for i in range(3)])
    return dict(tube=v.mesh(), head=b.mesh(), ringlight=r)


# ================================================================ front ends
def neck(v, x1):
    v.add(lathe(v, [(J, J_['OUT']), (x1, J_['OUT'])], .06)), line_round(v, J + .5, J_['OUT'], .06, .09)


def post(v, x, foot):
    v.add(v.plate(fil([(x - 1.3, foot - .4), (x + 1.3, foot - .4), (x + .5, EYE - .6), (x - .3, EYE - .6)], (.05, .05, .3, .2)), .62, r=.08))
    v.add(v.box((x - .1, x + .32), (-.15, .15), (EYE - .9, EYE), .05))
    for s in both:
        v.add(v.plate(fil([(x - .4, EYE - .9), (x + .5, EYE - .9), (x + .35, EYE + .38), (x - .1, EYE + .38)], .12), .12, r=.04, y=s * .52), .04)


def front():
    """The drawing's helmet: it hangs back over the body, five slats in each bevelled corner, louvres across its far end and two horns."""
    x0, x1 = J - 2.6, J + HL
    v = vol((x0 - .1, x1 + .1), (-5.6, 5.6), (-5.2, 7.7), .050)
    t = np.interp(v.x, [x0, x0 + 1.4, x0 + 9, x1 - 6.5, x1], [1.0, 1.04, 1.0, .88, .78]).astype(np.float32)
    F = lambda g: [((d - g) * t, a, c) for d, a, c in octagon(5.05, -4.35, 5.75, 3.0, 2.4)]
    v.add(v.meet(facets(v, F(0), 9), full(v, np.minimum(v.X - np.float32(x0), np.float32(x1) - v.X)), .28))
    v.cut(v.meet(facets(v, F(.62), 9), full(v, np.minimum(np.float32(J + 4.6) - v.X, v.X - np.float32(x0 - 5))), .1), .10)      # its rim hangs over the body: dark in there
    v.cut(full(v, np.minimum(np.minimum(.10 - np.abs(v.X - np.float32(x0 + 1.75)), 9), .16 - facets(v, F(0), 9))), .05)          # a line behind the rim, and one before the far end
    v.cut(full(v, np.minimum(np.minimum(.10 - np.abs(v.X - np.float32(x1 - 7.4)), 9), .16 - facets(v, F(0), 9))), .05)
    q = math.sqrt(.5)
    for s in both:                                                                                   # five slats in the corner's face
        w = v.Y * np.float32(s * q) + v.Z * np.float32(q)                                              # out of that face
        u = v.Y * np.float32(s * q) - v.Z * np.float32(q)                                              # down it
        face = np.float32((5.05 + 5.75 - 3.0) * q)
        for i in range(5):
            x = x0 + 4.3 + i * 1.55
            v.cut(full(v, np.minimum(np.minimum(.42 - np.abs(v.X - np.float32(x) - .22 * u), 1.35 - np.abs(u + .5)), w - (face * t[:, None, None] - .62))), .07)
        for i in range(4):                                                                           # holes low on its side
            v.cut(v.rody(x0 + 8.2 + i * 3.2, -1.7, .80, *sorted((s * 3.2, s * 9))), .12)
        v.cut(v.capsule((x0 + 5.0, s * 5.25, .7), (x1 - 8.6, s * 4.95, .7), .20), .06)
        v.add(v.capsule((x1 - 4.9, s * 2.15, 5.05), (x1 - 1.1, s * 2.05, 5.0), .98), .30)                # horns
        v.cut(v.rodx(s * 2.05, 5.0, .34, x1 - 1.0, 99), .06)
    for i in range(6):                                                                               # louvres across, between the horns
        x = x1 - 6.5 + i * .98
        v.cut(v.box((x, x + .50), (-1.62, 1.62), (4.15, 99), .08), .07)
    v.add(v.box((x0 + 1.9, x0 + 2.98), (-6.05, -4.4), (-2.45, -.65), .18), .15)                    # an ear for the clamp to pull on
    neck(v, J + 5.4)
    v.cut(v.rodx(0, 0, J_['IN'], -99, J + 4.9), .06), v.cut(v.rodx(0, 0, 2.12, J + 5.1, 99), .10)
    v.cut(v.rodx(0, 0, 2.95, x1 - 1.4, 99), .10)
    p = vol((x1 - 4.4, x1 - 1.6), (-1.1, 1.1), (4.0, EYE + .6), .026)
    post(p, x1 - 3.0, 4.9)
    # behind the slats a floor of light
    g = []
    for s in both:
        b = vol((x0 + 3.4, x0 + 11.4), (2.4, 5.2), (2.0, 5.2), .045)
        w, u = b.Y * np.float32(q) + b.Z * np.float32(q), b.Y * np.float32(q) - b.Z * np.float32(q)
        b.add(full(b, np.minimum(np.minimum(np.minimum(4.92 - w, w - 4.62), 1.5 - np.abs(u + .5)), np.minimum(b.X - np.float32(x0 + 3.6), np.float32(x0 + 11.2) - b.X))))
        m = b.mesh()
        g.append(m if s > 0 else B.at(m, mirror=True))
    c, cs = clamp(x0)
    return dict(hood=v.mesh(), post=p.mesh(), glow=join(g), clamp=c, clampscrew=cs)


def clamp(x0):
    """A carpenter's clamp, on the right corner of the rim, low."""
    v = vol((x0 - 1.9, x0 + 4.4), (-7.3, -3.3), (-3.0, .0), .032)
    z = -1.55
    P = [(x0 - 1.1, -4.1), (x0 - 1.1, -6.5), (x0 + 3.5, -6.5), (x0 + 3.5, -5.2)]
    for (a, b), (c, d) in zip(P, P[1:]):
        v.add(v.capsule((a, b, z), (c, d, z), .46), .12)
    v.add(v.rodx(-4.42, z, .74, x0 - 1.35, x0 + .06, .08), .1)
    v.cut(full(v, np.minimum(.12 - np.abs(v.Z - np.float32(z)), np.minimum(np.minimum(v.X - np.float32(x0 - .6), np.float32(x0 + 3.0) - v.X), np.minimum(-6.62 - v.Y, 9)))), .03)
    s = [turned([(x0 + 2.99, 0), (x0 + 2.99, .55), (x0 + 3.02, .55), (x0 + 3.1, .28)] + [(x0 + 3.2 + i * .10, .28 + .06 * (i % 2)) for i in range(20)] + [(x0 + 5.2, .30), (x0 + 5.25, .48), (x0 + 6.1, .48), (x0 + 6.15, 0)], (0, -5.15, z), 'x', 20)]
    s.append(B.tube([(x0 + 5.7, -5.15 - 1.0, z - 1.35), (x0 + 5.7, -5.15 + .9, z + 1.2)], .19, 10))
    for q in (-1, 1):
        c = np.array((x0 + 5.7, -5.15 + q * .95 - .05, z + q * 1.275 - .075))
        v_, f_, e_ = turned([(-.32, 0), (-.23, .22), (0, .32), (.23, .22), (.32, 0)], (0, 0, 0), 'x', 14)
        s.append(((v_ + c).astype(np.float32), f_, e_))
    k = vol((x0 + 2.9, x0 + 4.2), (-6.1, -4.2), (z - .95, z + .95), .03)
    k.add(k.rodx(-5.15, z, .80, x0 + 3.02, x0 + 4.05, .12))
    return join([v.mesh(), k.mesh()]), join(s)


def front_open():
    """The hood left at home: the coil bare in a cage of four bars, black pads where the hand goes."""
    x1 = J + HL - 1.0
    v = vol((J - .1, x1 + .1), (-3.7, 3.7), (-3.7, 4.4), .044)
    neck(v, J + 1.4)
    for a, b in ((J + .9, J + 2.5), (J + 13.2, J + 14.6), (x1 - 2.4, x1)):
        v.add(v.meet(facets(v, octagon(3.25, -3.25, 3.25, 1.3)), full(v, np.minimum(v.X - np.float32(a), np.float32(b) - v.X)), .14))
    for s in both:
        for z in (-1, 1):
            v.add(v.box((J + 1.5, x1 - .5), sorted((s * 2.15, s * 3.05)), sorted((z * 2.15, z * 3.05)), .22), .10)
    v.cut(v.rodx(0, 0, J_['IN'], -99, J + 2.0), .06), v.cut(v.rodx(0, 0, 2.62, J + 2.2, x1 - 1.0, .1), .06), v.cut(v.rodx(0, 0, 2.05, J + 4, 99), .08)
    p = vol((x1 - 2.8, x1 + .3), (-1.1, 1.1), (2.6, EYE + .6), .026)
    post(p, x1 - 1.3, 3.2)
    t = turned([(J + 2.3, 1.98), (J + 2.3, 2.08), (x1 - 1.1, 2.08), (x1 - 1.1, 1.98), (J + 2.3, 1.98)], n=40)
    r = join([turned([(x - .26, 2.05), (x - .20, 2.46), (x + .20, 2.46), (x + .26, 2.05)], n=40) for x in np.arange(J + 3.2, x1 - 1.4, 1.02) if not J + 12.9 < x < J + 14.9])
    g = vol((J + 2.7, J + 13.0), (-3.7, 3.7), (-3.9, .5), .040)                                          # pads: under and at the sides
    g.add(g.meet(facets(g, octagon(3.55, -3.70, 9, 1.5, 1.5)), full(g, np.minimum(np.minimum(g.X - np.float32(J + 2.8), np.float32(J + 12.9) - g.X), .2 - g.Z)), .16))
    g.cut(full(g, facets(g, octagon(3.02, -3.05, 9, 1.2, 1.2))))
    for i in range(8):
        x = J + 3.8 + i * 1.18
        g.cut(full(g, np.minimum(np.minimum(.24 - np.abs(g.X - np.float32(x) + .5 * g.Z + .9), .22 - facets(g, octagon(3.55, -3.70, 9, 1.5, 1.5))), -.25 - g.Z)), .07)
    return dict(cage=v.mesh(), post=p.mesh(), sleeve=t, coil=r, pads=g.mesh())


def front_grip():
    """Slim and flat-sided, a black grip straight down from it."""
    x1 = J + 21.0
    v = vol((J - .1, x1 + .1), (-3.6, 3.6), (-3.8, 4.6), .040)
    neck(v, J + 1.4)
    t = np.interp(v.x, [J, J + 3, x1 - 4, x1], [.90, 1, 1, .84]).astype(np.float32)
    F = [(d * t, a, c) for d, a, c in octagon(3.0, -3.3, 3.5, 1.4)]
    v.add(v.meet(facets(v, F), full(v, np.minimum(v.X - np.float32(J + .9), np.float32(x1) - v.X)), .18))
    for i in range(6):
        v.cut(v.rody(J + 3.2 + i * 2.7, .75, .78, -9, 9), .12)
    for s in both:
        v.cut(v.capsule((J + 2.4, s * 3.1, -1.1), (x1 - 2.4, s * 3.1, -1.1), .22), .06)
    v.cut(v.rodx(0, 0, J_['IN'], -99, J + 5.0), .06), v.cut(v.rodx(0, 0, 2.05, J + 5.0, 99), .08)
    v.add(v.box((J + 5.6, J + 11.4), (-1.5, 1.5), (-3.7, -3.0), .15), .12)
    p = vol((x1 - 3.4, x1 - .1), (-1.1, 1.1), (2.6, EYE + .6), .026)
    post(p, x1 - 1.9, 3.3)
    r = turned([(J + 1.8, 0), (J + 1.8, 2.0), (J + 5.0, 2.0)], n=30) if False else join([turned([(x - .3, 2.0), (x - .22, 1.72), (x + .22, 1.72), (x + .3, 2.0)], n=36) for x in (x1 - 1.4,)])
    c = join([turned([(x - .30, 1.92), (x - .24, 2.20), (x + .24, 2.20), (x + .30, 1.92), (x + .3, 1.90), (x - .3, 1.90), (x - .30, 1.92)], n=36) for x in np.arange(J + 6.0, x1 - 2, .95)])
    w = vol((J + 5.4, J + 11.6), (-1.75, 1.75), (-14.2, -3.3), .030)
    s_, h, d = fat(w, fil([(J + 6.3, -3.4), (J + 10.9, -3.4), (J + 10.5, -8.5), (J + 11.0, -12.6), (J + 10.2, -13.9), (J + 6.5, -13.9), (J + 5.8, -12.9), (J + 6.2, -8.0)], (.1, .1, 2, .6, .6, .6, .6, 2)), 1.50, .95, .10, low=.5, pw=1.4)
    w.add(s_)
    X, Z = w.x[:, None], w.z[None, :]
    f = np.abs(((Z + .4 * X) / .8 + .5) % 1 - .5) * .8
    w.cut(full(w, np.minimum(np.minimum(np.minimum(.2 - f, d - .7), np.minimum(-4.4 - Z, Z + 12.9)).astype(np.float32)[:, None, :], np.abs(w.Y) - h[:, None, :] + .16)), .06)
    return dict(shell=v.mesh(), post=p.mesh(), coil=c, grip2=w.mesh())


# ================================================================ what stands behind it
def capplate(v, x):
    v.add(v.rodx(0, 0, J_['CAP'], x, BACK, .10)), line_round(v, BACK - .5, J_['CAP'], .07, .11)
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.add(full(v, np.minimum(.17 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.minimum(np.float32(BACK + .3) - v.X, v.X - np.float32(BACK - 1)))))
    v.cut(v.rodx(0, 0, .70, BACK - .3, 99), .05)


def stock():
    """The drawing's: none. A faceted end with a socket for the wall it is charged from."""
    v = vol((BACK - 3.4, BACK + .35), (-3.2, 3.2), (-3.4, 3.4), .034)
    t = np.interp(v.x, [BACK - 3.2, BACK - 1.0, BACK], [.70, 1, 1]).astype(np.float32)
    v.add(v.meet(facets(v, [(d * t, a, c) for d, a, c in octagon(2.95, -3.1, 3.1, 1.3)]), full(v, np.minimum(v.X - np.float32(BACK - 3.1), np.float32(BACK - .55) - v.X)), .16))
    capplate(v, BACK - 1.2)
    v.cut(v.rodx(0, 0, 1.45, -99, BACK - 1.7), .10)
    v.add(v.rodx(0, 0, .32, BACK - 2.7, BACK - 1.5, .08))
    for k in range(3):
        a = 2 * math.pi * k / 3
        v.add(v.rodx(.86 * math.sin(a), .86 * math.cos(a), .17, BACK - 2.6, BACK - 1.5, .05))
    for s in both:
        v.cut(v.capsule((BACK - 2.3, s * 2.75, -1.2), (BACK - 2.3, s * 2.75, 1.2), .20), .05)
    return dict(end=v.mesh(), capbolts=join([B.both(B.screw(.28, 'hex', 20), (BACK - .95, -2.86, 0))]))


SH = [(BACK - .6, 2.6), (BACK - 5, 2.6), (-32.0, 1.9), (-34.4, 1.2), (-35.2, -9.4), (-34.0, -10.4), (-31.8, -9.8), (-22.0, -4.8), (BACK - 5.6, -2.9), (BACK - .6, -2.6)]


def stock_shell():
    """A shoulder for it, cut like the hood: flat faces, a bright blade let into each."""
    v = vol((-35.5, BACK + .35), (-3.1, 3.1), (-10.7, 2.9), .038)
    d = v.side(fil(SH, (.1, .3, .4, .5, .4, .5, .4, 1.2, 1.0, .1)))
    v.add(v.plate(d, (1.15 + 1.15 * np.clip(d / 1.1, 0, 1)).astype(np.float32), r=.06))
    capplate(v, BACK - 1.2)
    W = fil([(-21.0, -.3), (-30.4, -.9), (-31.4, -7.2), (-29.6, -7.3), (-21.0, -3.0)], .5)
    v.cut(v.plate(W, 9, r=0), .14)
    e = v.side(fil([(-11.6, 1.35), (-30.6, .85), (-29.8, .25), (-19.6, .7), (-18.6, -1.9), (-12.6, -1.7)], .1))
    v.cut(full(v, np.minimum(e[:, None, :] + .10, np.abs(v.Y) - 2.02)), .05)
    b = vol((-31.0, -11.2), (1.4, 2.9), (-2.2, 1.7), .030)
    q = b.side(fil([(-11.75, 1.25), (-30.2, .78), (-29.8, .35), (-19.5, .80), (-18.5, -1.8), (-12.7, -1.6)], .08))
    b.add(b.plate(q, (.10 + .50 * np.clip(q / .45, 0, 1)).astype(np.float32), r=.03, y=1.95))
    m = b.mesh()
    p = vol((-36.6, -33.9), (-1.9, 1.9), (-10.9, 1.8), .032)
    p.add(p.plate(spline(np.array([(-34.7, 1.2), (-35.3, -4), (-35.5, -10.0)]), 12), 1.62, r=.20, width=.72))
    for i in range(8):
        z = .2 - i * 1.3
        p.cut(full(p, np.minimum(.14 - np.abs(p.Z - np.float32(z)), np.interp(p.z, [-10, -4, 1.2], [-35.62, -35.42, -34.82]).astype(np.float32)[None, None, :] - p.X)), .06)
    return dict(shell=v.mesh(), blades=join([m, B.at(m, mirror=True)]), pad=p.mesh(), capbolts=join([B.both(B.screw(.28, 'hex', 20), (BACK - .95, -2.60, .4))]))


def stock_rod():
    """One steel bar, bent once, and a holed plate."""
    v = vol((BACK - 4.4, BACK + .35), (-2.8, 2.8), (-2.8, 2.8), .032)
    capplate(v, BACK - 1.2)
    v.add(v.meet(facets(v, octagon(1.7, -1.7, 1.7, .7)), full(v, np.minimum(v.X - np.float32(BACK - 3.9), np.float32(BACK - .6) - v.X)), .15), .15)
    b = B.tube(spline([(BACK - 2.0, 0, 0), (BACK - 12.0, 0, .2), (BACK - 20.5, 0, .1), (BACK - 23.3, 0, -.8)], 10), .82, 20)
    b2 = B.tube([(BACK - 21.8, 0, -.4), (BACK - 17.8, 0, -3.6), (BACK - 23.6, 0, -8.2)], .52, 16)
    p = vol((-35.6, -31.6), (-1.8, 1.8), (-11.4, 2.4), .032)
    p.add(p.plate(spline(np.array([(-32.9, 1.9), (-33.5, -4), (-34.6, -10.8)]), 12), 1.55, r=.16, width=.66))
    for z in (.3, -1.7, -3.7, -5.7, -7.7, -9.5):
        p.cut(full(p, .56 - np.hypot(p.Y, p.Z - np.float32(z))), .09)
    s = vol((BACK - 13.6, BACK - 5.8), (-1.6, 1.6), (-1.4, 1.8), .030)
    s.add(s.meet(facets(s, octagon(1.38, -1.15, 1.55, .5)), full(s, np.minimum(s.X - np.float32(BACK - 13.4), np.float32(BACK - 6.0) - s.X)), .2))
    for i in range(9):
        s.cut(full(s, np.minimum(np.minimum(.13 - np.abs(s.X - np.float32(BACK - 12.8 + i * .78)), .15 - facets(s, octagon(1.38, -1.15, 1.55, .5))), s.Z + 5)), .05)
    return dict(end=v.mesh(), rod=join([b, b2]), plate=p.mesh(), sleeve=s.mesh(), capbolts=join([B.both(B.screw(.28, 'hex', 20), (BACK - .85, -2.60, 0))]))


# ================================================================ sights
def sole(v, tall=.50):
    v.add(v.box((T0 - J_['FOOT_L'] / 2, T0 + J_['FOOT_L'] / 2), (-J_['FOOT_W'], J_['FOOT_W']), (LAND, LAND + tall), .08))


def feet():
    return join([B.both(B.screw(.22, 'hex', 30 * i), (T0 + a, -1.16, LAND + .26)) for i, a in enumerate((-1.85, 1.85))])


def sight():
    """The drawing's two brown blocks with a white face each: he looks between them, and the lamps lie in the gap."""
    v = vol((T0 - 2.5, T0 + 2.5), (-3.3, 3.3), (LAND - .05, EYE + .8), .030)
    sole(v)
    v.add(v.box((T0 - 1.9, T0 + 1.9), (-2.75, 2.75), (LAND + .10, LAND + .95), .16), .10)
    w = []
    for s in both:
        P = fil([(T0 - 1.95, LAND + .4), (T0 + 1.95, LAND + .4), (T0 + 1.0, EYE - .8), (T0 - .2, EYE + .45), (T0 - 1.35, EYE + .45), (T0 - 1.95, EYE - .3)], (.1, .1, .5, .3, .3, .3))
        v.add(v.plate(P, .92, r=.18, y=s * 1.86), .08)
        v.cut(v.rody(T0 - .1, LAND + 1.75, .46, *sorted((s * 1.2, s * 9))), .08)
        v.cut(v.box((-99, T0 - 1.80), sorted((s * 1.38, s * 2.32)), (EYE - 1.30, EYE + .08), .08), .05)
        b = vol((T0 - 2.0, T0 - 1.5), (1.3, 2.4), (EYE - 1.4, EYE + .2), .022)
        b.add(b.box((T0 - 1.86, T0 - 1.6), (1.44, 2.26), (EYE - 1.24, EYE + .02), .06))
        m = b.mesh()
        w.append(m if s > 0 else B.at(m, mirror=True))
    return dict(blocks=v.mesh(), white=join(w), tscrews=feet())


def sight_ghost():
    v = vol((T0 - 2.5, T0 + 2.5), (-2.2, 2.2), (LAND - .05, EYE + 1.9), .028)
    sole(v)
    v.add(v.plate(fil([(T0 - 1.9, LAND + .3), (T0 + 1.9, LAND + .3), (T0 + .5, EYE - 1.3), (T0 - .5, EYE - 1.3)], .15), .72, r=.10), .12)
    a = np.maximum(np.maximum(np.abs(v.Y), np.abs(v.Z - np.float32(EYE))), (np.abs(v.Y) + np.abs(v.Z - np.float32(EYE))) * .7071)
    v.add(v.meet(full(v, np.minimum(1.70 - a, a - 1.18)), full(v, .46 - np.abs(v.X - np.float32(T0))), .10), .08)
    v.cut(v.rody(T0, LAND + 1.25, .42, -9, 9), .07)
    return dict(base=v.mesh(), tscrews=feet())


def sight_dot():
    """A flat window of glass in a bent frame."""
    v = vol((T0 - 2.6, T0 + 2.6), (-2.6, 2.6), (LAND - .05, EYE + 2.0), .030)
    sole(v)
    v.add(v.plate(fil([(T0 - 2.1, LAND + .3), (T0 + 2.2, LAND + .3), (T0 + 1.9, EYE - 1.55), (T0 - 1.6, EYE - 1.55)], .2), 1.0, r=.12), .12)
    v.add(v.box((T0 - 1.9, T0 + 2.1), (-1.9, 1.9), (EYE - 2.0, EYE - 1.35), .15), .1)
    D = octagon(2.15, -1.6, 1.75, .8)
    for q in D:
        pass
    z = v.Z
    v.Z = v.Z - np.float32(EYE)
    fr = v.meet(facets(v, D), full(v, np.minimum(v.X - np.float32(T0 + .2), np.float32(T0 + 1.9) - v.X)), .12)
    inn = facets(v, octagon(1.72, -1.25, 1.35, .55))
    v.Z = z
    v.add(fr, .06), v.cut(inn, .05)
    holes(v, [(T0 + .1, LAND + 1.05)], .40, lip=.07)
    v.add(v.box((T0 - 1.7, T0 - .7), (-.45, .45), (EYE - 1.6, EYE - 1.05), .1), .06)
    return dict(base=v.mesh(), tscrews=feet())


def pane():
    z, x = EYE - LAND, 1.05
    P = [(-1.76, -1.29), (1.76, -1.29), (1.76, .85), (1.2, 1.39), (-1.2, 1.39), (-1.76, .85)]
    g = np.array([(x, 0, z)] + [(x, a, z + b) for a, b in P], np.float32)
    a = np.linspace(0, 2 * math.pi, 25)[:-1]
    return dict(glass=(g, np.array([(0, i + 1, (i + 1) % 6 + 1) for i in range(6)])), cross=(np.vstack([[(x - .03, 0, z)], np.c_[np.full(24, x - .03), .085 * np.cos(a), z + .085 * np.sin(a)]]).astype(np.float32), np.array([(0, i + 1, (i + 1) % 24 + 1) for i in range(24)])))


# ================================================================
SAME = {'pip%d' % k: ['pip1', [1, 0, 0, 0, 1, 0, 0, 0, 1], [0, 0, .665 * (k - 1)]] for k in range(2, NC + 1)}
HUNG = hangs.nova(MX)                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(receiver=26000, dial=400, lamps=1400, blades=9000, core=200, coil=1400, lower=9000, grip=13000, guard=1800, trigger=1500, tailblock=1800, taillamp=300, screws=2800, cell=6500, contacts=300, **{'pip%d' % k: 320 for k in range(1, NC + 1)})
PO = dict(post=1500)
ALL = dict(
    body=(body, None, BODY, dict(coil=.6, core=.4, pip1=1.5), SAME),
    barrel=(barrel, 'barrel', dict(tube=2500, head=11000, ringlight=700), dict(tube=.7)),
    barrel_long=(barrel_long, 'barrel', dict(tube=2500, head=16000, ringlight=2400), dict(tube=.7)),
    barrel_short=(barrel_short, 'barrel', dict(tube=2000, head=9000, ringlight=700), dict(tube=.7)),
    front=(front, 'front', dict(hood=26000, glow=300, clamp=2600, clampscrew=1500, **PO), dict(glow=.4)),
    front_open=(front_open, 'front', dict(cage=9000, sleeve=300, coil=3200, pads=6000, **PO), {}),
    front_grip=(front_grip, 'front', dict(shell=11000, coil=2200, grip2=8000, **PO), dict(coil=.6)),
    stock=(stock, 'stock', dict(end=6500, capbolts=300), {}),
    stock_shell=(stock_shell, 'stock', dict(shell=11000, blades=2600, pad=4000, capbolts=300), {}),
    stock_rod=(stock_rod, 'stock', dict(end=3500, rod=1400, plate=4200, sleeve=3500, capbolts=300), {}),
    sight=(sight, 'top', dict(blocks=7500, white=400, tscrews=600), {}),
    sight_ghost=(sight_ghost, 'top', dict(base=6500, tscrews=600), {}),
    sight_dot=(sight_dot, 'top', dict(base=7500, tscrews=600), {}))
INSIDE = dict(body=dict(receiver='(np.hypot(y, z) < 2.55) & (x > 14.5) & (x < 23)'), front=dict(hood='np.hypot(y,z) < 2.3'), front_grip=dict(shell='np.hypot(y,z) < 2.1'), front_open=dict(cage='np.hypot(y,z) < 2.0'), barrel=dict(tube='np.hypot(y,z) < 1.1'))
PANES = dict(sight_dot=pane)
HID = ()
_c = (24.0, 0, -1.8)
CAMS = dict(all=((.30, 1, .30), (18.0, 0, -2.0), 118, 0, .46), hero=((.30, 1, .34), _c, 84, 0, .46), right=((-.36, -1, .34), _c, 86, 0, .46), eye=((-1, .26, .55), (14.0, 0, 1.0), 62, 0, .60), close=((-.55, 1, .55), (12.0, 0, 0), 46, 0, .56), port=((-.70, -1, .40), (18, -1, -1.0), 48, 0, .56), mouth=((1, .55, .28), (44, 0, 0), 56, 0, .56))
STAGE = 'dict(fstop=16,wall=95,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_short=('barrel_short', 'front_open', 'stock_rod', 'sight_dot'), whole_long=('barrel_long', 'front_grip', 'stock_shell', 'sight_ghost'))

if __name__ == '__main__':
    sections.run(globals())
