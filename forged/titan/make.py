"""Weapons of Saturn's Titan, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Its drawings: DBFGA0 / DBFCE0 (from behind: a white louvred canopy with a six-sided green screen let into the back of it; under the screen a brown six-sided block with a red slit; nearest him a white plate cut to a wedge; at each side a
black tower with a grey plate on it, two screws in the plate, its edge stitched with brass; three red lamps at the left; when it is charged the towers throw green sparks to the ball), DEBFA0 (from the side: a loop of a handle right at the
back, a white cheek with a red lamp and a great black wheel, three barrels one over the other, silver and ribbed, brown pads underneath). A hundred and sixty cells: five a shot, forty for the great one. 88 cm, 19 across.
x = 0 at the trigger, z = 0 at the middle barrel, y to its left, cm. Joints: ../tools/joints.py (TITAN).

What is its own and why:
  screen     the green glass in the back of the canopy: the cells left stand in it.
  wheel      the drawing's black wheel is what it eats: a drum of light with a bar across it, pulled out of its left side; eight green windows round it, twenty cells each.
  towers     they are its front end, and they have electrodes: the ball grows between them.
  cheek      its right cheek plate is gone, and a piece of somebody's stair has been cut to fit: tread plate, four bolts of three kinds.
No words on it: the white plate is bare."""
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
from joints import TITAN as J_  # noqa: E402
from shapes import ROUGH, both, facets, fat, fil, full, hole, holes, knurl, lathe, line_round, octagon, rounded, ss, vol  # noqa: E402

BACK, J = -12.0, 38.0
LAND, T0 = 9.20, 15.5
EYE = 11.75
AT = dict(barrel=(J, 0, 0), front=(J, 0, 0), stock=(BACK, 0, 0), top=(T0, 0, LAND))
COUNTER = dict(look='Number in the Gun', at=(8.05, 0, 6.10), size=1.75, says='160', face=((6.75, 4.10), (9.35, 8.10), 5.6), why='the green screen in the back of the canopy, as Saturn drew it, big enough to read at arm\'s length with one eye shut')
SIX = dict(k=1.1, d=3, left=(3.6, 5.4), metal=((6.75, 4.10), (9.35, 8.10), 5.6), plate=(2.0, 9.4, 4.4), side=(24.0, 5.0, 4.6, 1.9), tube=(12.0, 28.0, 6.3, .46), arc=(12.0, 1.0, 16))
CX, CZ, CR = 17.0, -2.6, 4.15                    # the wheel
CY = (1.4, 10.2)
NC = 8
q_ = math.sqrt(.5)
# the body's faces: a wide six-sided thing, flat under
HULL = [(7.05, 1, 0), (7.05, -1, 0), (8.2, 0, 1), (8.4, 0, -1)] + [(9.35 * .98, s * .62, .785) for s in both] + [(10.6, s * q_, -q_) for s in both]


def along(v, P):
    return np.interp(v.x, *np.array(P, float).T).astype(np.float32)


# ================================================================ the body
def hull():
    v = vol((5.4, J + .1), (-7.5, 7.5), (-8.8, 8.7), .052)
    t = along(v, [(5.6, .84), (9.0, 1.0), (30.0, 1.0), (J - 1.5, .92), (J, .90)])
    v.add(v.meet(facets(v, [(d * t, a, c) for d, a, c in HULL], 10), full(v, np.minimum(v.X - np.float32(5.6), np.float32(J) - v.X)), .30))
    for s in both:                                                                                   # a long step down each flank, and a bed for each cheek
        v.cut(v.box((7.6, J - 1.4), sorted((s * 6.72, s * 9)), (-.18, .04), 0), .04)
        e = v.side(fil(CHEEK, .5) + (.0, .0))
        v.cut(full(v, np.minimum(e[:, None, :] + .12, s * v.Y - 6.55)), .06)
    v.cut(v.rodx(0, 0, 4.55, 23.8, J - 2.2, .2))                                                      # the chamber: green, behind the set's holes
    for s in both:
        for i in range(3):
            v.cut(v.rody(27.2 + i * 3.45, .1, 1.32, *sorted((s * 2.5, s * 9))), .18)
        for i in range(2):
            v.cut(v.rody(28.92 + i * 3.45, -2.75, .72, *sorted((s * 2.5, s * 9))), .13)
    v.cut(v.meet(full(v, np.float32(CR + .12) - np.hypot(v.X - np.float32(CX), v.Z - np.float32(CZ))), full(v, v.Y - np.float32(CY[0] - .1)), .1), .16)      # the wheel's well, through the left side
    v.add(full(v, np.minimum(np.minimum(np.float32(CR + .85) - np.hypot(v.X - np.float32(CX), v.Z - np.float32(CZ)), np.hypot(v.X - np.float32(CX), v.Z - np.float32(CZ)) - np.float32(CR + .12)), np.minimum(7.42 - v.Y, v.Y - 5.6))), .10)
    v.cut(full(v, np.minimum(np.minimum(3.5 - np.hypot(v.X - np.float32(CX), v.Z - np.float32(CZ)), -6.80 - v.Y), 9)), .10)                                  # on the right a round grille
    for i in range(-3, 4):
        v.cut(full(v, np.minimum(np.minimum(.24 - np.abs(v.Z - np.float32(CZ + i * .92)), 3.1 - np.hypot(v.X - np.float32(CX), v.Z - np.float32(CZ))), -6.0 - v.Y)), .06)
    # its face
    v.cut(v.rodx(0, 0, J_['PLUG'] + .06, J - J_['PLUG_L'] - .08, 99), .10), v.cut(v.rodx(0, 0, 1.5, 22, 99), .08)
    v.cut(full(v, np.minimum(np.minimum(np.float32(5.30) - np.hypot(v.Y, v.Z), np.hypot(v.Y, v.Z) - np.float32(4.5)), v.X - np.float32(J - .22))), .05)
    for k in range(6):
        a = math.radians(60 * k)
        v.cut(v.rodx(4.9 * math.sin(a), 4.9 * math.cos(a), .42, J - 1.3, 99), .06)
    v.cut(full(v, counters.where(v, COUNTER)[2] + .95), .10)                                          # its back slopes up under the canopy's, out of the screen's way
    return v.mesh()


CHEEK = [(8.4, 3.3), (22.4, 3.3), (24.2, 1.6), (24.2, -5.4), (22.6, -7.0), (11.0, -7.0), (8.4, -4.2)]


