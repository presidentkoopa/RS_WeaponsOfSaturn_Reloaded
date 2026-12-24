"""Weapons of Saturn's 1911, forged. A real gun, so it is that gun: a Government Model, 219 mm long, a 127 mm barrel, seven in the magazine and one up the spout.

Held to HGRLA0..P0 (its left side in the hand: a bright slide on a black frame, brown grips, a screw at the foot) and 1911A0, D0 (from behind: a black back, a white bar in it, bright edges).
Drawn here at life size and grown by K at the end. cm; x = 0 at the trigger, z = 0 on the bore, y to its left.

    python weapon.py [coarse]        parts.npz, weapon.json.   coarse=2.5: rough, for a look

    slide        bright and heavy, serrated behind, a lump of steel you could knock a door in with. Every other gun of the set is black: this is the one that shines
    holes        five round ones down each side of the magazine, as the old ones had: brass behind them, and you count it
    white bar    across the foot of the rear sight, as the drawing has it
    mended       the left grip split at its foot. A plate of steel was cut to its shape, let in, and held with a screw off something bigger"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import Vol, join, save, spline, turned  # noqa: E402

ROUGH, K = 1.0, 1.10
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
HW, TOPR = 1.17, 1.17                            # half the slide, and how round its top is
REAR, FRONT, MUZZLE = -5.95, 12.75, 13.10
BREECH, PORT1 = -1.95, 1.75                      # the breech face, and the port's front end
SPLITZ = -1.16                                  # where slide meets frame
ROD_Z = -1.42
CASE, CASE_L, NOSE = .605, 2.26, .98
LEAN = math.tan(math.radians(17.5))
MX = lambda z: -3.92 + LEAN * (z + 4.4)         # the middle of the magazine at a height
N = 7
ROUNDS = [(0.0, -1.58 - 1.225 * k) for k in range(N)]
HAMMER, FALL = (-6.62, 0, -1.62), 46.0
STOP, LIFT = (1.55, 0, -1.72), 9.0
BUTTON, PUSH = (-1.72, 0, -3.42), (0, -.14, 0)
SAFE, TURN = (-6.05, 0, -1.80), 22.0
FRAME = [(-6.55, SPLITZ), (8.55, SPLITZ), (8.55, -2.20), (8.2, -2.34), (3.6, -2.34), (3.0, -2.45), (-1.4, -2.42), (-6.6, -2.6), (-6.95, -2.2), (-6.9, -1.6)]
GRIP = [(-6.9, -1.9), (-1.35, -1.9), (-1.38, -4.55), (-1.95, -6.4), (-2.66, -8.7), (-3.42, -11.15), (-8.95, -11.55), (-9.28, -10.6), (-9.05, -9.3), (-8.28, -7.4), (-7.55, -5.6), (-7.02, -4.2), (-6.75, -3.0)]
GUARD = [(3.75, -2.2), (3.72, -2.7), (3.55, -3.4), (3.30, -4.1), (2.85, -4.62), (2.1, -4.90), (.6, -4.92), (-1.0, -4.80), (-1.7, -4.75), (-1.7, -2.2)]
BOW = [(-1.28, -2.60), (.6, -2.62), (2.5, -2.62), (3.10, -2.85), (2.98, -3.5), (2.68, -4.12), (2.0, -4.50), (.6, -4.54), (-.8, -4.42), (-1.32, -4.05), (-1.36, -3.3)]
PANEL = [(-6.30, -3.55), (-2.15, -3.55), (-2.05, -4.3), (-2.45, -5.95), (-3.25, -8.4), (-4.02, -10.85), (-7.80, -11.08), (-8.22, -10.7), (-7.72, -8.8), (-6.95, -6.6), (-6.40, -4.7)]
SCREWS = [(-4.05, -4.55), (-5.95, -10.15)]
PLATE = [(-4.0, -9.35), (-7.72, -8.75), (-8.24, -10.7), (-7.80, -11.10), (-4.0, -10.87), (-3.70, -9.9)]


def vol(x, y, z, vox):
    return Vol(x, y, z, vox * ROUGH)


def fil(P, r, n=7):
    """A closed outline with each corner rounded; r: one number, or one a corner."""
    P = [np.array(p, float) for p in P]
    rr = np.broadcast_to(np.asarray(r, float), len(P))
    out = []
    for i, p in enumerate(P):
        a, b = P[i - 1] - p, P[(i + 1) % len(P)] - p
        la, lb = np.linalg.norm(a), np.linalg.norm(b)
        k = min(rr[i], la * .48, lb * .48)
        q, s = p + a / la * k, p + b / lb * k
        for t in np.linspace(0, 1, n):
            out.append((1 - t) ** 2 * q + 2 * t * (1 - t) * p + t * t * s)
    return np.array(out)


def full(v, a):
    return np.broadcast_to(np.asarray(a, np.float32), v.F.shape)


# ================================================================ the slide
def section(v, foot=SPLITZ):
    """The slide seen from behind: straight sides under a round top."""
    r = TOPR - np.hypot(v.Y, np.maximum(v.Z - .02, 0))
    a = np.where(v.Z > .02, r, HW - np.abs(v.Y))
    return v.meet(np.broadcast_to(a, (1, len(v.y), len(v.z))), v.Z - foot, .05).astype(np.float32)


def slide():
    v = vol((REAR - .3, FRONT + .2), (-1.35, 1.35), (-2.4, 1.35), .024)
    s = section(v)
    v.add(v.meet(full(v, s), full(v, np.minimum(v.X - REAR, FRONT - v.X)), .07))
    # ahead of the frame it comes down round the spring's tunnel
    t = np.maximum(.86 - np.hypot(v.Y, v.Z - ROD_Z), np.minimum(.86 - np.abs(v.Y), np.minimum(v.Z - ROD_Z, -v.Z)))
    v.add(v.meet(full(v, t), full(v, np.minimum(v.X - 8.62, FRONT - v.X)), .06), r=.05)
    for sg in (1, -1):                              # the step along it, between the flat and the tunnel, sweeps up to the muzzle
        v.cut(full(v, np.minimum(np.minimum(np.abs(v.Y) - .87, -1.13 - v.Z), v.X - 8.5)), r=.03)
    # the flat on top, lined, so that it does not shine in the eye
    v.cut(v.box((-9, 20), (-.42, .42), (1.12, 9)), r=.03)
    a = np.abs(((v.Y + .07) % .14) - .07)
    v.cut(full(v, np.minimum(np.minimum(.032 - a, v.Z - 1.09), np.minimum(np.minimum(v.X + 4.4, 10.6 - v.X), .36 - np.abs(v.Y)))))
    # serrations behind, coarse and straight up
    for i in range(12):
        x = -5.45 + i * .205
        v.cut(full(v, np.minimum(np.minimum(.058 - np.abs(v.X - x), .075 - s), np.minimum(v.Z + 1.02, .74 - v.Z))), r=.018)
    # and the drawing's three broad ones in front, that nobody issued: cut with a file
    for i in range(4):
        x = 9.7 + i * .52
        v.cut(full(v, np.minimum(np.minimum(.13 - np.abs(v.X - x - .16 * v.Z), .10 - s), np.minimum(v.Z + .92, .62 - v.Z))), r=.03)
    # hollow: the barrel, the port, the spring, what the hammer hits
    v.cut(v.rodx(0, 0, .82, BREECH, 20), r=.02)
    v.cut(v.box((BREECH, 9.0), (-.80, .80), (-3, 0)))
    v.cut(v.rodx(0, ROD_Z, .60, 2.0, 20), r=.03)
    v.cut(v.box((2.0, 12.0), (-.58, .58), (ROD_Z, 0)))
    v.cut(v.rodx(0, 0, .90, 12.05, 20), r=.03)
    p = np.minimum(np.minimum(v.X - BREECH, PORT1 - v.X), np.minimum(v.Z + .12, .30 - v.Y))
    v.cut(full(v, v.meet(full(v, np.minimum(v.X - BREECH, PORT1 - v.X)), full(v, np.minimum(v.Z + .12, .30 - v.Y)), .10)), r=.05)
    v.cut(v.box((-9, BREECH - .1), (-.42, .42), (-3, -.55), r=.06))
    v.cut(v.rodx(0, .05, .22, -9, REAR + .10), r=.03)
    v.cut(v.box((-9, REAR + .06), (-.46, .46), (-.72, .62), r=.12), r=.02)
    v.cut(v.meet(v.rodx(0, 0, .66, BREECH - .07, 2), full(v, 2 - v.X)))
    # the notch the stop goes up into, and the one it is taken down by
    v.cut(full(v, np.minimum(np.minimum(v.X + .95, .02 - v.X), np.minimum(v.Y - .90, -.78 - v.Z))), r=.03)
    v.cut(full(v, np.minimum(.24 - np.hypot(v.X - 1.35, v.Z - SPLITZ), v.Y - .90)), r=.03)
    # what it has hit: corners knocked in
    for a, b, q in (((12.75, 1.10, .62), (12.55, 1.22, .40), .10), ((7.2, -1.12, .55), (7.6, -1.18, .30), .07), ((-5.9, .95, .80), (-5.6, 1.05, .70), .09), ((3.6, .75, 1.02), (4.2, .85, .96), .06), ((11.4, -.95, -2.05), (11.9, -.98, -1.9), .10)):
        v.cut(v.capsule(a, b, q), r=.04)
    return v.mesh()


def bushing():
    """What holds the barrel at the front, and the plug under it."""
    v = vol((11.9, 13.05), (-1.05, 1.05), (-2.25, 1.05), .018)
    v.add(v.rodx(0, 0, .895, 12.1, 12.90, .05))
    v.add(v.meet(full(v, np.minimum(.52 - np.abs(v.Y), np.minimum(-.4 - v.Z, v.Z + 1.12))), full(v, np.minimum(v.X - 12.72, 12.90 - v.X)), .03))
    v.cut(v.rodx(0, 0, .735, 11, 14), r=.02)
    v.add(v.rodx(0, ROD_Z, .575, 12.0, 12.98, .06))
    v.cut(v.rodx(0, ROD_Z, .20, 12.7, 14), r=.04)
    for r_ in (.34, .46):
        v.cut(full(v, np.minimum(.030 - np.abs(np.hypot(v.Y, v.Z - ROD_Z) - r_), v.X - 12.93)))
    return v.mesh()


def spring():
    return B.at(B.spring(.50, .062, 15, 7.6, 22, 9), (4.2, 0, ROD_Z))


def barrel():
    v = vol((BREECH - .1, MUZZLE + .12), (-1.0, 1.0), (-1.6, 1.12), .022)
    v.add(v.rodx(0, 0, .725, BREECH + .9, MUZZLE, .06))
    v.add(v.rodx(0, 0, .815, BREECH + .02, PORT1 - .02, .03))
    hood = np.minimum(np.minimum(v.X - BREECH - .02, PORT1 - .02 - v.X), np.minimum(np.minimum(HW - .05 - np.hypot(v.Y, v.Z), v.Z), .80 - np.abs(v.Y)))
    v.add(full(v, hood), r=.04)
    v.add(v.box((-.35, 1.35), (-.34, .34), (-1.5, -.3), r=.08), r=.05)
    v.cut(v.rodx(0, 0, .573, -4, 15))
    v.cut(v.rodx(0, 0, lambda x: .573 + .045 * ss(.42, .28, x), -4, 1.0), r=.02)
    v.cut(v.rodx(0, 0, lambda x: .573 + .10 * ss(MUZZLE - .12, MUZZLE, x), MUZZLE - .2, 15), r=.03)
    for k in range(6):
        a = 2 * math.pi * k / 6
        q = [(MUZZLE - 3.05 + 3.0 * t, .573 * math.cos(a - .8 * t), .573 * math.sin(a - .8 * t)) for t in np.linspace(0, 1, 5)]
        for p, r in zip(q, q[1:]):
            v.cut(v.capsule(p, r, .05))
    v.cut(v.capsule((-3.6, 0, -1.25), (BREECH + .3, 0, -.12), .58), r=.05)
    return v.mesh()


def sights():
    a = vol((-6.1, -4.4), (-1.0, 1.0), (.75, 1.85), .015)
    a.add(a.plate(fil([(-5.92, .95), (-5.92, 1.56), (-5.62, 1.66), (-5.30, 1.62), (-4.62, 1.18), (-4.60, .95)], .07), a.map(lambda x, z: .80 - .12 * ss(1.2, 1.66, z)), r=.05))
    a.cut(a.box((-9, -4), (-.16, .16), (1.36, 3), r=.03), r=.015)
    a.cut(a.box((-9, -5.84), (-.52, .52), (1.02, 1.24), r=.03))
    b = vol((11.0, 12.3), (-.3, .3), (.95, 1.75), .012)
    b.add(b.plate(fil([(11.2, .98), (11.42, 1.44), (11.62, 1.58), (11.86, 1.58), (12.08, 1.40), (12.12, .98)], .08), .135, r=.035))
    return join([a.mesh(), b.mesh()])


def whitebar():
    v = vol((-6.0, -5.7), (-.6, .6), (.95, 1.32), .010)
    v.add(v.box((-5.90, -5.78), (-.505, .505), (1.035, 1.225), r=.03))
    return v.mesh()


def extractor():
    """The end of it, behind; and the firing pin's stop."""
    v = vol((REAR - .1, REAR + .4), (-.6, .6), (-.8, .8), .012)
    v.add(v.box((REAR - .0, REAR + .12), (-.43, .43), (-.70, .58), r=.05))
    v.cut(v.rodx(0, .05, .17, -9, 9), r=.02)
    v.add(v.rodx(0, .05, .13, REAR - .03, REAR + .2, .03))
    return v.mesh()


