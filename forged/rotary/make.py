"""Weapons of Saturn's Rotary Cannon, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Its drawings: VLCNA0 / VLCSB0 (from behind and above: two bright drums one ahead of the other, each cut into round-headed arches with a barrel in every arch, three rings between them; his left hand down on a thick grey bar that lies
right across; everything nearer him black and ribbed; at the right a black chute with bright slats going down), RCLDD0 (long brass on a belt, handed in from the right), MNIGA0 (from the side: a brown-panelled housing, an upright on top of
it, a hook at the back, a wide clamp half way along the barrels and two rings at the end). Sizes: a six-barrelled 7.62 of this kind is 80 cm; this is 98 with its hook. Rounds of 7.62 x 51, life size. A hundred and twenty in the box.
x = 0 at the trigger, z = 0 on the axle, y to its left, cm. The barrel that fires is the one at the top. Joints: ../tools/joints.py (ROTARY).

What is its own and why:
  arches     the two bright drums, scalloped so that each barrel lies in an arch: they flash as they go round.
  motor      its red copper windings turn behind round holes in the housing: this set's holes, this set's red.
  band       the housing has cracked, and somebody shrank a wagon's iron tyre round it and pulled it up with a bolt.
  box        round holes in its back: a hundred and twenty caps looking at him, fewer and fewer.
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
from joints import ROTARY as J_  # noqa: E402
from shapes import ROUGH, both, fat, fil, full, hole, holes, knurl, lathe, line_round, rifled, rounded, ss, vol  # noqa: E402

BACK, J, MUZZLE = -12.0, 30.0, 72.0
R, RB = 3.75, 1.08                               # the ring the barrels stand on, and a barrel
HR, LAND, EYE = 6.0, 7.0, 9.30                   # the housing, the flat its sight stands on, the line of sight, clear of every handle
FX, T0 = 20.4, 3.4
AT = dict(barrel=(J, 0, 0), front=(FX, 0, 0), stock=(BACK, 0, 0), top=(T0, 0, LAND))
COUNTER = dict(look='Number in the Gun', at=(-6.85, 0, 7.02), size=1.50, says='120', face=((-8.35, 6.20), (-5.35, 7.90), 4.3), why='a machine this size has an instrument on its back: a wide black glass in the steel, three figures, under his eye all the time')
SIX = dict(k=1.0, d=3, left=(3.0, 4.0), metal=((-8.35, 6.20), (-5.35, 7.90), 4.3), plate=(-5.0, 11.4, 4.2), side=(26.5, .3, 3.6, 1.6), tube=(-3.0, 6.6, 5.05, .42), arc=(10.0, .9, 24))
way = lambda k, r=R, n=6: (r * math.sin(2 * math.pi * k / n), r * math.cos(2 * math.pi * k / n))
CASE, LONG = .60, 5.12
BX, BY, BZ = (6.6, 15.4), (-10.4, .6), (-20.6, -9.6)          # its box
RX = 7.0                                                    # where a round's base is


def drum(v, x0, x1, r, e=.1):
    return v.rodx(0, 0, r, x0, x1, e)


# ================================================================ the body
def housing():
    v = vol((BACK - .1, J + .1), (-6.9, 6.9), (-6.9, 8.3), .046)
    v.add(lathe(v, [(BACK, 5.2), (BACK + .9, 5.95), (-4.0, HR), (-3.8, 6.25), (-3.0, 6.25), (-2.8, HR), (17.3, HR), (17.3, 5.98), (23.5, 5.98), (23.5, 6.30), (24.4, 6.72), (28.6, 6.72), (J - .25, 6.42)], .08))
    v.add(v.box((T0 - 2.55, T0 + 2.55), (-1.45, 1.45), (4.0, LAND), .10), .35)                         # the flat for the sight
    v.add(v.box((BACK + 1.6, -4.4), (-2.75, 2.75), (3.5, 6.1), .4), .5)
    counters.cut(v, COUNTER, rim=.26, up=.18, deep=2.0)
    for k in range(9):                                                                             # ribs along it, over the top: the black drum of a motor
        a = math.radians(-72 + 18 * k)
        if abs(a) < .4:
            continue
        v.add(v.capsule((7.6, 5.98 * math.sin(a), 5.98 * math.cos(a)), (16.0, 5.98 * math.sin(a), 5.98 * math.cos(a)), .26), .08)
    v.cut(v.rodx(0, 0, 5.15, BACK + 1.8, 26.4, .1))                                                   # hollow: the motor is in it
    v.cut(v.rodx(0, 0, J_['HUB'] - .55, 26.0, 99), .06)
    v.cut(v.rodx(0, 0, J_['HUB'] + .06, J - 1.75, 99), .08)
    for i in range(3):                                                                              # the set's holes, three a side and one low: the red copper goes round behind them
        for s in both:
            hole(v, -.9 + i * 3.05, s * 82, 1.08, 3, .14)
    for i in range(2):
        for s in both:
            hole(v, .62 + i * 3.05, s * 110, .72, 3, .12)
    for x in (24.9, 28.0):
        line_round(v, x, 6.72, .08, .12)
    for k in range(12):                                                                             # the nose's rim, bolted through
        a = math.radians(15 + 30 * k)
        v.cut(full(v, np.minimum(.42 - np.hypot(v.Y - np.float32(6.02 * math.sin(a)), v.Z - np.float32(6.02 * math.cos(a))), v.X - np.float32(J - .62))), .05)
    # its back: a sunk, finished face
    v.cut(v.rodx(0, 0, 4.35, -99, BACK + .22), .06)
    v.cut(full(v, np.minimum(.13 - np.abs(np.hypot(v.Y, v.Z) - np.float32(3.1)), np.float32(BACK + .42) - v.X)), .04)
    v.add(v.rodx(0, 0, 1.15, BACK - .02, BACK + 1.0, .12), .08)
    for k in range(6):
        a = math.radians(60 * k + 30)
        v.cut(full(v, np.minimum(.36 - np.hypot(v.Y - np.float32(3.72 * math.sin(a)), v.Z - np.float32(3.72 * math.cos(a))), np.float32(BACK + .85) - v.X)), .05)
    # where the band has been, before the band: a crack that runs out from under it
    P = [(9.0, -68), (10.6, -61), (11.3, -66), (13.0, -58), (14.2, -63), (16.4, -55)]
    for (a, b), (c, d) in zip(P, P[1:]):
        for s in both:
            A, D = math.radians(b * s + (180 if False else 0)), math.radians(d * s)
            v.cut(v.capsule((a, 6.05 * math.sin(A), 6.05 * math.cos(A)), (c, 6.05 * math.sin(D), 6.05 * math.cos(D)), .10))
    return v.mesh()


def post():
    """The front sight: on the nose, between two ears."""
    x = 26.4
    v = vol((x - 2.0, x + 1.6), (-1.25, 1.25), (6.3, EYE + .75), .024)
    v.add(v.plate(fil([(x - 1.7, 6.5), (x + 1.4, 6.5), (x + .9, 7.6), (x + .5, EYE - .7), (x - .5, EYE - .7), (x - 1.0, 7.6)], (.05, .05, .5, .1, .1, .5)), .95, r=.12))
    v.cut(v.rody(x, 7.55, .36, -9, 9), .06)
    v.cut(v.box((-99, 99), (-.42, .42), (EYE - 1.25, 99), .10), .05)
    for s in both:
        v.add(v.plate(fil([(x - .5, EYE - 1.0), (x + .5, EYE - 1.0), (x + .34, EYE + .30), (x - .1, EYE + .62), (x - .4, EYE + .35)], .12), .15, r=.05, y=s * .72), .05)
    v.cut(v.rodx(0, 0, 6.66, -99, 99))
    p = turned([(EYE - 1.4, 0), (EYE - 1.4, .16), (EYE - .5, .15), (EYE, .12), (EYE, 0)], (0, 0, 0), 'x', 20)
    return join([v.mesh()]), (np.c_[p[0][:, 1] + x, p[0][:, 2], p[0][:, 0]].astype(np.float32), p[1], p[2])


def nosebolts():
    out = []
    for k in range(12):
        a = math.radians(15 + 30 * k)
        q = B.at(B.at(B.screw(.36, 'hex', 13 * k), (0, 0, 0), (0, 0, 90)), (J - .50, 6.02 * math.sin(a), 6.02 * math.cos(a)))
        out.append(q)
    return join(out)


def armature():
    """The motor: red copper wound on iron, with a bright collar behind. It turns with the barrels."""
    v = vol((-10.0, 26.2), (-4.95, 4.95), (-4.95, 4.95), .046)
    a = np.arctan2(v.Y, v.Z)
    v.add(lathe(v, [(-9.6, 1.5), (-6.4, 1.5), (-6.3, 3.2), (-3.0, 3.2), (-2.9, 4.3), (10.6, 4.3), (10.7, 3.0), (25.8, 3.0)], .15))
    rr = np.hypot(v.Y, v.Z)
    lob = 4.78 - .42 * (np.abs(((a / (2 * math.pi) * 18 + .055 * v.X) % 1) - .5) * 2) ** 2
    v.add(full(v, np.minimum(lob - rr, np.minimum(v.X + 2.6, 10.2 - v.X))), .15)
    v.cut(full(v, np.minimum(np.minimum(rr - 4.35, .13 - np.abs(((a / (2 * math.pi) * 18 + .055 * v.X) % 1) - 0) * 1.5), 9)), .05)
    v.cut(full(v, np.minimum(np.minimum(rr - 2.95, .05 - np.abs(((a / (2 * math.pi) * 24) % 1) - .5) * .8), np.minimum(v.X + 6.0, -3.3 - v.X))), .02)
    return v.mesh()


def rotor():
    """What the barrels stand on: a bright plate, a socket, three dowel holes, six dark wells."""
    v = vol((25.8, J + .1), (-5.9, 5.9), (-5.9, 5.9), .040)
    v.add(drum(v, 26.0, J - 1.7, J_['HUB'] - .70, .1)), v.add(drum(v, J - 1.72, J, J_['HUB'], .10))
    v.cut(v.rodx(0, 0, J_['PLUG'] + .05, J - J_['PLUG_L'] - .05, 99), .07)
    for k in range(3):
        y, z = way(k + .5, J_['DOWEL'], 3)
        v.cut(v.rodx(y, z, .42, J - .9, 99), .05)
    for k in range(6):
        y, z = way(k)
        v.cut(v.rodx(y, z, .80, J - 1.2, 99), .08)
    v.cut(full(v, np.minimum(.08 - np.abs(np.hypot(v.Y, v.Z) - np.float32(5.2)), v.X - np.float32(J - .12))), .03)
    return v.mesh()


def tyre():
    """Hammered iron, shrunk on hot, its two ends turned up and pulled together with a bolt on top at the left."""
    v = vol((10.6, 14.6), (-7.0, 7.0), (-7.0, 7.4), .038)
    rr = np.hypot(v.Y, v.Z)
    a = np.arctan2(v.Y, v.Z)
    w = 1.36 + .06 * np.sin(5 * a) + .04 * np.sin(11 * a + 1)
    v.add(v.meet(full(v, np.minimum(6.62 + .03 * np.sin(9 * a) - rr, rr - 5.9)), full(v, w - np.abs(v.X - 12.6)), .10))
    t = math.radians(38)
    c, s = math.cos(t), math.sin(t)
    u, q = v.Y * np.float32(c) - v.Z * np.float32(s), v.Y * np.float32(s) + v.Z * np.float32(c)       # u across the cut, q out of it
    v.add(full(v, np.minimum(np.minimum(1.05 - np.abs(u), 1.15 - np.abs(v.X - 12.6)), np.minimum(7.95 - q, q - 5.95))), .22)
    v.cut(full(v, np.minimum(.22 - np.abs(u), q - 5.0)), .04)
    m = [v.mesh()]
    b = []
    for sg, k in ((1, 'hex'), (-1, 'hex')):
        n = turned([(0, 0), (0, .58), (.42, .58), (.50, .50), (.50, 0)], (0, 0, 0), 'x', 6)
        P = n[0].astype(float)
        if sg < 0:
            P, f = P * (-1, 1, 1), n[1][:, ::-1]
        else:
            f = n[1]
        P = P + (sg * 1.05, 0, 0)
        for dx in (0,):
            V = np.c_[P[:, 1] + 12.6 + dx, P[:, 0] * c + (P[:, 2] + 7.28) * s, -P[:, 0] * s + (P[:, 2] + 7.28) * c]
            b.append((V.astype(np.float32), f[:, ::-1], n[2]))
    return join(m), join(b)


FRAME = [(BACK + 1.0, -4.4), (18.6, -4.4), (18.6, -8.3), (17.4, -9.3), (5.2, -9.3), (4.2, -8.7), (-6.8, -8.7), (-9.4, -7.7), (BACK + 1.0, -6.0)]


def frame():
    """The black keel under it: ribs across, a rail its box hangs from."""
    v = vol((BACK + .8, 18.8), (-3.4, 3.4), (-9.6, -4.0), .038)
    s_, h, d = fat(v, fil(FRAME, (.1, .1, .8, .6, .4, .5, 1.2, 1.0, .5)), 2.75, 1.1, .14, low=.78)
    v.add(s_)
    skin = np.abs(v.Y) - h[:, None, :]
    pan = v.side(fil([(-8.4, -5.0), (16.9, -5.0), (16.9, -7.9), (16.2, -8.5), (5.8, -8.5), (4.6, -8.0), (-6.4, -8.0), (-8.4, -7.0)], .4))
    X = v.x[:, None]
    f = np.abs((X / 1.15 + .5) % 1 - .5) * 1.15
    v.cut(full(v, np.minimum(pan[:, None, :], skin + .20)), .05)
    v.add(full(v, np.minimum(np.minimum(.30 - f, pan - .22).astype(np.float32)[:, None, :], np.minimum(-skin - .01, .55 + skin))), .08)
    v.cut(full(v, 6.02 - np.hypot(v.Y, v.Z)))
    return v.mesh()


DZ = -2.75
GRIP = [(a, b + DZ) for a, b in [(-1.8, -5.6), (-2.15, -7.0), (-3.3, -9.6), (-4.5, -12.6), (-5.15, -14.2), (-6.0, -14.75), (-9.7, -13.75), (-10.1, -12.9), (-9.1, -10.2), (-7.75, -7.6), (-7.0, -6.4), (-7.1, -5.6)]]
GA = np.array([-3.35, -8.9]) / np.hypot(3.35, 8.9)


def grip():
    """Black rubber, rings all round it as on a drill."""
    v = vol((-10.5, -1.4), (-2.1, 2.1), (-17.8, -8.1), .030)
    s_, h, d = fat(v, fil(GRIP, (.05, .8, 2, 2, .5, .7, .7, .6, 2, 1.2, .5, .05)), 1.86, 1.6, .16, low=.42)
    v.add(s_)
    al = (v.x[:, None] + 4.4) * GA[0] + (v.z[None, :] + 8.6) * GA[1]
    f = np.abs((al / .86 + .5) % 1 - .5) * .86
    m = np.minimum(np.minimum(al - .9, 7.6 - al), .16 - f).astype(np.float32)
    s = np.minimum(np.abs(v.Y) - h[:, None, :], 9)
    e = (-d).astype(np.float32)[:, None, :]
    v.cut(full(v, np.minimum(m[:, None, :], np.maximum(s, e) + .17)), .08)
    v.cut(full(v, np.minimum(.05 - np.abs(al - 8.2)[:, None, :], s + .07)), .02)
    return v.mesh()


def guard():
    v = vol((-3.2, 6.6), (-1.0, 1.0), (-13.1, -8.1), .024)
    L = spline([(-2.5, -9.9), (-1.5, -11.3), (.4, -12.35), (2.8, -12.2), (4.7, -11.0), (5.4, -9.5), (5.7, -8.5)], 12)
    v.add(v.plate(L, .80, r=.14, width=np.interp(np.linspace(0, 1, len(L)), [0, .3, .8, 1], [.58, .48, .50, .74])))
    return v.mesh()


def trigger():
    v = vol((-2.4, 1.5), (-.6, .6), (-12.0, -8.2), .017)
    p = spline([(-.75, -8.4), (-1.05, -9.3), (-1.02, -10.3), (-.55, -11.1), (.25, -11.6)], 12)
    v.add(v.plate(p, .42, r=.12, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.92, .64, .34])))
    v.cut(v.rody(-.95, -9.75, .15, -9, 9), .03)
    for y in (-.18, 0, .18):
        v.cut(v.plate(p + (.31, 0), .032, r=0, y=y, width=.12), .015)
    return v.mesh()


# ---------------------------------------------------------------- the belt's way in, on the right
BELT = [(-6.9, -10.4), (-8.3, -9.1), (-9.6, -7.2), (-10.25, -4.9), (-10.2, -2.6), (-9.4, -.5), (-7.9, .9), (-6.2, 1.5)]
NBELT = 9


def _belt(n=NBELT):
    p = spline(BELT, 40)
    q = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    t = 1.0 + np.arange(n) * 1.42
    at = np.c_[np.interp(t, q, p[:, 0]), np.interp(t, q, p[:, 1])]
    d = np.c_[np.gradient(p[:, 0], q), np.gradient(p[:, 1], q)]
    return at, np.c_[np.interp(t, q, d[:, 0]), np.interp(t, q, d[:, 1])]


def feeder():
    """Where the belt goes in and is stripped: a black block on its right with a round cover, a hole in the cover, a star wheel behind it."""
    v = vol((4.6, 16.8), (-9.3, -3.5), (-2.7, 5.6), .040)
    P = fil([(-5.0, -2.2), (-8.0, -1.0), (-8.95, .9), (-8.6, 3.0), (-6.4, 4.8), (-3.6, 5.3)], .5)
    m = v.box((5.2, 16.2), (-8.9, -3.6), (-2.2, 5.2), .55)
    d = 4.05 - np.hypot(v.Y + 5.0, v.Z - 1.35)
    v.add(full(v, np.minimum(m, d)), .1)
    v.add(v.box((5.0, 16.4), (-9.05, -4.0), (-.55, 3.1), .35), .3)
    v.cut(v.box((5.9, 15.4), (-99, -7.3), (.25, 2.55), .2), .08)                                   # the mouth the belt goes in at
    for i in range(4):
        x = 7.2 + i * 2.35
        v.cut(full(v, np.minimum(.62 - np.hypot(v.X - np.float32(x), v.Y + 6.6), v.Z - 3.6)), .09)
    v.cut(v.rodx(0, 0, 5.4, -99, 99))
    return v.mesh()


def star():
    v = vol((5.9, 15.4), (-8.6, -5.4), (-.4, 4.4), .040)
    a = np.arctan2(v.Y + 7.0, v.Z - 2.0)
    r = np.hypot(v.Y + 7.0, v.Z - 2.0)
    v.add(full(v, np.minimum(np.minimum(1.55 - .42 * (.5 + .5 * np.cos(6 * a)) - r, 9), np.minimum(np.minimum(v.X - 6.3, 15.0 - v.X), np.abs(((v.X - 6.3) / 2.9 + .5) % 1 - .5) * 2.9 - .35))))
    v.add(v.rodx(-7.0, 2.0, .7, 6.1, 15.2))
    return v.mesh()


def chute():
    """Two black cheeks either side of the belt; between them, outside, bright slats like the drawing's."""
    p = spline(BELT, 24)
    v = vol((4.9, 16.6), (-12.0, -4.6), (-10.9, 3.2), .044)
    d = np.full((len(v.y), len(v.z)), 9.0)
    Y, Z = v.y[:, None], v.z[None, :]
    for a, b in zip(p, p[1:]):
        w = b - a
        t = np.clip(((Y - a[0]) * w[0] + (Z - a[1]) * w[1]) / (w @ w), 0, 1)
        d = np.minimum(d, np.hypot(Y - a[0] - t * w[0], Z - a[1] - t * w[1]))
    d = d.astype(np.float32)[None]
    lim = np.minimum(v.Z + 9.4, 9)
    for x0, x1 in ((5.35, 5.85), (12.6 + 1.6, 14.7)):
        v.add(v.meet(full(v, np.minimum(1.30 - d, lim)), full(v, np.minimum(v.X - np.float32(x0), np.float32(x1) - v.X)), .10))
        v.add(v.meet(full(v, np.minimum(np.minimum(1.42 - d, d - 1.0), lim)), full(v, np.minimum(v.X - np.float32(x0 - .16), np.float32(x1 + .16) - v.X)), .06), .04)
    at, dr = _belt(9)
    s = vol((5.2, 14.9), (-12.4, -4.6), (-10.9, 3.4), .044)
    for (y, z), (a, b) in zip(at[1:8] + .71 * dr[1:8], dr[1:8]):
        n = np.array((-b, a))
        n = n / np.linalg.norm(n) * (1 if -b * -1 > 0 and False else 1)
        if n[0] > 0:
            n = -n
        c = np.array((y, z)) + n * 1.26
        t = (s.Y - np.float32(c[0])) * np.float32(a) + (s.Z - np.float32(c[1])) * np.float32(b)
        o = (s.Y - np.float32(c[0])) * np.float32(n[0]) + (s.Z - np.float32(c[1])) * np.float32(n[1])
        s.add(s.meet(full(s, np.minimum(.36 - np.abs(t), .15 - np.abs(o))), full(s, np.minimum(s.X - 5.45, 14.6 - s.X)), .06))
    return v.mesh(), s.mesh()