def canopy():
    """White, louvred, six-sided: the green screen is let into the back of it."""
    v = vol((5.8, 33.6), (-7.9, 7.9), (2.9, 9.4), .050)
    t = along(v, [(6, .60), (9.6, 1.0), (28, 1.0), (33.4, .80)])
    top = along(v, [(6.0, 4.0), (6.6, 4.3), (9.75, 9.15), (28.0, 9.0), (33.4, 7.3)])
    F = lambda g: [(7.45 * t - g, 1, 0), (7.45 * t - g, -1, 0), (top - g, 0, 1), (-3.15, 0, -1)] + [(10.15 * np.maximum(t, .72) - g, s * .62, .785) for s in both]
    v.add(v.meet(facets(v, F(0), 10), full(v, np.minimum(v.X - np.float32(6.0), np.float32(33.4) - v.X)), .22))
    v.cut(full(v, np.minimum(facets(v, F(.75), 10), 3.9 - v.Z)))                                      # it is a lid, and sits down over the hull
    n = np.abs(v.Y) * np.float32(.62) + v.Z * np.float32(.785)
    for i in range(9):                                                                               # louvres down each slope
        x = 11.4 + i * 2.05
        v.cut(full(v, np.minimum(np.minimum(np.minimum(.36 - np.abs(v.X - np.float32(x) - .55 * (np.float32(10.15) - n)), np.abs(v.Y) - 3.05), 6.75 - np.abs(v.Y)), n - (10.15 * t[:, None, None] - .55))), .07)
    v.add(v.box((T0 - 2.6, T0 + 2.6), (-1.4, 1.4), (8.6, LAND), .06), .10)
    for i in range(4):
        x = 20.6 + i * 1.7
        v.cut(v.box((x, x + .8), (-1.5, 1.5), (8.55, 99), .12), .08)
    counters.cut(v, COUNTER, rim=.42, up=.26, deep=1.8, sunk=.22)
    p, r, u, hw, hh = counters.where(v, COUNTER)                                                      # its glass has six sides and more: the corners are filled again
    k = (np.abs(p) + np.abs(r) - np.float32(hw + hh - 1.25)) * np.float32(q_)
    v.add(v.meet(full(v, np.minimum(k, np.minimum(np.float32(hw + .3) - np.abs(p), np.float32(hh + .3) - np.abs(r)))), full(v, np.minimum(u + 1.2, .24 - u)), .10))
    return v.mesh()


def screenbars():
    """Six dim lines on the glass under the figures, as it was drawn."""
    c, a, b, n, hw, hh = counters.frame(COUNTER)
    V, F, o = [], [], 0
    for s in both:
        for i in range(4):
            w = .62 - .11 * i
            m = c + a * s * (hw - .30 - w / 2) + b * (-hh + .55 + i * .42) - n * .10
            V.append(np.array([m - a * w / 2 - b * .07, m + a * w / 2 - b * .07, m + a * w / 2 + b * .07, m - a * w / 2 + b * .07])), F.append(np.array([(0, 1, 2), (0, 2, 3)]) + o)
            o += 4
    return np.vstack(V).astype(np.float32), np.vstack(F).astype(np.int32), np.zeros(o, np.float32)


def spine():
    """The narrow back of it, over his hand: black, and on top the brown block and the white plate."""
    v = vol((BACK - .1, 7.8), (-3.9, 3.9), (-3.3, 4.6), .036)
    t = along(v, [(BACK, 1.0), (1.0, 1.0), (6.6, 1.22), (7.8, 1.25)])
    F = [(2.95 * t, 1, 0), (2.95 * t, -1, 0), (3.05 * t, 0, 1), (2.95 * t, 0, -1)] + [(3.62 * t, s * q_, q_) for s in both] + [(3.55 * t, s * q_, -q_) for s in both]
    v.add(v.meet(facets(v, F, 12), full(v, np.minimum(v.X - np.float32(BACK), 7.7 - v.X)), .14))
    for s in both:
        v.cut(v.capsule((BACK + 1.6, s * 3.05, -.3), (4.2, s * 3.45, -.3), .30), .07)
        for i in range(5):
            x = BACK + 2.4 + i * 1.15
            v.cut(full(v, np.minimum(np.minimum(.20 - np.abs(v.X - np.float32(x)), s * v.Y - 2.45), np.minimum(v.Z - .55, 2.0 - v.Z))), .05)
    v.cut(v.rodx(0, 0, 1.95, -99, BACK + .16), .04)
    v.cut(full(v, np.minimum(.10 - np.abs(np.hypot(v.Y, v.Z) - np.float32(1.25)), np.float32(BACK + .30) - v.X)), .03)
    v.add(v.rodx(0, 0, .62, BACK - .02, BACK + .5, .08), .05)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        v.cut(full(v, np.minimum(.20 - np.hypot(v.Y - np.float32(1.60 * math.sin(a)), v.Z - np.float32(1.60 * math.cos(a))), np.float32(BACK + .42) - v.X)), .03)
    return v.mesh()


def six(v, P, z0, z1, r):
    """A flat stone cut to an outline seen from above (x, y), between two heights."""
    P = np.array(P, float)
    d = np.full((len(v.x), len(v.y)), 9.0)
    X, Y = v.x[:, None], v.y[None, :]
    c = P.mean(0)
    for a, b in zip(P, np.roll(P, -1, 0)):
        n = np.array((b[1] - a[1], a[0] - b[0]))
        n = n / np.linalg.norm(n)
        if n @ (a - c) < 0:
            n = -n
        d = np.minimum(d, n @ a - n[0] * X - n[1] * Y)
    return v.meet(full(v, d.astype(np.float32)[:, :, None]), full(v, np.minimum(v.Z - np.float32(z0), np.float32(z1) - v.Z)), r)


def block():
    """The brown stone with the red slit."""
    v = vol((-2.6, 5.4), (-3.3, 3.3), (2.6, 4.9), .030)
    P = [(-1.6, -1.75), (1.2, -2.95), (4.2, -2.1), (4.2, 2.1), (1.2, 2.95), (-1.6, 1.75)]
    v.add(six(v, P, 2.7, 4.35, .40))
    v.cut(six(v, [(-1.0, -1.35), (1.1, -2.3), (3.6, -1.65), (3.6, 1.65), (1.1, 2.3), (-1.0, 1.35)], 4.22, 9, .05), .05)
    v.cut(v.box((-.35, .25), (-1.15, 1.15), (3.95, 9), .16), .06)
    s = vol((-.6, .5), (-1.3, 1.3), (3.7, 4.3), .022)
    s.add(s.box((-.28, .18), (-1.05, 1.05), (3.8, 4.10), .14))
    return v.mesh(), s.mesh()


def keystone():
    """The white wedge. There was a word on it."""
    v = vol((-11.8, -1.8), (-2.6, 2.6), (2.6, 3.9), .028)
    v.add(six(v, [(-11.2, -1.05), (-3.6, -2.05), (-2.2, -1.70), (-2.2, 1.70), (-3.6, 2.05), (-11.2, 1.05)], 2.7, 3.48, .16))
    v.cut(six(v, [(-10.6, -.72), (-3.75, -1.60), (-2.7, -1.35), (-2.7, 1.35), (-3.75, 1.60), (-10.6, .72)], 3.40, 9, .02), .03)
    for x in (-10.0, -3.4):
        v.cut(full(v, np.minimum(.30 - np.hypot(v.X - np.float32(x), v.Y), v.Z - 3.1)), .04)
    return v.mesh()