# ================================================================ the frame
def frame():
    v = vol((-9.6, 8.8), (-1.45, 1.45), (-12.0, -1.0), .030)
    d1 = v.side(fil(FRAME, (.05, .05, .25, .3, .8, .8, .5, .3, .3, .2)))
    v.add(v.plate(d1, v.map(lambda x, z: 1.12 - .06 * ss(3.2, 4.4, x)), r=.16))
    v.F = v.meet(v.F, full(v, np.where(v.X > 3.2, (1.05 + 2.34 - np.abs(v.Y) + v.Z - .42) / math.sqrt(2), 9)), .10).astype(np.float32)
    d = v.side(fil(GRIP, (.05, .05, .5, 1, 1, .25, .35, .6, 1.2, 1.5, 1.5, 1, .5)))
    v.add(v.plate(d, v.map(lambda x, z: 1.02 + 0 * x), r=.30), r=.18)
    g = np.minimum(v.side(fil(GUARD, (.1, .3, .8, .9, .7, .6, .6, .5, .1, .1))), -v.side(spline(BOW, 8, closed=True)))
    v.add(v.plate(g, .52, r=.13), r=.10)
    G = d[:, None, :]                               # lines down the front and the arched back of the grip
    a = np.abs(((v.Y + .095) % .19) - .095)
    v.cut(full(v, np.minimum(np.minimum(.045 - a, .05 - G), np.minimum(np.minimum(v.X - (MX(0) + LEAN * v.Z + .8), -5.1 - v.Z), np.minimum(v.Z + 10.7, .66 - np.abs(v.Y))))))
    v.cut(full(v, np.minimum(np.minimum(.045 - a, .05 - G), np.minimum(np.minimum((MX(0) + LEAN * v.Z - 1.2) - v.X, -6.9 - v.Z), np.minimum(v.Z + 10.9, .66 - np.abs(v.Y))))))
    v.cut(full(v, np.minimum(np.minimum(.030 - np.abs(v.Z + 6.35 + .32 * (v.X + 7.6)), .06 - G), -6.9 - v.X)))      # where the spring housing slides in
    # the well, open from end to end, its mouth funnelled
    z = np.array([-1.0, -12.4])
    e = v.side([(MX(z[0]) - 1.80, z[0]), (MX(z[0]) + 1.80, z[0]), (MX(z[1]) + 1.80, z[1]), (MX(z[1]) - 1.80, z[1])])
    v.cut(v.plate(e, .72, r=.08))
    k = np.clip((-10.9 - v.Z) / .5, 0, 1)
    v.cut(full(v, np.minimum(np.minimum(.72 + .20 * k - np.abs(v.Y), -10.8 - v.Z), e[:, None, :] + .10 * k)), r=.05)
    # what lies in it
    v.cut(v.box((-.6, 1.6), (-.40, .40), (-1.6, 0), r=.05))
    v.cut(v.rodx(0, ROD_Z, .60, 1.4, 20), r=.02), v.cut(v.box((1.4, 20), (-.60, .60), (ROD_Z, 0)))
    v.cut(v.capsule((-4.2, 0, -1.62), (-.6, 0, -.40), .62), r=.03)
    v.cut(v.box((-9.5, -5.85), (-.36, .36), (-2.35, 0), r=.10), r=.04)
    v.cut(v.box((-1.7, .15), (-.36, .36), (-3.9, -2.2), r=.06), r=.03)
    v.cut(v.rody(BUTTON[0], BUTTON[2], .42, .7, 3), r=.03), v.cut(v.rody(BUTTON[0], BUTTON[2], .36, -3, -.7), r=.03)
    for x, z_, r_ in ((-6.62, -1.62, .16), (-5.55, -2.75, .13), (-8.35, -10.35, .17)):                      # pins
        v.cut(full(v, np.minimum(np.abs(np.hypot(v.X - x, v.Z - z_) - r_ - .02) * -1 + .022, np.abs(v.Y) - .90)))
    v.cut(v.capsule((-3.4, 1.0, -11.35), (-3.6, .8, -11.0), .16), r=.07)
    v.cut(v.capsule((8.5, -1.0, -2.2), (8.2, -.95, -2.35), .10), r=.05)
    return v.mesh()