def cable():
    """The motor's cord: red, thick as a thumb, out of its back and into the keel."""
    P = spline([(-7.6, 5.25, 1.6), (-8.6, 6.55, .6), (-8.8, 7.0, -2.2), (-7.6, 6.2, -5.0), (-5.6, 4.0, -6.6), (-4.6, 2.3, -7.2)], 16)
    q = B.tube(P, .52, 18)
    g = []
    for a, b, w in ((P[3], P[9], .86), (P[-10], P[-3], .86)):
        g.append(B.tube(np.linspace(a, b, 4), np.array([w * .8, w, w, w * .8]), 18))
    return q, join(g)


def screws():
    out = []
    for x, z, a in ((-7.4, -6.9, 10), (4.9, -8.2, 40), (17.3, -7.6, 5)):
        out.append(B.both(B.screw(.40, 'hex', a), (x, -2.66, z)))
    out.append(B.both(B.screw(.36, 'slot', 60), (-5.0, -1.72, -9.4)))
    for x, z in ((6.4, 4.0), (15.0, 4.0), (6.4, -1.2), (15.0, -1.2)):
        out.append(B.at(B.screw(.32, 'hex', 20 * x), (x, -8.98 if z < 0 else -7.95, z + .15 if z < 0 else z)) if False else B.at(B.screw(.32, 'hex', 20 * x), (x, -9.0, 2.85 if z > 0 else -.28)))
    return join(out)