def cheeks():
    """The grey plate on the left with the wheel's hole in it; on the right, a piece of a stair."""
    P = fil(CHEEK, .45)
    v = vol((8.0, 24.6), (6.3, 7.9), (-7.4, 3.7), .036)
    d = v.side(P)
    v.add(v.plate(d, (.20 + .34 * np.clip(d / .5, 0, 1)).astype(np.float32), r=.05, y=6.95))
    v.cut(v.rody(CX, CZ, CR + .92, -9, 9), .08)
    v.cut(full(v, np.minimum(.06 - np.abs(d - .75)[:, None, :], v.Y - 7.36)), .02)
    w = vol((8.0, 24.6), (6.3, 8.0), (-7.4, 3.7), .034)
    rng = np.random.default_rng(5)
    Q = fil([(8.6, 3.1), (15.0, 3.35), (22.2, 3.05), (23.9, 1.5), (24.0, -5.2), (22.3, -6.8), (11.3, -6.75), (8.7, -4.0)], [.2, .1, .3, .2, .5, .2, .3, .2])
    e = w.side(Q)
    w.add(w.plate(e, .30, r=.10, y=6.95))
    X, Z = w.x[:, None], w.z[None, :]
    a, b = (X + Z) * q_, (X - Z) * q_
    p = 1.36
    i, j = np.round(a / p), np.round(b / p)
    u, k = a - i * p, b - j * p
    odd = (i + j) % 2 == 0
    L, S = np.where(odd, u, k), np.where(odd, k, u)
    bar_ = np.minimum(.17 * np.sqrt(np.clip(1 - (L / .62) ** 2, 0, 1)) - np.abs(S), e - .35).astype(np.float32)
    w.add(full(w, np.minimum(bar_[:, None, :], np.minimum(7.46 - w.Y, w.Y - 7.0))), .05)
    w.cut(full(w, np.minimum(3.6 - np.hypot(w.X - np.float32(CX), w.Z - np.float32(CZ)), 9)), .08)
    return v.mesh(), B.at(w.mesh(), mirror=True)


def bolts():
    out = []
    for x, z, a in ((9.9, 1.9, 20), (22.6, 1.6, 75), (22.7, -5.4, 40), (12.0, -5.5, 5)):
        out.append(B.at(B.at(B.screw(.55, 'slot', a), (x, -7.50, z)), mirror=True))
    for x, z, k in ((10.1, 1.8, 'hex'), (22.5, 1.5, 'slot'), (22.6, -5.3, 'hex'), (12.1, -5.6, 'cross')):
        out.append(B.at(B.screw(.55 if k == 'hex' else .48, k, 33), (x, -7.42, z)))
    for x, z in ((6.9, -1.9), (J - 1.5, 3.4), (J - 1.5, -4.2)):
        out.append(B.both(B.screw(.40, 'hex', 15 * x), (x, -5.95 if x < 9 else -6.42, z)))
    out.append(B.both(B.screw(.34, 'slot', 60), (-5.4, -1.70, -4.6)))
    return join(out)


def stitches():
    """Brass, in short lengths, down the corners of the towers' roots: the drawing's dashes."""
    out = []
    for s in both:
        for i in range(12):
            x = 25.4 + i * .98
            n = np.array((.62 * s, .785))
            y, z = s * 6.35, 6.15
            out.append(turned([(x, 0), (x, .20), (x + .62, .20), (x + .62, 0)], (0, s * 6.95 * .985, 3.02), 'x', 12))
    return join(out)


def lamps():
    """Three red ones at the left, as he sees it, on the back of the hull."""
    v = vol((4.6, 6.4), (3.4, 6.4), (-1.4, 2.8), .026)
    for y, z in ((5.05, 1.75), (4.3, .35), (5.35, -.15)):
        v.add(v.rodx(y, z, .62, 5.05, 6.0, .10))
        v.cut(v.rodx(y, z, .43, -9, 5.30), .05)
    g = join([turned([(5.14, 0), (5.17, .2), (5.26, .38), (5.36, .41), (5.36, 0)], (0, y, z), 'x', 24) for y, z in ((5.05, 1.75), (4.3, .35), (5.35, -.15))])
    return v.mesh(), g


def pads():
    """Brown, under its belly, for the other hand: ribbed across."""
    v = vol((23.0, 36.4), (-4.4, 4.4), (-10.3, -7.2), .040)
    r = v.box((23.4, 36.0), (-4.0, 4.0), (-9.85, -7.4), .85)
    v.add(r)
    for i in range(9):
        x = 24.6 + i * 1.28
        v.cut(full(v, np.minimum(.22 - np.abs(v.X - np.float32(x)), .30 - v.box((23.4, 36.0), (-4.0, 4.0), (-9.85, -5.0), .85))), .09)
    return v.mesh()


DZ = 1.75
GRIP = [(a - .1, b + DZ) for a, b in [(-1.8, -5.4), (-2.15, -7.0), (-3.4, -9.6), (-4.6, -12.6), (-5.2, -14.2), (-6.0, -14.8), (-9.8, -13.9), (-10.2, -13.0), (-9.2, -10.2), (-7.9, -7.6), (-7.2, -6.4), (-7.3, -5.4)]]
GA = np.array([-3.45, -8.9]) / np.hypot(3.45, 8.9)


def grip():
    """Brown, as the drawing has it, ribbed for a glove."""
    v = vol((-10.6, -1.5), (-2.1, 2.1), (-13.4, -3.5), .030)
    s_, h, d = fat(v, fil(GRIP, (.05, .8, 2, 2, .5, .7, .7, .6, 2, 1.2, .5, .05)), 1.84, 1.5, .16, low=.42)
    v.add(s_)
    al = (v.x[:, None] + 4.6) * GA[0] + (v.z[None, :] + 4.0) * GA[1]
    f = np.abs((al / .92 + .5) % 1 - .5) * .92
    m = np.minimum(np.minimum(al - .8, 7.7 - al), .20 - f).astype(np.float32)
    e = (-d).astype(np.float32)[:, None, :]
    v.cut(full(v, np.minimum(m[:, None, :], np.maximum(np.abs(v.Y) - h[:, None, :], e) + .18)), .08)
    return v.mesh()


def guard():
    v = vol((-3.4, 7.0), (-1.1, 1.1), (-9.2, -2.6), .025)
    L = np.array([(-2.7, -5.4), (-2.0, -7.2), (-.7, -8.1), (3.3, -8.1), (5.2, -6.4), (6.2, -3.0)])
    L = np.vstack([np.linspace(a, b, 12, endpoint=False) for a, b in zip(L, L[1:])] + [L[-1:]])
    v.add(v.plate(L, .86, r=.14, width=np.interp(np.linspace(0, 1, len(L)), [0, .3, .8, 1], [.60, .54, .60, .9])))
    return v.mesh()


def trigger():
    v = vol((-2.4, 1.5), (-.7, .7), (-7.9, -2.6), .018)
    p = spline([(-.75, -2.9), (-1.05, -4.2), (-1.02, -5.6), (-.55, -6.7), (.25, -7.3)], 12)
    v.add(v.plate(p, .46, r=.12, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.95, .66, .34])))
    for y in (-.2, 0, .2):
        v.cut(v.plate(p + (.32, 0), .034, r=0, y=y, width=.12), .015)
    return v.mesh()


def core():
    """What burns in it: a rod of green glass, and round it iron hoops."""
    g = turned([(24.0, 0), (24.0, 2.9), (35.6, 2.9), (35.6, 0)], n=48)
    h = join([turned([(x, 2.9), (x, 3.6), (x + .75, 3.6), (x + .75, 2.9), (x, 2.9)], n=40) for x in (25.0, 28.55, 32.0, 34.6)])
    return g, h