def tang():
    """The grip safety: the tail over the web of the hand, down to where the palm presses it."""
    v = vol((-8.8, -5.7), (-.95, .95), (-6.3, -1.2), .020)
    P = fil([(-6.45, -1.75), (-7.3, -2.02), (-8.25, -1.72), (-8.52, -1.92), (-8.30, -2.42), (-7.55, -2.82), (-7.05, -3.4), (-7.12, -4.2), (-7.62, -5.35), (-7.58, -5.85), (-6.9, -5.8), (-6.5, -4.2), (-6.2, -2.6)], (.2, .4, .16, .16, .4, .5, .6, .8, .4, .15, .3, .5, .3))
    v.add(v.plate(P, v.map(lambda x, z: .70 + .06 * ss(-7.4, -8.3, x)), r=.18))
    v.cut(v.box((-9, 0), (-.34, .34), (-2.05, 0), r=.10), r=.05)
    return v.mesh()


def trigger():
    """Short, with three holes through its shoe, and lines down its face."""
    v = vol((-1.8, .75), (-.4, .4), (-4.4, -2.3), .014)
    v.add(v.plate(fil([(-1.6, -2.62), (-.1, -2.62), (.12, -2.95), (.06, -3.4), (.22, -3.95), (.30, -4.12), (-.02, -4.12), (-.42, -3.75), (-1.6, -3.70)], (.1, .2, .3, .4, .2, .06, .15, .3, .1)), .30, r=.07))
    for x, z in ((-.34, -3.12), (-.82, -3.12), (-1.30, -3.12)):
        v.cut(v.rody(x, z, .155, -2, 2), r=.03)
    for i in range(5):
        y = (i - 2) * .10
        P = spline([(.10, -2.75), (.13, -3.1), (.08, -3.45), (.20, -3.9)], 5)
        for a, b in zip(P, P[1:]):
            v.cut(v.capsule((a[0] + .012, y, a[1]), (b[0] + .012, y, b[1]), .026))
    return v.mesh()