# ---------------------------------------------------------------- what it eats
def box():
    x0, x1 = BX
    y0, y1 = BY
    z0, z1 = BZ
    v = vol((x0 - .6, x1 + .6), (y0 - .6, y1 + .6), (z0 - .3, z1 + 1.0), .044)
    v.add(v.box(BX, BY, BZ, .40))
    v.add(v.box((x0 - .22, x1 + .22), (y0 - .22, y1 + .22), (z1 - 1.5, z1 - .1), .20), .12)             # a lid's lip
    v.add(v.box((x0 - .16, x1 + .16), (y0 - .16, y1 + .16), (z0, z0 + .8), .2), .1)
    v.add(v.box((x0 + .6, x1 - .6), (-2.2, .4), (z1 - .2, z1 + .30), .1), .06)                          # what it hangs by
    v.cut(v.box((x0 + .36, x1 - .36), (y0 + .36, y1 - .36), (z0 + .5, z1 - .35), .25))
    v.cut(v.box((x0 + .2, x1 - .9), (y0 + .5, -5.6), (z1 - 1, 99), .2), .08)                            # the way out for the belt
    for i in range(5):                                                                              # its back: twenty holes with a cap in each
        for j in range(4):
            y, z = CAPS(i, j)
            v.cut(full(v, np.minimum(.66 - np.hypot(v.Y - np.float32(y), v.Z - np.float32(z)), np.float32(x0 + 1) - v.X)), .10)
    for s, y in ((1, y1), (-1, y0)):                                                                  # and three big ones in each side
        for i in range(3):
            v.cut(full(v, np.minimum(1.0 - np.hypot(v.X - np.float32(8.5 + i * 2.5), v.Z - np.float32(-14.9 + (.0 if i % 2 else 0))), s * (v.Y - np.float32(y)) + 1)), .12)
        for z in (-12.4, -17.6):
            q = np.abs(v.Y - np.float32(y)) - .0
            v.add(full(v, np.minimum(.17 - np.hypot(v.Y - np.float32(y + s * .02), v.Z - np.float32(z)), np.minimum(v.X - np.float32(x0 + .9), np.float32(x1 - .9) - v.X))), .10)
    return v.mesh()