# ---------------------------------------------------------------- what it eats
def wheel():
    """The black wheel: a can of light with a bar across its end to pull it by."""
    y0, y1 = CY
    v = vol((CX - CR - .1, CX + CR + .1), (y0 - .1, y1 + .1), (CZ - CR - .1, CZ + CR + .1), .040)
    r, a = np.hypot(v.X - np.float32(CX), v.Z - np.float32(CZ)), np.arctan2(v.X - np.float32(CX), v.Z - np.float32(CZ))
    prof = np.interp(v.y, [y0, y0 + .4, 6.4, 6.8, 8.7, 9.0], [CR - .5, CR - .05, CR - .05, CR, CR, CR - .30]).astype(np.float32)[None, :, None]
    v.add(v.meet(full(v, prof - r), full(v, np.minimum(v.Y - np.float32(y0), 9.0 - v.Y)), .14))
    v.cut(full(v, np.minimum(np.minimum(.11 - np.abs(((a / (2 * math.pi) * 24) % 1) - .5) * .9, r - (CR - .20)), v.Y - 7.55)), .05)      # its rim is cut for fingers
    v.cut(full(v, np.minimum(3.35 - r, v.Y - 8.15)), .12)                                              # a dish
    for k in range(NC):                                                                               # eight windows round the dish
        t = math.radians(45 * k + 22.5)
        v.cut(full(v, np.minimum(.58 - np.hypot(v.X - np.float32(CX + 2.45 * math.sin(t)), v.Z - np.float32(CZ + 2.45 * math.cos(t))), v.Y - 7.6)), .07)
    b = v.meet(full(v, np.minimum(3.6 - np.abs(v.X - np.float32(CX)), .62 - np.hypot(v.Z - np.float32(CZ), (v.Y - 9.15) * .85))), full(v, 9), 0)
    v.add(b, .18)
    for s in both:
        v.add(full(v, np.minimum(np.minimum(.75 - np.hypot(v.X - np.float32(CX + s * 3.35), v.Z - np.float32(CZ)), 9.45 - v.Y), v.Y - 8.0)), .15)
    v.cut(full(v, np.minimum(.07 - np.abs(v.Y - 7.05), r - (CR - .14))), .03)
    v.cut(full(v, np.minimum(1.0 - r, np.float32(y0 + .5) - v.Y)), .08)
    return v.mesh()


def window(k):
    t = math.radians(45 * k + 22.5)
    q = turned([(7.66, 0), (7.72, .3), (7.80, .54), (7.88, .56), (7.6, .56), (7.6, 0)][:4] + [(7.60, .56), (7.60, 0)], (0, 0, 0), 'x', 20)
    P = np.c_[q[0][:, 1] + CX + 2.45 * math.sin(t), 15.72 - q[0][:, 0] * 1.0 - .12, q[0][:, 2] + CZ + 2.45 * math.cos(t)] if False else np.c_[q[0][:, 1] + CX + 2.45 * math.sin(t), q[0][:, 0] + .05, q[0][:, 2] + CZ + 2.45 * math.cos(t)]
    return P.astype(np.float32), q[1][:, ::-1], q[2]


def body():
    bl, slit = block()
    cl, tr = cheeks()
    lb, lg = lamps()
    cg, ch = core()
    out = dict(hull=hull(), canopy=canopy(), post=front_post().mesh(), dial=counters.dial(COUNTER, ROUGH[0], sunk=.22), screenbars=screenbars(), spine=spine(), block=bl, slit=slit, keystone=keystone(), cheek=cl, tread=tr, bolts=bolts(), stitches=stitches(), lampblock=lb, lamps=lg, pads=pads(), grip=grip(), guard=guard(), trigger=trigger(),
               core=cg, hoops=ch, wheel=wheel())
    for k in range(1, NC + 1):
        out['window%d' % k] = window(k - 1)
    return out


# ================================================================ barrels
def plug(v):
    v.add(v.rodx(0, 0, J_['PLUG'], J - J_['PLUG_L'], J + .6, .14)), line_round(v, J - .7, J_['PLUG'], .08, .12)
    v.add(v.rodx(0, 0, J_['SHANK_R'], J, J + 3.4, .05))


def ribbed(v, x0, x1, r, p, y=0, z=0, deep=.55, w=.5):
    """A tube in ribs."""
    n = int((x1 - x0) / p)
    rr = np.hypot(v.Y - np.float32(y), v.Z - np.float32(z))
    f = np.abs(((v.X - np.float32(x0)) / p) % 1 - .5) * p
    v.add(full(v, np.minimum(np.minimum(np.float32(r - deep) + np.float32(deep) * ss(-.12, .12, f - (p / 2 - w / 2 * p)) if False else np.float32(r) - np.float32(deep) * (f < p * (.5 - w / 2)) - rr, 9), np.minimum(v.X - np.float32(x0), np.float32(x0 + n * p) - v.X))), .0)


def fin(v, x0, x1, r, p, y=0, z=0, deep=.6, w=.55):
    """Ribs one by one, each with a soft edge."""
    v.add(v.rodx(y, z, r - deep, x0, x1, .06))
    x = x0
    while x + p * w <= x1 + .01:
        v.add(v.rodx(y, z, r, x, x + p * w, .12), .06)
        x += p


def barrel():
    """Its own: three, one over the other, silver and ribbed, in one black plate at the mouth. The middle one is the one that matters."""
    M = J + 32.0
    v = vol((J - 2.1, M - 3.4), (-4.4, 4.4), (-8.0, 7.6), .054)
    plug(v)
    v.add(v.rodx(0, 0, 3.4, J + 3.2, J + 5.4, .2))
    fin(v, J + 5.4, M - 4.0, 4.05, 1.85, deep=.85)
    v.cut(v.rodx(0, 0, 2.35, J + 4, 99), .08)
    t = vol((J + 5.0, M - 3.4), (-2.4, 2.4), (3.2, 8.2), .046)                                          # over it
    fin(t, J + 7.0, M - 4.0, 2.05, 1.25, z=5.75, deep=.45), t.add(t.rodx(0, 5.75, 1.75, J + 5.6, J + 8.0, .25)), t.add(t.box((J + 6.0, J + 8.2), (-.9, .9), (3.5, 5.7), .2), .2)
    u = vol((J + 5.0, M - 3.4), (-2.6, 2.6), (-8.4, -3.0), .046)                                        # and under it, black
    fin(u, J + 7.0, M - 4.0, 2.15, 2.6, z=-5.85, deep=.40, w=.72), u.add(u.rodx(0, -5.85, 1.85, J + 5.6, J + 8.0, .25)), u.add(u.box((J + 6.0, J + 8.2), (-.9, .9), (-5.7, -3.4), .2), .2)
    f = vol((M - 4.6, M + .1), (-5.3, 5.3), (-8.7, 8.5), .050)                                          # the plate that holds the three
    f.add(f.rodx(0, 0, 4.95, M - 4.4, M - .3, .35)), f.add(f.rodx(0, 5.75, 2.55, M - 4.4, M - .9, .3), .5), f.add(f.rodx(0, -5.85, 2.65, M - 4.4, M - .9, .3), .5)
    f.add(f.rodx(0, 0, 4.45, M - 1.2, M, .20), .1)
    f.cut(f.rodx(0, 0, 2.35, -99, 99), .06), f.cut(f.rodx(0, 0, lambda x: 2.35 + 1.45 * ss(M - 2.9, M - .2, x), M - 3.0, 99), .08)
    f.cut(f.rodx(0, 5.75, 1.05, M - 3.0, 99), .12), f.cut(f.rodx(0, -5.85, 1.15, M - 3.0, 99), .12)
    for k in range(10):
        a = math.radians(36 * k + 18)
        f.cut(f.capsule((M - 2.4, 4.1 * math.sin(a), 4.1 * math.cos(a)), (M - 2.4, 9 * math.sin(a), 9 * math.cos(a)), .48), .09)
    g = turned([(M - 8.0, 0), (M - 7.9, 1.2), (M - 7.2, 2.0), (M - 6.6, 2.34), (M - 8.6, 2.34), (M - 8.6, 0)], n=44)
    return dict(ribs=v.mesh(), over=t.mesh(), under=u.mesh(), mouth=f.mesh(), lens=g)