# ================================================================ what the kit turns
def about(part, c, deg):
    v, f, b = part
    a = math.radians(deg)
    x, z = v[:, 0] - c[0], v[:, 2] - c[2]
    return np.c_[c[0] + x * math.cos(a) + z * math.sin(a), v[:, 1], c[2] - x * math.sin(a) + z * math.cos(a)].astype(np.float32), f, b


def hammer():
    """A spur, cross cut, wide enough for a glove. Drawn fallen, then cocked."""
    px, pz = HAMMER[0], HAMMER[2]
    v = vol((px - 2.1, px + .9), (-.55, .55), (pz - .6, pz + 2.6), .014)
    v.add(v.plate(fil([(px - .40, pz - .1), (px - .32, pz + .9), (px - .62, pz + 1.55), (px + .42, pz + 2.0), (px + .50, pz + .8), (px + .42, pz - .1)], .18), .30, r=.05))
    v.add(v.rody(px, pz, .46, -.30, .30, .05), r=.05)
    P = spline([(px - .05, pz + 1.72), (px - .70, pz + 1.86), (px - 1.35, pz + 1.72), (px - 1.75, pz + 1.86)], 10)
    v.add(v.plate(P, v.map(lambda x, z: .30 + .12 * ss(px - .5, px - 1.2, x)), r=.10, width=np.interp(np.linspace(0, 1, len(P)), [0, .5, 1], [.62, .42, .26])), r=.10)
    for i in range(7):
        x = px - 1.72 + i * .15
        z = float(np.interp(x, P[::-1, 0], P[::-1, 1])) + .20
        v.cut(v.capsule((x, -1, z), (x, 1, z), .040))
    return about(v.mesh(), HAMMER, -FALL)