CAPS = lambda i, j: (BY[0] + 1.35 + i * 2.08, BZ[0] + 1.75 + j * 2.18)


def boxlatch():
    v = vol((9.2, 12.8), (.3, 1.7), (-13.0, -8.6), .026)
    v.add(v.box((10.0, 12.0), (.45, 1.02), (-12.2, -9.0), .14))
    v.add(v.box((10.2, 11.8), (.9, 1.45), (-12.7, -11.4), .14), .10)
    for i in range(3):
        v.cut(v.box((-99, 99), (1.33, 9), (-12.45 + i * .34, -12.31 + i * .34), .02), .03)
    v.cut(v.rody(11.0, -10.2, .42, .8, 9), .06)
    return v.mesh()


def round_(x, y, z, a=0.0):
    b, l = B.cartridge(CASE, .43, .39, LONG, 1.75, .55, .60, 'sharp')
    return [B.at(p, (x, y, z), (a, 0, 0)) for p in (b, l)]


def link(y, z, a):
    """A steel link round the case: two loops."""
    p = turned([(1.35, CASE + .02), (1.35, CASE + .11), (3.15, CASE + .11), (3.15, CASE + .02), (1.35, CASE + .02)], (RX, y, z), 'x', 20)
    return p


def body():
    h, (p, bd) = housing(), post()
    ty, tb = tyre()
    ch, sl = chute()
    cb, gl = cable()
    out = dict(housing=h, post=p, bead=bd, nosebolts=nosebolts(), dial=counters.dial(COUNTER, ROUGH[0]), armature=armature(), rotor=rotor(), tyre=ty, tyrebolt=tb, frame=frame(), grip=grip(), guard=guard(), trigger=trigger(), feeder=feeder(), star=star(), chute=ch, slats=sl,
               cable=cb, glands=gl, screws=screws(), ammobox=box(), latch=boxlatch())
    at, _ = _belt()
    for k, (y, z) in enumerate(at[::-1], 1):                                                           # brass1 is the next to go in
        out['brass%d' % k], out['lead%d' % k] = round_(RX - .35, y, z)
        out['link%d' % k] = link(y, z, 0)
    for i in range(5):
        for j in range(4):
            y, z = CAPS(i, j)
            out['cap%d' % (1 + i + 5 * (3 - j))] = round_(RX + .02, y, z)[0]
    out['cbrass'], out['clead'] = round_(6.0, 5.0, -5.0)
    return out


# ================================================================ the barrels
def hub(v, r=None, x1=.9):
    """The plate that goes against the one that turns: the same behind every set of barrels."""
    r = J_['HUB'] - .1 if r is None else r
    v.add(drum(v, J + .02, J + x1, r, .10)), v.add(v.rodx(0, 0, J_['PLUG'], J - J_['PLUG_L'], J + .3, .12))
    for k in range(3):
        y, z = way(k + .5, J_['DOWEL'], 3)
        v.add(v.rodx(y, z, .37, J - .8, J + .3, .10))


def pipe(x0, M, r=RB, bore=.42, prof=None, at=0):
    """One barrel, at the top (it is turned to its place after): open and dark at its mouth."""
    v = vol((x0 - .05, M + .05), (-r - .75, r + .75), (R - r - .75, R + r + .75), .030)
    v.add(lathe(v, prof or [(x0, r), (M - 3.2, r * .94), (M - 3.0, r * 1.10), (M - .25, r * 1.10), (M, r * .98)], .06, R))
    v.cut(v.rodx(0, R, bore, M - 9, 99), .05), v.cut(v.rodx(0, R, lambda x: bore + .22 * ss(M - .3, M + .02, x), M - .35, 99), .03)
    for k in range(6):
        a = 2 * math.pi * k / 6
        q = [(M - 3.6 + 3.5 * t, bore * math.cos(a + .9 * t), R + bore * math.sin(a + .9 * t)) for t in np.linspace(0, 1, 4)]
        for a_, b_ in zip(q, q[1:]):
            v.cut(v.capsule(a_, b_, bore * .13))
    line_round(v, M - 2.4, r * 1.10, .05, .07, R)
    return v.mesh()


def _spun(p, k, n=6):
    return B.at(p, (0, 0, 0), (-360 * k / n, 0, 0))                                                   # from the top toward the left