def front_post(x=29.6, foot=8.75):
    """On the canopy's far end, so that every barrel can go on and off under it."""
    v = vol((x - 1.9, x + 1.9), (-1.2, 1.2), (foot - .7, EYE + .7), .028)
    v.add(v.plate(fil([(x - 1.7, foot - .6), (x + 1.7, foot - .6), (x + .6, EYE - .7), (x - .3, EYE - .7)], (.05, .05, .4, .2)), .72, r=.10))
    v.add(v.box((x - .1, x + .4), (-.18, .18), (EYE - 1.0, EYE), .05))
    for s in both:
        v.add(v.plate(fil([(x - .4, EYE - 1.0), (x + .6, EYE - 1.0), (x + .4, EYE + .45), (x - .1, EYE + .45)], .14), .15, r=.05, y=s * .62), .05)
    if EYE - foot > 2.8:
        v.cut(v.rody(x, foot + .9, .46, -9, 9), .07)
    return v


def barrel_long():
    """One, as long as an arm, four fins and a glass at the end of it."""
    M = J + 46.0
    v = vol((J - 2.1, M + .1), (-4.7, 4.7), (-4.7, 4.7), .056)
    plug(v)
    v.add(lathe(v, [(J + 3.2, 3.5), (J + 5.0, 3.5), (J + 5.3, 2.9), (M - 6.0, 2.75), (M - 5.7, 3.7), (M - .4, 3.7), (M, 3.5)], .14))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        s, c = math.sin(a), math.cos(a)
        u, w = v.Y * np.float32(c) - v.Z * np.float32(s), v.Y * np.float32(s) + v.Z * np.float32(c)
        top = np.interp(v.x, [J + 5, J + 8, M - 9, M - 5.6], [3.2, 4.5, 4.2, 3.3]).astype(np.float32)[:, None, None]
        v.add(full(v, np.minimum(np.minimum(.42 - np.abs(u), top - w), np.minimum(np.minimum(v.X - np.float32(J + 5), np.float32(M - 5.6) - v.X), w - 1))), .15)
        for i in range(9):
            v.cut(full(v, np.minimum(.52 - np.hypot(v.X - np.float32(J + 9.2 + i * 3.1), w - 3.55), 1 - np.abs(u))), .08)
    v.cut(v.rodx(0, 0, 2.2, J + 5, 99), .08), v.cut(v.rodx(0, 0, lambda x: 2.2 + 1.0 * ss(M - 2.6, M, x), M - 2.7, 99), .08)
    for i in range(3):
        line_round(v, M - 4.6 + i * 1.3, 3.7, .13, .18)
    g = turned([(M - 6.0, 0), (M - 5.9, 1.2), (M - 5.2, 1.9), (M - 4.6, 2.19), (M - 6.6, 2.19), (M - 6.6, 0)], n=44)
    return dict(ribs=v.mesh(), lens=g)


def barrel_short():
    """An iron flower: six petals, open, the glass bare in the middle of them."""
    M = J + 19.0
    v = vol((J - 2.1, M + .1), (-6.9, 6.9), (-6.9, 6.9), .056)
    plug(v)
    v.add(lathe(v, [(J + 3.2, 3.6), (J + 7.0, 3.6), (J + 8.6, 4.2)], .2))
    a = np.arctan2(v.Y, v.Z)
    r = np.hypot(v.Y, v.Z)
    s = np.abs(((a / (2 * math.pi) * 6 + .5) % 1) - .5) * 2 * math.pi / 6                                # how far round from a petal's middle
    out_ = np.interp(v.x, [J + 7, J + 9, J + 13, J + 17, M], [3.6, 4.4, 5.3, 6.2, 6.7]).astype(np.float32)[:, None, None]
    wide = np.interp(v.x, [J + 7, J + 10, J + 15, M - 1.2, M], [.52, .44, .36, .16, .0]).astype(np.float32)[:, None, None]
    v.add(full(v, np.minimum(np.minimum(out_ - r, r - (out_ - .75)), np.minimum((wide - s) * r, np.minimum(v.X - np.float32(J + 6.4), np.float32(M) - v.X)))), .15)
    v.cut(v.rodx(0, 0, 2.4, J + 5.0, 99), .10)
    for k in range(6):
        t = math.radians(60 * k)
        for x, q in ((J + 10.6, .46), (J + 13.2, .38)):
            v.cut(v.capsule((x, 3 * math.sin(t), 3 * math.cos(t)), (x, 9 * math.sin(t), 9 * math.cos(t)), q), .07)
    g = turned([(J + 8.2, 0), (J + 8.2, 2.38), (J + 9.4, 2.38), (J + 10.6, 2.0), (J + 11.5, 1.2), (J + 11.9, 0)], n=44)
    return dict(ribs=v.mesh(), lens=g)


# ================================================================ front ends
def ringplate(v, x1=1.6):
    v.add(v.rodx(0, 0, J_['OUT'], J, J + x1, .12))
    for k in range(6):
        a = math.radians(60 * k)
        v.add(v.rodx(4.9 * math.sin(a), 4.9 * math.cos(a), .36, J - 1.0, J + .3, .08))


def ringbolts(x=1.62):
    return join([B.at(B.at(B.screw(.40, 'hex', 17 * k), (0, 0, 0), (0, 0, 90)), (J + x, 4.92 * math.sin(math.radians(60 * k + 30)), 4.92 * math.cos(math.radians(60 * k + 30)))) for k in range(6)])