def stop():
    v = vol((-2.6, 2.1), (1.02, 1.66), (-2.5, -.75), .015)
    v.add(v.plate(fil([(1.95, -1.42), (1.92, -2.05), (1.2, -2.08), (.3, -1.90), (-.55, -1.98), (-2.05, -2.08), (-2.25, -1.62), (-2.05, -1.22), (-.9, -1.16), (.02, -.98), (.45, -1.30)], (.25, .25, .3, .4, .3, .2, .2, .2, .2, .1, .3)), .105, r=.035, y=1.235))
    v.add(v.plate(fil([(-2.12, -1.98), (-2.18, -1.30), (-1.15, -1.26), (-1.05, -1.90)], .14), .13, r=.05, y=1.42), r=.05)
    for i in range(5):
        for sg in (1, -1):
            a = (-2.1 + i * .22, -1.98 if sg > 0 else -1.24)
            v.cut(v.capsule((a[0], 1.575, a[1]), (a[0] + .55, 1.575, a[1] + sg * .72), .036))
    v.add(v.rody(STOP[0], STOP[2], .30, 1.1, 1.42, .06), r=.02)
    return v.mesh()


def button():
    v = vol((BUTTON[0] - .5, BUTTON[0] + .5), (.6, 1.62), (BUTTON[2] - .5, BUTTON[2] + .5), .012)
    v.add(v.rody(BUTTON[0], BUTTON[2], .385, .7, 1.48, .06))
    a, b = v.X + v.Z, v.X - v.Z
    g = np.minimum(np.abs((a % .22) - .11), np.abs((b % .22) - .11))
    v.cut(full(v, np.minimum(np.minimum(.035 - g, v.Y - 1.42), .32 - np.hypot(v.X - BUTTON[0], v.Z - BUTTON[2]))))
    return v.mesh()