def bell(x0, x1, r0, r1, back, deep, w, lip):          # deep: how far under the skin the middle of an arch lies
    """A bright drum in arches: closed and round at the front, open behind. back: where the arches begin."""
    v = vol((x0 - .1, x1 + .1), (-r0 - .1, r0 + .1), (-r0 - .1, r0 + .1), .040)
    v.add(lathe(v, [(x0, r0 - .25), (x0 + .3, r0), (x0 + .9, r0), (x0 + 1.1, r0 - .18), (x1 - 1.3, r1), (x1 - 1.1, r1 + .22), (x1 - .25, r1 + .22), (x1, r1)], .08))
    for k in range(6):
        y, z = way(k, 1)
        c = lambda x, rr: (x, rr * y, rr * z)
        v.cut(v.capsule(c(back, r0 - deep), c(x1 - 1.55 - w, r1 - deep), w), .10)
        v.cut(v.capsule(c(back, r0 + 1), c(x1 - 1.55 - w, r1 + 1), w * .86), .10)
        v.cut(v.rodx(R * y, R * z, RB + .05, -99, 99), .05)
        y, z = way(k + .5, 1)                                                                       # a line down each rib
        v.cut(v.capsule((x0 + 1.5, (r0 - .10) * y, (r0 - .10) * z), (x1 - 1.7, (r1 + .02) * y, (r1 + .02) * z), .10), .04)
    v.cut(v.rodx(0, 0, 1.5, x1 - 1.6, 99), .08)
    return v


def rings(X, r, e=.30, g=.62, vox=.036):
    v = vol((X - .1, X + 3 * g + .1), (-r - .2, r + .2), (-r - .2, r + .2), vox)
    for i in range(3):
        v.add(v.rodx(0, 0, r - .16 * i, X + i * g, X + i * g + g - .16, .10))
    v.add(v.rodx(0, 0, r - .75, X, X + 3 * g - .1))
    for k in range(6):
        v.cut(v.rodx(*way(k), RB + .04, -99, 99), .04)
    v.cut(v.rodx(0, 0, 1.3, -99, 99), .05)
    return v.mesh()


def spine(x0, x1, r=.95):
    return turned([(x0, 0), (x0, r), (x1 - .6, r), (x1 - .2, r * .72), (x1, .30), (x1, 0)], n=36)


def tips(X, r=4.9):
    out = []
    for k in range(6):
        y, z = way(k + .5, r)
        out.append(B.at(B.at(B.screw(.34, 'hex', 17 * k), (0, 0, 0), (0, 0, 90)), (X, y, z)))
    return join(out)


def barrel():
    """Its own: the drawing's two bright drums in arches, three rings between them, six barrels that look out of the second."""
    M = MUZZLE
    b1 = bell(J + .7, J + 13.0, 6.35, 5.75, J + 3.2, .55, 2.12, 0)
    hub(b1)
    b2 = bell(J + 24.0, J + 37.6, 5.60, 5.05, J + 26.2, .50, 1.86, 0)
    p = pipe(J + 1.0, M)
    odd = pipe(J + 1.0, M - .0, prof=[(J + 1.0, RB), (M - 7.0, RB * .96), (M - 6.8, RB * 1.05), (M, RB * 1.05)])
    out = dict(drum1=b1.mesh(), drum2=b2.mesh(), rings=rings(J + 13.1, 6.1), rings2=rings(J + 21.9, 5.15, g=.60), spine=spine(J + .8, J + 38.6), rods=join([_spun(turned([(J + 13.5, .32), (J + 23.8, .32), (J + 23.8, 0), (J + 13.5, 0), (J + 13.5, .32)][::-1], (0, 0, 4.9), 'x', 14), k + .5) for k in range(6)]), tipbolts=tips(J + 37.42, 4.05) if False else tips(J + 37.62, 2.3))
    for k in range(6):
        out['barrel%d' % (k + 1) if k != 4 else 'oddbarrel'] = _spun(odd if k == 4 else p, k)
    return out


def barrel_long():
    """A door gun's: long bare barrels, each with its own flash cone, held in three holed plates."""
    M = MUZZLE + 14.0
    v = vol((J - 1.5, J + 4.6), (-5.9, 5.9), (-5.9, 5.9), .040)
    hub(v), v.add(lathe(v, [(J + .7, 5.65), (J + 2.2, 5.65), (J + 4.4, 4.9)], .15))
    for k in range(6):
        v.cut(v.rodx(*way(k), RB + .05, J + 2.0, 99), .07)
        y, z = way(k + .5, 5.75)
        v.cut(v.capsule((J + 2.6, y, z), (J + 9, y, z), .95), .10)
    out = dict(cup=v.mesh())
    for i, (x, r) in enumerate(((J + 19.0, 5.25), (J + 33.0, 5.25), (J + 47.5, 5.0))):
        d = vol((x - .9, x + .9), (-5.4, 5.4), (-5.4, 5.4), .036)
        d.add(d.rodx(0, 0, r, x - .55, x + .55, .14)), d.add(d.rodx(0, 0, r - .55, x - .80, x + .80, .12), .1)
        for k in range(6):
            d.cut(d.rodx(*way(k), RB + .04, -99, 99), .05), d.cut(d.rodx(*way(k + .5, R + .25), .56, -99, 99), .08)
        d.cut(d.rodx(0, 0, 1.75, -99, 99), .10)
        out['plate%d' % (i + 1)] = d.mesh()
    p = pipe(J + 2.1, M, prof=[(J + 2.1, RB), (M - 7.0, RB * .90), (M - 5.6, RB * .90), (M - 5.4, RB * 1.05), (M - 4.7, RB * 1.05), (M - .3, 1.52), (M, 1.44)], bore=.42)
    q = vol((M - 5.0, M + .1), (-1.7, 1.7), (R - 1.7, R + 1.7), .028)                                    # a cone, open and holed
    q.add(lathe(q, [(M - 4.7, RB * 1.06), (M - .3, 1.54), (M, 1.46)], .05, R)), q.cut(q.rodx(0, R, lambda x: .52 + .82 * np.clip((x - M + 4.2) / 4.2, 0, 1), M - 4.3, 99), .05)
    for k in range(5):
        a = 2 * math.pi * k / 5
        for i in range(2):
            q.cut(q.capsule((M - 3.1 + i * 1.5, 0, R), (M - 3.1 + i * 1.5, 4 * math.sin(a + i * .6), R + 4 * math.cos(a + i * .6)), .30), .05)
    p = pipe(J + 2.1, M - 4.6, prof=[(J + 2.1, RB), (M - 7.0, RB * .90), (M - 5.6, RB * .90), (M - 5.4, RB * 1.05), (M - 4.6, RB * 1.05)])
    q = q.mesh()
    for k in range(6):
        out['barrel%d' % (k + 1)], out['cone%d' % (k + 1)] = _spun(p, k), _spun(q, k)
    return out


def barrel_three():
    """Cut off short: three as thick as a wrist in one holed drum. More noise than aim."""
    M = J + 25.0
    v = vol((J - 1.5, M - 3.4), (-6.5, 6.5), (-6.5, 6.5), .046)
    hub(v)
    v.add(lathe(v, [(J + .7, 6.0), (J + 1.4, 6.35), (J + 2.6, 6.35), (J + 2.8, 6.05), (M - 5.8, 6.05), (M - 5.6, 6.35), (M - 4.1, 6.35), (M - 3.6, 5.9)], .10))
    v.cut(v.rodx(0, 0, 5.45, J + 1.9, M - 4.6, .1))
    for i in range(5):
        for k in range(9):
            hole(v, J + 4.4 + i * 2.75, 40 * k + 20 * (i % 2), 1.06, 4, .13)
    for k in range(3):
        v.cut(v.rodx(*way(k, R - .55, 3), 1.86, M - 5.6, 99), .08), v.cut(v.rodx(*way(k + .5, R + .35, 3), .85, M - 5.6, 99), .10)
    for x in (J + 2.0, M - 4.85):
        line_round(v, x, 6.35, .08, .12)
    Rk = R - .55
    p = vol((J + 1.6, M + .1), (-2.0, 2.0), (Rk - 2.0, Rk + 2.0), .034)
    p.add(lathe(p, [(J + 1.7, 1.80), (M - 3.0, 1.80), (M - 2.8, 1.96), (M - .4, 1.96), (M, 1.72)], .08, Rk)), p.cut(p.rodx(0, Rk, .95, J + 4, 99), .07), p.cut(p.rodx(0, Rk, lambda x: .95 + .35 * ss(M - .5, M, x), M - .55, 99), .04)
    line_round(p, M - 2.2, 1.96, .07, .10, Rk)
    p = p.mesh()
    return dict(cage=v.mesh(), spine=spine(J + .8, M - 1.6, 1.0), **{'barrel%d' % (k + 1): _spun(p, k, 3) for k in range(3)})