def front():
    """The drawing's two black towers: grey plates on their flanks, brass down their edges, an electrode bent inward from each."""
    v = vol((J - 1.1, J + 27.6), (-10.6, 10.6), (-5.9, 6.6), .060)
    ringplate(v)
    for s in both:
        X = v.X - np.float32(J)
        mid = np.interp(v.x, [J, J + 3, J + 20, J + 27], [6.6, 7.6, 7.9, 7.3]).astype(np.float32)[:, None, None]
        hz = np.interp(v.x, [J, J + 3.5, J + 18, J + 27.2], [3.4, 5.4, 4.9, 3.0]).astype(np.float32)[:, None, None]
        y, z = s * v.Y - mid, np.abs(v.Z - .3)
        sec = np.minimum(np.minimum(2.05 - np.abs(y), hz - z), (2.05 + hz - 1.4 - np.abs(y) - z) * np.float32(q_))
        v.add(v.meet(full(v, sec), full(v, np.minimum(X - .1, 27.2 - X)), .25), .15)
        v.add(v.box((J + .2, J + 2.6), sorted((s * 3.6, s * 7.2)), (-2.6, 3.0), .4), .4)
        e = v.side(fil([(J + 4.0, 3.6), (J + 21.0, 3.0), (J + 24.2, .8), (J + 23.0, -2.3), (J + 5.2, -3.2), (J + 4.0, -2.0)], .4))
        v.cut(full(v, np.minimum(e[:, None, :], y - 1.88)), .06)
        for i in range(4):                                                                          # the set's holes, inward: green shows on the inside of them
            v.cut(v.rody(J + 7.2 + i * 3.9, .3, 1.02, *sorted((s * 4.0, s * 7.1))), .13)
    v.cut(v.rodx(0, 0, J_['IN'], -99, 99), .10)
    v.cut(v.rodx(0, 0, 5.35, J + 2.6, 99), .15)
    w = vol((J + 3.6, J + 24.8), (7.6, 10.6), (-3.8, 4.2), .040)
    P = fil([(J + 4.3, 3.35), (J + 20.8, 2.78), (J + 23.8, .7), (J + 22.8, -2.05), (J + 5.3, -2.9), (J + 4.3, -1.9)], .35)
    e = w.side(P)
    mid = np.interp(w.x, [J, J + 3, J + 20, J + 27], [6.6, 7.6, 7.9, 7.3]).astype(np.float32)[:, None, None]
    w.add(w.meet(full(w, e[:, None, :]), full(w, np.minimum(np.minimum(w.Y - mid - 1.6, mid + 2.42 - w.Y), 9)), .14))
    w.cut(full(w, np.minimum(.07 - np.abs(e - .70)[:, None, :], w.Y - mid - 2.30)), .02)
    m = w.mesh()
    pl = join([m, B.at(m, mirror=True)])
    sc = []
    for x, z in ((J + 6.0, 1.9), (J + 21.6, .4), (J + 12.8, -1.4)):
        y = float(np.interp(x, [J, J + 3, J + 20, J + 27], [6.6, 7.6, 7.9, 7.3])) + 2.40
        sc.append(B.both(B.screw(.52, 'slot', 25 * x), (x, -y, z)))
    st, el, tp = [], [], []
    for s in both:
        for i in range(18):                                                                         # brass down the top edge
            x = J + 3.8 + i * 1.12
            mid, hz = (float(np.interp(x, [J, J + 3, J + 20, J + 27], q)) for q in ([6.6, 7.6, 7.9, 7.3], [3.4, 5.4, 4.9, 3.0])) if False else (float(np.interp(x, [J, J + 3, J + 20, J + 27], [6.6, 7.6, 7.9, 7.3])), float(np.interp(x, [J, J + 3.5, J + 18, J + 27.2], [3.4, 5.4, 4.9, 3.0])))
            for d in (.62, -.62):
                st.append(turned([(x, 0), (x, .26), (x + .70, .26), (x + .70, 0)], (0, s * (mid + d * 1.05), .3 + hz - .02), 'x', 10))
        el.append(B.tube(spline([(J + 25.6, s * 7.4, .3), (J + 28.6, s * 7.5, .3), (J + 30.6, s * 6.5, .3), (J + 31.2, s * 4.9, .3)], 10), np.interp(np.linspace(0, 1, 31), [0, .5, 1], [.95, .70, .46]), 18))
        el += [turned([(J + 27.2 + i * .7, .7), (J + 27.2 + i * .7, 1.22), (J + 27.5 + i * .7, 1.22), (J + 27.5 + i * .7, .7)], (0, s * 7.45, .3), 'x', 24) for i in range(3)]
        t = turned([(-.62, 0), (-.5, .42), (0, .62), (.5, .42), (.62, 0)], (0, 0, 0), 'x', 20)
        tp.append(((t[0] + (J + 31.25, s * 4.55, .3)).astype(np.float32), t[1], t[2]))
    g = []
    for s in both:
        mid = 7.4
        g.append(B.at(turned([(J + 5.4, 0), (J + 5.4, 1.35), (J + 20.6, 1.35), (J + 20.6, 0)], (0, 0, .3), 'x', 24), (0, s * mid, 0)))
    return dict(towers=v.mesh(), plates=pl, pscrews=join(sc), brassedge=join(st), electrodes=join(el), tips=join(tp), tubes=join(g), ringbolts=ringbolts())


def front_bar():
    """No towers: a bar out to each side and up, two wide handles to swing it by."""
    v = vol((J - 1.1, J + 5.6), (-12.6, 12.6), (-6.4, 6.4), .054)
    ringplate(v, 2.2)
    for s in both:
        v.add(v.box((J + .2, J + 2.2), sorted((s * 4.2, s * 7.2)), (-1.9, 1.9), .3), .3)
        for z in (-1, 1):
            P = [(J + 1.3, s * 6.6, z * 1.2), (J + 2.4, s * 9.4, z * 4.1), (J + 2.6, s * 10.6, z * 4.8)]
            for a, b in zip(P, P[1:]):
                v.add(v.capsule(a, b, .92), .2)
            v.add(full(v, v.meet(full(v, 1.55 - np.hypot(v.X - np.float32(J + 2.6), v.Y - np.float32(s * 10.6))), full(v, .62 - np.abs(v.Z - np.float32(z * 4.8))), .2)), .2)
    v.cut(v.rodx(0, 0, J_['IN'], -99, 99), .10)
    g = []
    for s in both:
        w = vol((J + .6, J + 4.6), (s * 10.6 - 2.0, s * 10.6 + 2.0), (-4.5, 4.5), .036)
        r = np.hypot(w.X - np.float32(J + 2.6), w.Y - np.float32(s * 10.6))
        prof = np.interp(w.z, [-4.3, -2, 1, 4.3], [1.45, 1.62, 1.50, 1.62]).astype(np.float32)[None, None, :]
        w.add(w.meet(full(w, prof - r), full(w, 4.25 - np.abs(w.Z)), .15))
        for i in range(8):
            w.cut(full(w, np.minimum(.15 - np.abs(w.Z - np.float32(-3.5 + i)), r - prof + .15)), .06)
        g.append(w.mesh())
    return dict(yoke=v.mesh(), grips=join(g), ringbolts=ringbolts(2.22))


def front_cage():
    """Four bars round the barrel and a hoop at the end: to lean it on a wall with."""
    x1 = J + 24.0
    v = vol((J - 1.1, x1 + .1), (-7.4, 7.4), (-7.4, 7.4), .062)
    ringplate(v, 1.8)
    r = np.hypot(v.Y, v.Z)
    for a, b, q in ((J + 11.4, J + 13.0, 7.0), (x1 - 2.0, x1, 7.1)):
        v.add(v.meet(full(v, np.minimum(np.float32(q) - r, r - np.float32(q - .85))), full(v, np.minimum(v.X - np.float32(a), np.float32(b) - v.X)), .2))
    for k in range(4):
        t = math.radians(45 + 90 * k)
        s, c = math.sin(t), math.cos(t)
        v.add(v.capsule((J + .9, 5.0 * s, 5.0 * c), (J + 4.6, 6.6 * s, 6.6 * c), .78), .25), v.add(v.capsule((J + 4.6, 6.6 * s, 6.6 * c), (x1 - .9, 6.6 * s, 6.6 * c), .72), .15)
    v.cut(v.rodx(0, 0, J_['IN'], -99, J + 3), .10)
    w = []
    for k in range(4):
        t = math.radians(45 + 90 * k)
        for i in range(7):                                                                          # wire wound on, for the hand
            x = J + 5.8 + i * .72
            a = np.linspace(0, 2 * math.pi, 26, endpoint=False)
            w.append(B.tube(np.c_[x + .10 * np.sin(a), 6.6 * math.sin(t) + .98 * np.cos(a), 6.6 * math.cos(t) + .98 * np.sin(a)], .30, 8, close=True))
    return dict(yoke=v.mesh(), wrap=join(w), ringbolts=ringbolts(1.82))