def safety():
    """A big one, both sides: down, it fires."""
    x, z = SAFE[0], SAFE[2]
    v = vol((x - .6, x + 2.9), (1.0, 1.85), (z - .8, z + .9), .015)
    v.add(v.rody(x, z, .36, 1.06, 1.42, .06))
    v.add(v.plate(fil([(x - .34, z - .30), (x - .30, z + .42), (x + .8, z + .38), (x + 2.5, z + .10), (x + 2.62, z - .20), (x + 2.3, z - .34), (x + .9, z - .22)], (.15, .2, .3, .12, .1, .15, .3)), .10, r=.035, y=1.24))
    v.add(v.box((x + .95, x + 2.48), (1.25, 1.72), (z - .24, z + .06), r=.07), r=.05)
    for i in range(7):
        v.cut(v.capsule((x + 1.08 + i * .20, 1.3, z + .085), (x + 1.08 + i * .20, 2, z + .085), .040))
    a = v.mesh()
    ax = vol((x - .25, x + .25), (-1.15, 1.15), (z - .25, z + .25), .03)
    ax.add(ax.rody(x, z, .18, -1.12, 1.12))
    return join([a, B.at(a, mirror=True), ax.mesh()])


# ================================================================ the grips
def grip(sg):
    """Dark wood, coarse chequering with a diamond left round each screw."""
    v = vol((-8.5, -1.8), (.95, 1.95) if sg > 0 else (-1.95, -.95), (-11.4, -3.3), .021)
    d = v.side(fil(PANEL, (.4, .2, .6, .8, .8, .25, .25, .25, .8, .8, .5)))
    x, z = np.meshgrid(v.x, v.z, indexing='ij')
    h = 1.12 + .56 * np.sqrt(np.clip(1 - (1 - np.clip(d / 1.35, 0, 1)) ** 2.2, 0, 1))
    c = d - .30
    u0, w0 = (x * math.cos(.305) + z * math.sin(.305)), (-x * math.sin(.305) + z * math.cos(.305))                # along the grip and across it
    dia = np.min([np.abs((x - a) * math.cos(.305) - (z - b) * math.sin(.305)) / .72 + np.abs((x - a) * math.sin(.305) + (z - b) * math.cos(.305)) / 1.25 - 1 for a, b in SCREWS], 0) * .6
    keep = np.minimum(c, dia)
    p = .235
    tri = lambda q: np.abs(((q / p) % 1) - .5) * 2
    cut = np.maximum(1 - tri(u0 * .86 + w0 * .51) / .62, 1 - tri(u0 * .86 - w0 * .51) / .62).clip(0, 1)
    rub = np.exp(-(((x + 5.1) / 1.0) ** 2 + ((z + 7.2) / 1.9) ** 2) ** 1.4)
    h = h - .085 * cut * (1 - .65 * rub) * ss(0, .03, keep) - .014 * rub - .045 * np.exp(-(keep / .032) ** 2)
    if sg > 0:                                      # where the plate is let in, the wood is gone
        q = v.side(fil(PLATE, .12))
        h = np.where(q > -.03, 1.12 + (h - 1.12) * .30, h)
        h = h - .05 * np.exp(-((x + 5.6 - .5 * np.sin(z * 2.4) * .3) / .045) ** 2) * ((z > -8.8) & (z < -7.2))      # the split, running on up from it
    v.add(v.meet(full(v, np.minimum(h[:, None, :].astype(np.float32) - sg * v.Y, sg * v.Y - 1.02)), full(v, d[:, None, :]), .07))
    for a, b in SCREWS:
        v.cut(v.rody(a, b, .37, *sorted((sg * 1.55, sg * 3))), r=.04)
    return v.mesh()