# ================================================================ front ends: a band round the nose, and something for the left hand
def band(v, w=J_['BAND'] / 2 - .1, r=6.75):
    v.add(lathe(v, [(FX - w, r - .25), (FX - w + .25, r), (FX + w - .25, r), (FX + w, r - .25)], .06))
    for x in (FX - w + .6, FX + w - .6):
        line_round(v, x, r, .07, .10)


def bandbolts():
    out = []
    for s in both:
        for x in (FX - 1.6, FX + 1.6):
            out.append(B.at(B.screw(.46, 'hex', 20 * x), (x, -7.62, 0)) if s < 0 else B.at(B.at(B.screw(.46, 'hex', 20 * x), (x, -7.62, 0)), mirror=True))
    return join(out)


def lugs(v):
    for s in both:                                                                                 # it is two halves, bolted at the sides
        v.add(v.box((FX - 2.5, FX + 2.5), sorted((s * 5.6, s * 7.55)), (-.95, .95), .16), .22)
        v.cut(v.box((-99, 99), sorted((s * 6.1, s * 99)), (-.07, .07), 0), .03)


LEAN = 62.0                                     # his words, 2026-12-24 17:08: "the handle is in fron of the sight ... when i aim down the sight im holding it strangely". So both handles that stood on top lean this far to the left


def leaning(v):
    """From here on the volume is measured as if the handle still stood straight up."""
    t = math.radians(LEAN)
    y, z = v.y[None, :, None], v.z[None, None, :]
    v.Y, v.Z = (y * np.float32(math.cos(t)) - z * np.float32(math.sin(t))).astype(np.float32), (y * np.float32(math.sin(t)) + z * np.float32(math.cos(t))).astype(np.float32)
    return v


def upright(v):
    v.Y, v.Z = v.y[None, :, None], v.z[None, None, :]
    return v


swung = lambda p: B.at(p, (0, 0, 0), (-LEAN, 0, 0))


def front():
    """The drawing's: a thick grey bar on two black arms, that the left hand goes over: beside the line he aims along, not in it."""
    v = vol((FX - 3.0, FX + 3.0), (-7.8, 15.6), (-7.0, 13.6), .046)
    band(v), lugs(v), leaning(v)
    for s in both:
        P = [(s * 4.6, 4.2), (s * 5.65, 7.0), (s * 5.75, 9.6), (s * 5.45, 12.0)]
        q = spline([(0, a, b) for a, b in P], 10)
        for a, b in zip(q, q[1:]):
            v.add(v.meet(full(v, .78 - np.hypot(np.maximum(np.abs(v.X - np.float32(FX)) - np.float32(1.0), 0), np.hypot(v.Y - np.float32(a[1]), v.Z - np.float32(a[2])))), full(v, 9), 0))
        v.add(v.rody(FX, 11.75, 1.62, *sorted((s * 4.9, s * 6.35)), .22), .25)
        v.cut(v.rody(FX, 9.0, .52, -9, 9) if False else full(v, np.minimum(.62 - np.hypot(v.X - np.float32(FX), v.Z - 8.6), 9)), .10)
    upright(v).cut(v.rodx(0, 0, J_['IN'], -99, 99))
    b = vol((FX - 1.8, FX + 1.8), (-5.2, 5.2), (9.9, 13.6), .034)
    r = np.hypot(b.X - np.float32(FX), b.Z - np.float32(11.75))
    prof = np.interp(b.y, [-5.0, -4.6, -4.4, 0, 4.4, 4.6, 5.0], [1.62, 1.62, 1.36, 1.46, 1.36, 1.62, 1.62]).astype(np.float32)[None, :, None]
    b.add(b.meet(full(b, prof - r), full(b, 4.95 - np.abs(b.Y)), .08))
    a = np.arctan2(b.X - np.float32(FX), b.Z - np.float32(11.75))
    b.cut(full(b, np.minimum(np.minimum(.085 - np.abs(((a / (2 * math.pi) * 24) % 1) - .5) * .36, r - (prof - .09)), 4.1 - np.abs(b.Y))), .04)
    b.cut(full(b, np.minimum(np.minimum(.07 - np.abs(((b.Y / .5) % 1) - .5) * .5, r - (prof - .09)), 4.1 - np.abs(b.Y))), .04)
    e = [B.at(B.screw(.62, 'hex', 10), (FX, -6.30, 11.75))]
    e.append(B.at(e[0], mirror=True))
    return dict(yoke=v.mesh(), bar=swung(b.mesh()), bandbolts=join([bandbolts()] + [swung(q) for q in e]))


def front_side():
    """A handle out to the left, upright, as a door gunner has it, in a cage of steel rod."""
    v = vol((FX - 3.0, FX + 3.0), (-7.8, 13.6), (-7.3, 7.6), .046)
    band(v), lugs(v)
    for z in (4.75, -4.75):
        q = spline([(FX, 4.4, z * .95), (FX, 7.4, z * 1.12), (FX, 10.2, z * 1.15), (FX, 11.3, z * 1.12)], 8)
        for a, b in zip(q, q[1:]):
            v.add(v.capsule(a, b, .82), .10)
        v.add(full(v, v.meet(full(v, 1.45 - np.hypot(v.X - np.float32(FX), v.Y - 11.3)), full(v, .72 - np.abs(v.Z - np.float32(z * 1.12))), .2)), .2)
    v.cut(v.rodx(0, 0, J_['IN'], -99, 99))
    w = vol((FX - 1.9, FX + 1.9), (9.5, 13.1), (-4.9, 4.9), .032)
    r = np.hypot(w.X - np.float32(FX), w.Y - 11.3)
    prof = np.interp(w.z, [-4.6, -3.8, -1.5, 1.0, 3.6, 4.6], [1.50, 1.36, 1.62, 1.44, 1.52, 1.42]).astype(np.float32)[None, None, :]
    w.add(w.meet(full(w, prof - r), full(w, 4.62 - np.abs(w.Z)), .12))
    for i in range(7):
        z = -3.3 + i * 1.1
        w.cut(full(w, np.minimum(.13 - np.abs(w.Z - np.float32(z)), r - (prof - .13))), .06)
    return dict(yoke=v.mesh(), wood=w.mesh(), bandbolts=bandbolts())