# ================================================================ what stands behind it
def capplate(v, x):
    v.add(v.rodx(0, 0, J_['CAP'], x, BACK, .10)), line_round(v, BACK - .5, J_['CAP'], .07, .11)
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.add(full(v, np.minimum(.17 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.minimum(np.float32(BACK + .3) - v.X, v.X - np.float32(BACK - 1)))))
    v.cut(v.rodx(0, 0, .70, BACK - .3, 99), .05)


def loop_(v, P, w, r=.35):
    L = np.array(P, float)
    L = np.vstack([np.linspace(a, b, 14, endpoint=False) for a, b in zip(L, L[1:])] + [L[-1:]])
    v.add(v.plate(L, np.interp(v.z, [-16, -3, 3], [1.5, 1.7, 2.2]).astype(np.float32)[None, :] * np.ones((len(v.x), 1), np.float32), r=r, width=w), .25)


def stock():
    """The drawing's: the loop comes down behind his hand and forward under it."""
    v = vol((BACK - 6.2, 7.0), (-2.9, 2.9), (-16.0, 3.4), .044)
    capplate(v, BACK - 1.6)
    loop_(v, [(BACK - 1.6, .2), (BACK - 3.6, -1.0), (BACK - 4.4, -3.6), (BACK - 3.4, -12.6), (BACK - 1.6, -14.4), (4.6, -14.4), (6.3, -12.6), (6.5, -9.8)], 2.1)
    for i in range(5):
        v.cut(v.rody(BACK - 4.15 + .11 * i * 1.75, -4.4 - i * 1.75, .50, -9, 9), .10)
    for s in both:
        v.cut(v.capsule((BACK + .8, s * 1.72, -14.4), (3.4, s * 1.72, -14.4), .28), .07)
    v.cut(v.rodx(0, 0, .70, BACK - .3, BACK + 1), .05)
    q = vol((BACK - 5.9, BACK - 2.2), (-1.9, 1.9), (-12.4, -3.6), .034)                                  # ribbed rubber where it meets him
    for i in range(8):
        z = -4.4 - i * 1.02
        x = BACK - 4.4 + (-3.6 - z) * .111 - .95
        q.add(q.box((x - .38, x + .55), (-1.62, 1.62), (z - .34, z + .34), .16))
    return dict(loop=v.mesh(), ribsback=q.mesh(), capbolts=join([B.both(B.screw(.28, 'hex', 20), (BACK - 1.05, -2.56, .0))]))


def stock_shoulder():
    """Two flat bars, a wide padded yoke, white like the canopy."""
    v = vol((-37.0, BACK + .35), (-4.4, 4.4), (-9.6, 4.4), .052)
    capplate(v, BACK - 1.8)
    d = v.side(fil([(BACK - .8, 2.4), (BACK - 6, 2.6), (-31.8, 3.4), (-35.0, 2.6), (-36.0, -7.6), (-34.2, -8.8), (-30.0, -7.4), (-20.5, -3.2), (BACK - .8, -2.4)], (.1, .6, .8, .8, .8, .8, 1.5, 1.2, .1)))
    h = np.interp(v.x, [-36, -30, -18, BACK]).astype(np.float32) if False else np.interp(v.x, [-36, -30, -18, BACK - 1], [3.4, 3.2, 2.3, 2.3]).astype(np.float32)[:, None]
    v.add(v.plate(d, (h * (.72 + .28 * np.clip(d / 1.0, 0, 1))).astype(np.float32), r=.10))
    v.cut(v.plate(fil([(-19.4, .9), (-30.6, 1.2), (-31.6, -5.3), (-29.6, -5.5), (-20.4, -1.5)], .6), 9, r=0), .18)
    for i in range(6):
        x = BACK - 4.0 - i * 2.0
        v.cut(full(v, np.minimum(np.minimum(.32 - np.abs(v.X - np.float32(x)), v.Z - 1.95), 9)), .07)
    p = vol((-39.0, -34.4), (-4.0, 4.0), (-9.8, 3.6), .046)
    X = p.X - np.interp(p.z, [-9, -3, 3], [-37.0, -36.5, -35.7]).astype(np.float32)[None, None, :] - .045 * p.Y ** 2 * 0
    p.add(p.meet(full(p, .95 - np.abs(X)), full(p, rounded(p, 3.7, -9.2, 3.0, 1.3)[0:1] * np.ones((len(p.x), 1, 1), np.float32)), .45))
    for i in range(7):
        z = 1.6 - i * 1.65
        p.cut(full(p, np.minimum(np.minimum(.18 - np.abs(p.Z - np.float32(z)), -X - .74), 3.1 - np.abs(p.Y))), .07)
    return dict(shoulder=v.mesh(), pad=p.mesh(), capbolts=join([B.both(B.screw(.28, 'hex', 20), (BACK - 1.05, -2.56, .0))]))


def stock_none():
    v = vol((BACK - 3.4, BACK + .35), (-2.9, 2.9), (-2.9, 2.9), .032)
    t = np.interp(v.x, [BACK - 3.2, BACK - 1.4, BACK], [.62, 1, 1]).astype(np.float32)
    v.add(v.meet(facets(v, [(d * t, a, c) for d, a, c in octagon(2.62, -2.62, 2.62, 1.2)]), full(v, np.minimum(v.X - np.float32(BACK - 3.2), np.float32(BACK - .8) - v.X)), .18))
    capplate(v, BACK - 1.4)
    for i in range(3):
        v.cut(full(v, np.minimum(np.minimum(.22 - np.abs(v.Z - np.float32(-.8 + i * .8)), 1.1 - np.abs(v.Y)), np.float32(BACK - 2.6) - v.X)), .06)
    return dict(end=v.mesh(), capbolts=join([B.both(B.screw(.28, 'hex', 20), (BACK - 1.0, -2.58, 0))]))


# ================================================================ sights
def sole(v, tall=.50):
    v.add(v.box((T0 - J_['FOOT_L'] / 2, T0 + J_['FOOT_L'] / 2), (-J_['FOOT_W'], J_['FOOT_W']), (LAND, LAND + tall), .08))


def feet():
    return join([B.both(B.screw(.24, 'hex', 30 * i), (T0 + a, -1.16, LAND + .26)) for i, a in enumerate((-1.85, 1.85))])