def plate():
    """The mend on the left grip."""
    v = vol((-8.5, -3.4), (.95, 1.95), (-11.4, -8.5), .018)
    d = v.side(fil(PANEL, (.4, .2, .6, .8, .8, .25, .25, .25, .8, .8, .5)))
    h = 1.12 + .56 * np.sqrt(np.clip(1 - (1 - np.clip(d / 1.35, 0, 1)) ** 2.2, 0, 1)) + .02
    q = np.minimum(v.side(fil(PLATE, .12)), d)
    v.add(v.meet(full(v, np.minimum(h[:, None, :].astype(np.float32) - v.Y, v.Y - 1.10)), full(v, q[:, None, :]), .05))
    a, b = SCREWS[1]
    v.cut(v.rody(a, b, .42, 1.60, 3), r=.03)
    for x, z in ((-4.3, -9.75), (-4.55, -10.55), (-7.45, -9.25)):
        v.cut(v.rody(x, z, .125, 1.2, 3))
    return v.mesh()


def screws():
    out = [B.at(B.screw(.33, 'slot', t), (x, -1.60, z)) for (x, z), t in zip(SCREWS, (28, -52))]
    x, z = SCREWS[0]
    out.append(B.at(B.screw(.33, 'slot', 71), (x, 1.60, z), (0, 0, 180)))
    for x, z, y in ((-4.3, -9.75, 1.40), (-4.55, -10.55, 1.38), (-7.45, -9.25, 1.42)):                       # three little rivets
        out.append(B.at(B.screw(.115, 'rivet'), (x, y, z), (0, 0, 180)))
    return join(out)


def bigscrew():
    """Off something bigger."""
    x, z = SCREWS[1]
    return B.at(B.screw(.41, 'hex', 12), (x, 1.70, z), (0, 0, 180))


# ================================================================ the magazine, and what is in it
def magazine():
    v = vol((-8.1, -1.0), (-.8, .8), (-11.9, -1.0), .023)
    ln = lambda x0, x1, a, b: [(MX(a) + x0, a), (MX(a) + x1, a), (MX(b) + x1, b), (MX(b) + x0, b)]
    v.add(v.plate(fil(ln(-1.73, 1.73, -1.22, -11.55), (.10, .40, .1, .1)), .66, r=.20))
    v.cut(v.plate(ln(-1.64, 1.64, -1.42, -11.3), .615, r=.20))
    v.cut(v.box((-9, 9), (-.42, .42), (-2.0, 0)), r=.03)
    v.cut(v.box((MX(-1.6) + 1.0, 9), (-3, 3), (-1.95, 0)), r=.05)
    for k in range(1, N - 1):                       # the holes, one a round
        z = ROUNDS[k][1]
        for sg in (1, -1):
            v.cut(full(v, np.minimum(.34 - np.hypot(v.X - (MX(z) + .10), v.Z - z), sg * v.Y - .3)), r=.03)
    return v.mesh()


def base():
    v = vol((-8.4, -3.6), (-1.05, 1.05), (-12.35, -11.0), .022)
    P = fil([(-7.98, -11.60), (-4.10, -11.38), (-3.98, -11.62), (-4.02, -12.02), (-8.02, -12.16), (-8.12, -11.9)], (.06, .06, .08, .14, .14, .08))
    v.add(v.plate(P, .92, r=.12))
    return v.mesh()


def round_at(x, y, z):
    return B.cartridge(CASE, CASE, .573, CASE_L, NOSE, 0.0, CASE, 'round', (x, y, z))