def front_plate():
    """Two holed plates of armour with a bar between them: a suitcase's handle, fore and aft."""
    b = vol((FX - 3.0, FX + 3.0), (-7.8, 7.8), (-7.0, 7.0), .046)
    band(b), lugs(b), b.cut(b.rodx(0, 0, J_['IN'], -99, 99))
    v = vol((FX - 7.6, FX + 5.6), (-2.9, 2.9), (5.4, 14.0), .040)
    O = fil([(FX - 2.6, 5.5), (FX - 7.0, 10.0), (FX - 7.2, 12.6), (FX - 6.2, 13.6), (FX + 3.6, 13.6), (FX + 4.8, 12.6), (FX + 4.8, 10.4), (FX + 2.6, 5.5)], (.3, 1.0, .8, .8, .8, .8, 1.4, .3))
    for s in both:
        v.add(v.plate(O, .42, r=.14, y=s * 2.35), .15)
    v.add(v.plate(fil([(FX - 6.9, 11.5), (FX - 6.9, 13.4), (FX + 4.5, 13.4), (FX + 4.5, 11.5)], .5), 2.3, r=.2))
    v.cut(v.plate(fil([(FX - 5.2, 9.6), (FX - 3.6, 8.0), (FX + 2.2, 8.0), (FX + 3.4, 9.6), (FX + 3.4, 11.5), (FX - 5.2, 11.5)], (.7, .7, .7, .7, .4, .4)), 9, r=0), .10)
    holes(v, [(FX - 1.4, 7.15), (FX + 1.0, 7.15)], .42, lip=.07)
    for i in range(5):
        v.cut(full(v, np.minimum(.52 - np.hypot(v.X - np.float32(FX - 4.9 + i * 1.95), v.Y), v.Z - 12.0)), .08)
    for i in range(9):                                                                                  # finger cuts across the bar's underside
        x = FX - 4.6 + i * .95
        v.cut(full(v, np.minimum(.12 - np.abs(v.X - np.float32(x)), np.minimum(11.62 - v.Z, 1.9 - np.abs(v.Y)))), .05)
    v.cut(v.rodx(0, 0, 6.70, -99, 99))
    return dict(yoke=b.mesh(), carry=swung(v.mesh()), bandbolts=bandbolts())


# ================================================================ what stands behind it
def capplate(v, x=BACK - 1.0):
    v.add(v.rodx(0, 0, J_['CAP'], x, BACK, .14)), line_round(v, BACK - .45, J_['CAP'], .08, .12)
    for k in range(6):
        a = math.radians(60 * k + 30)
        v.add(full(v, np.minimum(.31 - np.hypot(v.Y - np.float32(3.72 * math.sin(a)), v.Z - np.float32(3.72 * math.cos(a))), np.minimum(np.float32(BACK + .7) - v.X, v.X - np.float32(BACK - .8)))))
    v.cut(v.rodx(0, 0, 1.22, BACK - .32, 99), .05)


def capbolts(r=4.2, x=BACK - 1.02):
    out = []
    for k in range(6):
        a = math.radians(60 * k)
        out.append(B.at(B.at(B.screw(.40, 'hex', 9 * k), (0, 0, 0), (0, 0, -90)), (x, r * math.sin(a), r * math.cos(a))))
    return join(out)


def stock():
    """The hook of the drawing: a round back with a black horn that comes up out of it: to lean on, to lift it by."""
    v = vol((BACK - 8.6, BACK + .75), (-5.2, 5.2), (-7.4, 7.6), .048)
    capplate(v)
    v.add(lathe(v, [(BACK - 3.3, 2.6), (BACK - 3.0, 3.2), (BACK - .9, 4.0)], .3), .3)
    q = spline([(BACK - 1.8, 0, -2.6), (BACK - 4.6, 0, -4.6), (BACK - 6.9, 0, -3.3), (BACK - 7.4, 0, .2), (BACK - 6.6, 0, 3.6), (BACK - 6.9, 0, 5.8)], 10)
    w = np.interp(np.linspace(0, 1, len(q)), [0, .3, .8, 1], [1.6, 1.12, .92, .62])
    for a, b, r in zip(q, q[1:], w):
        v.add(v.capsule(a, b, float(r)), .12)
    for i in range(6):                                                                               # cut across where a palm would push
        a, b = q[int(len(q) * (.50 + .06 * i))], q[int(len(q) * (.50 + .06 * i)) + 1]
        d = (b - a) / np.linalg.norm(b - a)
        t = (v.X - np.float32(a[0])) * np.float32(d[0]) + (v.Z - np.float32(a[2])) * np.float32(d[2])
        rr = np.sqrt((v.X - np.float32(a[0])) ** 2 + v.Y ** 2 + (v.Z - np.float32(a[2])) ** 2)
        v.cut(full(v, np.minimum(np.minimum(.12 - np.abs(t), rr - .84), 2.2 - rr)), .05)
    return dict(hook=v.mesh(), capbolts=capbolts())


def stock_hip():
    """Two bars and a curved pad: carried on the hip, not the wrist."""
    v = vol((BACK - 3.0, BACK + .75), (-5.2, 5.2), (-5.2, 5.2), .044)
    capplate(v)
    for s in both:
        v.add(v.rodx(s * 2.9, -.6, 1.15, BACK - 2.6, BACK - .5, .2), .2)
    bars = [B.tube(spline([(BACK - .8, s * 2.9, -.6), (BACK - 8, s * 2.9, -1.2), (BACK - 14.6, s * 3.3, -3.0)], 10), .62, 18) for s in both]
    p = vol((BACK - 17.6, BACK - 12.0), (-8.2, 8.2), (-8.0, 2.4), .050)                                 # it is bent round him
    X = p.X - np.float32(BACK - 13.6) - .030 * p.Y ** 2 * -1
    p.add(p.meet(full(p, 1.0 - np.abs(X + 1.0)), full(p, rounded(p, 7.6, -7.2, 1.6, 2.6)[0:1] * np.ones((len(p.x), 1, 1), np.float32)), .45))
    m = full(p, rounded(p, 7.0, -6.6, 1.0, 2.1)[0:1])
    p.cut(full(p, np.minimum(.07 - np.abs(m), np.abs(X + 1.0) - .80)), .04)
    b = vol((BACK - 15.2, BACK - 11.6), (-6.4, 6.4), (-6.2, .4), .046)
    Xb = b.X - np.float32(BACK - 13.6) + .030 * b.Y ** 2
    b.add(b.meet(full(b, .24 - np.abs(Xb - .20)), full(b, rounded(b, 5.6, -5.6, 0.0, 1.6)[0:1] * np.ones((len(b.x), 1, 1), np.float32)), .10))
    for y in (-4.2, 0, 4.2):
        b.cut(full(b, .78 - np.hypot(b.Y - np.float32(y), b.Z + 2.8)), .08)
    return dict(cap=v.mesh(), arms=join(bars), pad=p.mesh(), padplate=b.mesh(), capbolts=capbolts())


def stock_none():
    """A plain round back, holed, its fan behind the holes."""
    v = vol((BACK - 1.9, BACK + .75), (-5.2, 5.2), (-5.2, 5.2), .042)
    capplate(v, BACK - 1.6)
    for k in range(6):
        a = 60 * k
        y, z = way(k, 2.65)
        v.cut(full(v, np.minimum(.80 - np.hypot(v.Y - np.float32(y), v.Z - np.float32(z)), np.float32(BACK - .55) - v.X)), .12)
    v.add(v.rodx(0, 0, 1.0, BACK - 1.85, BACK - 1.0, .2), .1)
    return dict(cap=v.mesh(), capbolts=capbolts(4.2, BACK - 1.62))


# ================================================================ sights
def sole(v, tall=.55):
    L = J_['FOOT_L'] / 2
    v.add(v.box((T0 - L, T0 + L), (-J_['FOOT_W'], J_['FOOT_W']), (LAND, LAND + tall), .08))


def feet():
    return join([B.both(B.screw(.24, 'hex', 30 * i), (T0 + a, -1.16, LAND + .28)) for i, a in enumerate((-1.8, 1.8))])