def sight():
    """The black crest the drawing has over the white: a comb of teeth with a gap in the middle."""
    v = vol((T0 - 2.5, T0 + 2.5), (-3.0, 3.0), (LAND - .05, EYE + .9), .030)
    sole(v)
    v.add(v.plate(fil([(T0 - 2.0, LAND + .3), (T0 + 2.0, LAND + .3), (T0 + .6, EYE - .5), (T0 - .9, EYE - .5)], .3), 1.0, r=.14), .10)
    v.add(v.box((T0 - 1.1, T0 + .8), (-2.7, 2.7), (EYE - 1.45, EYE - .55), .2), .15)
    for i in range(3):
        for s in both:
            v.add(v.plate(fil([(T0 - .95, EYE - 1.0), (T0 + .65, EYE - 1.0), (T0 + .25, EYE + .5 - .22 * i), (T0 - .6, EYE + .5 - .22 * i)], .15), .24, r=.07, y=s * (.78 + i * .78)), .05)
    v.cut(v.rody(T0 - .1, LAND + 1.05, .42, -9, 9), .07)
    return dict(base=v.mesh(), tscrews=feet())


def sight_ghost():
    v = vol((T0 - 2.5, T0 + 2.5), (-2.4, 2.4), (LAND - .05, EYE + 2.1), .028)
    sole(v)
    v.add(v.plate(fil([(T0 - 1.9, LAND + .3), (T0 + 1.9, LAND + .3), (T0 + .6, EYE - 1.5), (T0 - .6, EYE - 1.5)], .15), .8, r=.10), .12)
    a, b = np.abs(v.Y), np.abs(v.Z - np.float32(EYE))
    h = np.maximum(b, a * np.float32(.866) + b * np.float32(.5))                                       # six-sided, like everything on it
    v.add(v.meet(full(v, np.minimum(1.90 - h, h - 1.32)), full(v, .50 - np.abs(v.X - np.float32(T0))), .10), .08)
    return dict(base=v.mesh(), tscrews=feet())


def sight_dot():
    v = vol((T0 - 3.4, T0 + 3.8), (-2.3, 2.3), (LAND - .05, EYE + 2.2), .031)
    sole(v)
    v.add(v.box((T0 - 1.9, T0 + 1.9), (-.95, .95), (LAND + .3, EYE - 1.3), .14), .10)
    for x in (T0 - 1.7, T0 + 1.9):
        v.add(v.rodx(0, EYE, 2.0, x - .45, x + .45, .12), .06)
    v.add(lathe(v, [(T0 - 3.1, 1.78), (T0 - 2.6, 1.86), (T0 - 2.5, 1.70), (T0 + 2.7, 1.70), (T0 + 3.0, 1.95), (T0 + 3.6, 1.95)], .08, EYE), .04)
    v.cut(v.rodx(0, EYE, 1.48, -99, 99), .05), v.cut(v.rody(T0, LAND + .82, .30, -9, 9), .05)
    v.add(full(v, np.minimum(np.minimum(.66 - np.hypot(v.X - np.float32(T0 + .1), v.Y), v.Z - np.float32(EYE + 1.5)), np.float32(EYE + 2.1) - v.Z)), .05)
    v.cut(full(v, np.minimum(np.minimum(.08 - np.abs(v.Y), .48 - np.abs(v.X - np.float32(T0 + .1))), v.Z - np.float32(EYE + 2.0))), .02)
    return dict(base=v.mesh(), tscrews=feet())


def pane():
    a, z, x = np.linspace(0, 2 * math.pi, 49)[:-1], EYE - LAND, .5
    disc = lambda r, x: (np.vstack([[(x, 0, z)], np.c_[np.full(48, x), r * np.cos(a), z + r * np.sin(a)]]).astype(np.float32), np.array([(0, i + 1, (i + 1) % 48 + 1) for i in range(48)]))
    return dict(glass=disc(1.47, x), cross=disc(.09, x - .03))


# ================================================================
def _win(k):
    t0, t = math.radians(22.5), math.radians(45 * (k - 1) + 22.5)
    return ['window1', [1, 0, 0, 0, 1, 0, 0, 0, 1], [2.45 * (math.sin(t) - math.sin(t0)), 0, 2.45 * (math.cos(t) - math.cos(t0))]]


SAME = {'window%d' % k: _win(k) for k in range(2, NC + 1)}
HUNG = hangs.titan()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(hull=26000, canopy=20000, post=1600, dial=400, screenbars=16, spine=9000, block=2600, slit=400, keystone=2200, cheek=4500, tread=11000, bolts=4200, stitches=900, lampblock=2200, lamps=400, pads=5500, grip=11000, guard=2000, trigger=1500, core=300, hoops=600, wheel=13000, **{'window%d' % k: 120 for k in range(1, NC + 1)})
ALL = dict(
    body=(body, None, BODY, dict(core=.6, hoops=.6, window1=1.5), SAME),
    barrel=(barrel, 'barrel', dict(ribs=14000, over=9000, under=7000, mouth=10000, lens=350), {}),
    barrel_long=(barrel_long, 'barrel', dict(ribs=17000, lens=350), {}),
    barrel_short=(barrel_short, 'barrel', dict(ribs=15000, lens=350), {}),
    front=(front, 'front', dict(towers=16000, plates=3600, pscrews=1800, brassedge=2400, electrodes=2400, tips=300, tubes=200, ringbolts=900), dict(tubes=.6)),
    front_bar=(front_bar, 'front', dict(yoke=11000, grips=8000, ringbolts=900), {}),
    front_cage=(front_cage, 'front', dict(yoke=13000, wrap=9000, ringbolts=900), dict(wrap=.8)),
    stock=(stock, 'stock', dict(loop=12000, ribsback=3500, capbolts=300), {}),
    stock_shoulder=(stock_shoulder, 'stock', dict(shoulder=13000, pad=5000, capbolts=300), {}),
    stock_none=(stock_none, 'stock', dict(end=5000, capbolts=300), {}),
    sight=(sight, 'top', dict(base=7500, tscrews=600), {}),
    sight_ghost=(sight_ghost, 'top', dict(base=6500, tscrews=600), {}),
    sight_dot=(sight_dot, 'top', dict(base=9000, tscrews=600), {}))
INSIDE = dict(body=dict(hull='((np.hypot(y, z) < 4.6) & (x > 23.5) & (x < 36)) | ((np.hypot(x-17.0, z+2.6) < 4.2) & (y > 1.2) & (y < 6.9))', canopy='z < 3.6'), barrel=dict(ribs='np.hypot(y,z) < 2.4', mouth='(np.hypot(y,z) < 2.4) & (x < 27)'), barrel_long=dict(ribs='(np.hypot(y,z) < 2.25) & (x < 40)'))
PANES = dict(sight_dot=pane)
HID = ()
_c = (26.0, 0, -1.6)
CAMS = dict(all=((.30, 1, .30), (24.0, 0, -2.0), 142, 0, .46), hero=((.30, 1, .34), (26.0, 0, -1.8), 118, 0, .46), right=((-.36, -1, .34), (26.0, 0, -1.8), 118, 0, .46), eye=((-1, .22, .55), (14.0, 0, 1.0), 76, 0, .60), close=((-.55, 1, .50), (16.0, 0, 0), 56, 0, .56), port=((-.55, -1, .45), (18, -1, -1.0), 56, 0, .56), mouth=((1, .55, .28), (58, 0, 0), 74, 0, .56))
STAGE = 'dict(fstop=16,wall=100,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_short=('barrel_short', 'front_bar', 'stock_none', 'sight_dot'), whole_long=('barrel_long', 'front_cage', 'stock_shoulder', 'sight_ghost'))

if __name__ == '__main__':
    sections.run(globals())