def build():
    out = dict(slide=slide(), bushing=bushing(), spring=spring(), barrel=barrel(), sights=sights(), whitebar=whitebar(), extractor=extractor(), frame=frame(), tang=tang(), trigger=trigger(), hammer=hammer(), stop=stop(), button=button(), safety=safety(),
               gripl=grip(1), gripr=grip(-1), plate=plate(), screws=screws(), bigscrew=bigscrew(), magazine=magazine(), base=base())
    out['cbrass'], out['clead'] = round_at(BREECH + .03, 0, 0)
    for k, (y, z) in enumerate(ROUNDS, 1):
        out['brass%d' % k], out['lead%d' % k] = round_at(MX(z) - 1.62, y, z)
    return {n: ((v * K).astype(np.float32), f, c) for n, (v, f, c) in out.items()}


MADE = dict(slide=('steel', 60000), bushing=('steel', 9000), spring=('steel', 4500), barrel=('steel', 20000), sights=('blued', 5000), whitebar=('white_paint', 400), extractor=('steel', 1500), frame=('blued', 52000), tang=('blued', 7000), trigger=('steel', 6000),
            hammer=('steel', 8000), stop=('blued', 8000), button=('steel', 4000), safety=('blued', 10000), gripl=('walnut', 26000), gripr=('walnut', 34000), plate=('steel', 6000), screws=('steel', 5000), bigscrew=('steel', 1800), magazine=('blued', 18000),
            base=('blued', 3000), cbrass=('brass', 1200), clead=('copper', 800), **{'brass%d' % k: ('brass', 900) for k in range(1, N + 1)}, **{'lead%d' % k: ('copper', 600) for k in range(1, N + 1)})

# ---- in the game: everything below is grown by K, as the parts are
G = lambda p: tuple(float(q) * K for q in p)
MOUNTS = dict(muzzle=(G((MUZZLE + .02, 0, 0)), 'body'), top=(G((-3.2, 0, 1.12)), 'charge'), side=(G((6.0, 1.06, -1.75)), 'body'), under=(G((6.2, 0, -2.34)), 'body'), magazine=(G((-6.0, 0, -12.1)), 'mag'), charm=(G((-8.6, 0, -11.4)), 'body'))
_I = [1, 0, 0, 0, 1, 0, 0, 0, 1]
_at = lambda k: np.array([MX(ROUNDS[k][1]) - 1.62, *ROUNDS[k]])
SAME = {'%s%d' % (n, k + 1): ['%s1' % n, _I, ((_at(k) - _at(0)) * K).tolist()] for n in ('brass', 'lead') for k in range(1, N)}


def dim(part, p):
    """How much of the picture a place is worth."""
    p = p / K
    r = np.hypot(p[:, 1], p[:, 2])
    if part == 'barrel':
        return np.where((r < .66) & (p[:, 0] < MUZZLE - 1.5) & (p[:, 0] > 1.0), .12, np.where((p[:, 0] > PORT1 + .2) & (p[:, 0] < 12.0), .3, 1.0))
    if part == 'slide':
        inside = (r < .86) | ((np.abs(p[:, 1]) < .81) & (p[:, 2] < .1) & (p[:, 2] > -1.25)) | (np.hypot(p[:, 1], p[:, 2] - ROD_Z) < .62)
        return np.where(inside & (p[:, 0] > REAR + .3) & (p[:, 0] < 12.4), .25, 1.0)
    if part == 'frame':
        x, y, z = p[:, 0], np.abs(p[:, 1]), p[:, 2]
        well = (y < .74) & (np.abs(x - MX(z)) < 1.84) & (z > -10.9)
        let = (y > .98) & (y < 1.06) & (z < -3.7) & (z > -11.0) & (x > -8.1) & (x < -2.2)
        top = (y < .66) & (z > -2.2) & (x > -2.0)
        return np.where(let, .08, np.where(well, .2, np.where(top, .35, 1.0)))
    if part in ('gripl', 'gripr', 'plate'):
        return np.where(np.abs(p[:, 1]) < 1.06, .08, 1.0)
    if part == 'magazine':
        return np.where((np.abs(p[:, 1]) < .625) & (np.abs(p[:, 0] - MX(p[:, 2])) < 1.66) & (p[:, 2] < -1.5), .15, 1.0)
    if part == 'spring':
        return np.full(len(p), .3)
    return np.ones(len(p))


if __name__ == '__main__':
    import time
    ROUGH = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    t = time.time()
    json.dump(dict(parts=MADE, pack='plain', sky='gun', same=SAME), open(os.path.join(HERE, 'weapon.json'), 'w'))
    save(os.path.join(HERE, 'parts.npz'), build())
    print('%.0f s' % (time.time() - t))