def sight():
    """A ring and a cross of wire in it."""
    v = vol((T0 - 2.4, T0 + 2.4), (-1.9, 1.9), (LAND - .05, EYE + 1.75), .026)
    sole(v)
    v.add(v.plate(fil([(T0 - 1.6, LAND + .3), (T0 + 1.6, LAND + .3), (T0 + .5, EYE - 1.1), (T0 - .5, EYE - 1.1)], .2), .85, r=.12), .12)
    r = np.hypot(v.Y, v.Z - np.float32(EYE))
    v.add(v.meet(full(v, np.minimum(1.62 - r, r - 1.26)), full(v, .34 - np.abs(v.X - np.float32(T0))), .10), .08)
    for u in (v.Y, v.Z - np.float32(EYE)):
        v.add(full(v, np.minimum(np.minimum(.055 - np.hypot(u, v.X - np.float32(T0)), 1.4 - r), r - .34)))
    v.add(full(v, .07 - np.hypot(r - .38, v.X - np.float32(T0))))
    return dict(base=v.mesh(), tscrews=feet())


def sight_web():
    """For things that fly: a web of three rings as wide as a hand."""
    v = vol((T0 - 2.4, T0 + 2.4), (-3.3, 3.3), (LAND - .05, EYE + 3.3), .028)
    sole(v)
    v.add(v.plate(fil([(T0 - 1.5, LAND + .3), (T0 + 1.5, LAND + .3), (T0 + .4, EYE - 1.4), (T0 - .4, EYE - 1.4)], .15), .55, r=.10), .10)
    r, a = np.hypot(v.Y, v.Z - np.float32(EYE)), np.arctan2(v.Y, v.Z - np.float32(EYE))
    x = np.abs(v.X - np.float32(T0))
    up = v.Z - np.float32(LAND + .3)
    for q, w in ((3.05, .16), (1.95, .11), (.75, .10)):
        v.add(full(v, np.minimum(w - np.hypot(r - q, x), up)))
    s = np.abs(((a / (2 * math.pi) * 8 + .0) % 1 + .5) % 1 - .5) * 2 * math.pi / 8 * r
    v.add(full(v, np.minimum(np.minimum(.075 - np.hypot(s, x), np.minimum(3.05 - r, r - .75)), up)), .04)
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
_at = _belt()[0][::-1]
_d = lambda n, k, a=1: ['%s%d' % (n, a), _I, [0, float(_at[k - 1][0] - _at[a - 1][0]), float(_at[k - 1][1] - _at[a - 1][1])]]


def _cap(i, j):
    (y, z), (y1, z1) = CAPS(i, j), CAPS(0, 3)
    return ['cap1', _I, [0, y - y1, z - z1]]


SAME = {'%s%d' % (n, k): _d(n, k) for n in ('brass', 'lead', 'link') for k in range(2, NBELT + 1)}
SAME.update({'cap%d' % (1 + i + 5 * (3 - j)): _cap(i, j) for i in range(5) for j in range(4) if (i, j) != (0, 3)})


def _rot(k, n=6):
    t = -2 * math.pi * k / n
    return [1, 0, 0, 0, math.cos(t), -math.sin(t), 0, math.sin(t), math.cos(t)]


def _pipes(name, n=6, skip=()):
    return {'%s%d' % (name, k + 1): ['%s1' % name, [round(q, 7) for q in _rot(k, n)], [0, 0, 0]] for k in range(1, n) if k not in skip}


HUNG = hangs.rotary()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(housing=42000, post=3000, bead=160, nosebolts=1500, dial=400, armature=12000, rotor=5000, tyre=6500, tyrebolt=120, frame=15000, grip=12000, guard=2000, trigger=1500, feeder=6500, star=2500, chute=5500, slats=2200, cable=2200, glands=700, screws=2600, ammobox=17000, latch=1500,
            cbrass=500, clead=240, **{'brass%d' % k: 500 for k in range(1, NBELT + 1)}, **{'lead%d' % k: 240 for k in range(1, NBELT + 1)}, **{'link%d' % k: 140 for k in range(1, NBELT + 1)}, **{'cap%d' % k: 200 for k in range(1, 21)})
ALL = dict(
    body=(body, None, BODY, dict(armature=.6, star=.5, cbrass=1.3, clead=1.3, brass1=1.3, lead1=1.3), SAME),
    barrel=(barrel, 'barrel', dict(drum1=17000, drum2=15000, rings=7000, rings2=6000, spine=500, rods=900, tipbolts=800, barrel1=3600, oddbarrel=3400, **{'barrel%d' % k: 3600 for k in (2, 3, 4, 6)}), dict(spine=.5), _pipes('barrel', 6, (4,))),
    barrel_long=(barrel_long, 'barrel', dict(cup=7000, plate1=5000, plate2=5000, plate3=5000, **{'barrel%d' % k: 2600 for k in range(1, 7)}, **{'cone%d' % k: 2800 for k in range(1, 7)}), {}, {**_pipes('barrel'), **_pipes('cone')}),
    barrel_three=(barrel_three, 'barrel', dict(cage=26000, spine=500, **{'barrel%d' % k: 2600 for k in range(1, 4)}), dict(spine=.5), _pipes('barrel', 3)),
    front=(front, 'front', dict(yoke=15000, bar=9000, bandbolts=1500), {}),
    front_side=(front_side, 'front', dict(yoke=13000, wood=5500, bandbolts=1000), {}),
    front_plate=(front_plate, 'front', dict(yoke=6000, carry=11000, bandbolts=1000), {}),
    stock=(stock, 'stock', dict(hook=12000, capbolts=900), {}),
    stock_hip=(stock_hip, 'stock', dict(cap=5000, arms=1500, pad=5000, padplate=2600, capbolts=900), {}),
    stock_none=(stock_none, 'stock', dict(cap=6500, capbolts=900), {}),
    sight=(sight, 'top', dict(base=7500, tscrews=600), {}),
    sight_web=(sight_web, 'top', dict(base=10500, tscrews=600), {}),
    sight_dot=(sight_dot, 'top', dict(base=9000, tscrews=600), {}))
INSIDE = dict(body=dict(housing='np.hypot(y, z) < 5.3', ammobox='(x > %.2f) & (x < %.2f) & (y > %.2f) & (y < %.2f) & (z > %.2f)' % (BX[0] + .42, BX[1] - .42, BY[0] + .42, BY[1] - .42, BZ[0] + .55)),
              barrel=dict(drum1='np.hypot(y,z) < 2.4', drum2='np.hypot(y,z) < 2.4'), barrel_three=dict(cage='(np.hypot(y,z) < 5.5) & (x > 2) & (x < 20)'))
PANES = dict(sight_dot=pane)
HID = ('cbrass', 'clead')
_c = (22.0, 0, -3.6)
CAMS = dict(all=((.24, 1, .24), (25.0, 0, -3.6), 128, 0, .46), hero=((.30, 1, .34), (24.0, 0, -3.6), 112, 0, .46), right=((-.36, -1, .34), (22.0, 0, -3.6), 112, 0, .46), eye=((-1, .26, .62), (12.0, 0, 1.0), 74, 0, .60), close=((-.45, 1, .40), (4.0, 0, 0), 46, 0, .56), port=((-.55, -1, .40), (8, -3, -4.5), 46, 0, .56))
STAGE = 'dict(fstop=16,wall=95,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_short=('barrel_three', 'front_plate', 'stock_none', 'sight_dot'), whole_long=('barrel_long', 'front_side', 'stock_hip', 'sight_web'))

if __name__ == '__main__':
    sections.run(globals())
