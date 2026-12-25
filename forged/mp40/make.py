"""Weapons of Saturn's MP40, forged, in sections. "WoS is loud, punchy, tough" (his words, 2026-12-24 10:21): Doom's voice, a few steps to the left of Vanilla.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

A real MP40 (630 mm folded, a 251 mm barrel, 32 rounds, an open bolt) at 1.15 of life, fattened as the drawings are: MPGNA0 (from behind: a big round cap, a bright steel strap down the middle of it, a round-headed handle on the
left, a ring for a front sight), MP4RD0 (a black tube with two long ribs down its back, a slab of a lower with a panel in it), MPICA0 (from the side: a fat sleeve ahead of the magazine, a thin barrel).
x = 0 at the trigger, z = 0 at the bore, y to its left, cm. A section is made where it is on the gun and moved to its own joint at the end (AT). The joints' sizes are the whole class's: ../tools/joints.py.

What is its own and why:
  holes      this set's mark. A row of them along the tube, so that the bolt is seen to run; one big one through the well; and the magazine is holed all the way down: brass, or no brass.
  strap      the bright plate of the drawing, seen all day: it goes over the cap and holds the stock's hinge.
  staples    the lower cracked beside the well, where a magazine has been slammed for years, and somebody stitched it cold with five iron staples a side.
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
from forge2.forged.kit.solids import Vol, join, spline, turned  # noqa: E402
from joints import RIFLE as J_  # noqa: E402

ROUGH = [1.0]
both = (1, -1)
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
R, BACK, J = 2.45, -9.6, 30.4                   # the tube: its outside, its back, the face the barrel stands on
MUZZLE = 58.2
LAND = 2.62                                     # the flat the sight stands on
AT = dict(barrel=(J, 0, 0), front=(J, 0, 0), stock=(BACK, 0, 0), top=(13.4, 0, LAND))
EYE = 4.75                                      # the line of sight over the bore
SLOT, HZ = (5.6, 18.6), .35                     # the handle's slot, and how high it runs
# a small sloped housing on the tube behind the sight, its glass looking back at him, under the line of sight
COUNTER = dict(look='Number in the Gun', at=(6.5, 0, 3.29), size=1.75, says='32', face=((4.95, 2.76), (8.05, 3.82), 2.5), why='a war gun with a gauge riveted on by an armourer: black glass in a steel housing, as the dials on the set\'s big guns')
# all six looks of the menu, measured on this gun: forge2/ammo_looks.py's PLACE, in the gun's own cm (arc: how far ahead, its size, how many marks). Looked at: ../tools/six.py
SIX = dict(k=.9, d=2, left=(1.6, 2.3), metal=((4.95, 2.76), (8.05, 3.82), 2.5), plate=(-1.4, 4.3, 3.3), side=(24.4, .25, 3.0, 1.4), tube=(-7.0, 4.2, 1.80, .32), arc=(9.0, .85, 16))
RACK, FACE = 11.2, 27.0                         # how far the bolt goes, and its face when it is home
PORT = (20.9, 26.7, -.55, 1.40)
MX, MW, MH = 24.4, 4.0, 1.18                    # the magazine: its middle, how long, half its thickness
WELL = (21.1, 27.7)
MTOP, MBOT, N = -1.35, -23.4, 32
CASE, PITCH = .555, .655
ROUNDS = [(.43 * (1 if k % 2 == 0 else -1), -1.92 - PITCH * k) for k in range(N)]


def vol(x, y, z, v=.03):
    return Vol(x, y, z, v * ROUGH[0])


def full(v, a):
    return np.broadcast_to(np.asarray(a, np.float32), v.F.shape)


def fil(Q, r, n=8):
    """A closed outline with its corners rounded: r, one number or one a corner."""
    Q = [np.array(p, float) for p in Q]
    rr, out = np.broadcast_to(np.asarray(r, float), len(Q)), []
    for i, p in enumerate(Q):
        a, b = Q[i - 1] - p, Q[(i + 1) % len(Q)] - p
        la, lb = np.linalg.norm(a), np.linalg.norm(b)
        k = min(rr[i], la * .48, lb * .48)
        q, s = p + a / la * k, p + b / lb * k
        out += [(1 - t) ** 2 * q + 2 * t * (1 - t) * p + t * t * s for t in np.linspace(0, 1, n)]
    return np.array(out)


def fat(v, Q, half, soft, r=.06, y=0.0, pw=2.2, low=.62):
    """A plate whose two faces swell, as a moulded shell does. Gives back how thick it is, too."""
    d = Q if isinstance(Q, np.ndarray) and Q.shape == (len(v.x), len(v.z)) else v.side(Q)
    t = 1 - np.clip(d / soft, 0, 1)
    h = (half * (low + (1 - low) * np.sqrt(np.clip(1 - t ** pw, 0, 1)))).astype(np.float32)
    return v.plate(d, h, r=r, y=y), h, d


def lathe(v, prof, e=.05, z=0.0):
    """A turned bar along x: [(x, radius)], straight between."""
    px, pr = np.array(prof, float).T
    rr = np.interp(v.x, px, pr).astype(np.float32)[:, None, None]
    return v.meet(full(v, rr - np.hypot(v.Y, v.Z - np.float32(z))), np.minimum(v.X - np.float32(px[0]), np.float32(px[-1]) - v.X), e)


def line_round(v, x, r, w=.05, deep=.07, z=0.0):
    """A line turned in a round thing."""
    v.cut(full(v, np.minimum(w - np.abs(v.X - np.float32(x)), np.hypot(v.Y, v.Z - np.float32(z)) - np.float32(r - deep))), .025)


def knurl(v, x0, x1, r, n=40, deep=.10):
    a = np.arctan2(v.Y, v.Z)
    v.cut(full(v, np.minimum(np.minimum(np.hypot(v.Y, v.Z) - (r - deep * (.5 + .5 * np.cos(a * n))), v.X - x0), x1 - v.X)), .02)


def hole(v, x, deg, r, deep=0.0, lip=.05, long=0.0):
    """A round hole through a wall, looking from the axis: deg from the top toward the left."""
    a = math.radians(deg)
    u = v.Y * math.cos(a) - v.Z * math.sin(a)
    w = v.Y * math.sin(a) + v.Z * math.cos(a)
    v.cut(full(v, np.minimum(np.float32(r) - np.hypot(np.maximum(np.abs(v.X - np.float32(x)) - np.float32(long), 0), u), w - np.float32(deep))), lip)


# ================================================================ the body
def tube():
    """The receiver: one fat tube. The bolt can be watched through it."""
    v = vol((BACK - .1, J + .1), (-2.95, 2.95), (-2.75, 2.95), .031)
    v.add(lathe(v, [(BACK, 2.52), (BACK + .5, 2.60), (BACK + 1.0, 2.60), (BACK + 1.2, R), (18.6, R), (18.75, 2.64), (20.1, 2.64), (20.25, R), (27.7, R), (27.9, 2.68), (J - .25, 2.68), (J, 2.55)], .05))
    # the land the sight stands on, and the two long ribs that run up to it
    a, b = AT['top'][0] - J_['FOOT_L'] / 2 - .12, AT['top'][0] + J_['FOOT_L'] / 2 + .12
    v.add(v.box((a, b), (-1.32, 1.32), (1.6, LAND), .08), .10)
    for s in both:
        v.add(v.capsule((BACK + 1.9, s * .62, R + .02), (a + .1, s * .62, R + .02), .24), .09)
    v.cut(v.capsule((BACK + 1.6, 0, R + .16), (a - .25, 0, R + .16), .20), .05)
    counters.cut(v, COUNTER, deep=1.9)
    # what is turned and milled in it
    for x in (BACK + 1.75, 28.55, 29.55):
        line_round(v, x, R if x < 0 else 2.68, .06, .09)
    a_ = np.arctan2(v.Y, v.Z)
    v.cut(full(v, np.minimum(np.minimum(np.hypot(v.Y, v.Z) - np.float32(2.55), .16 - np.abs(((a_ / (2 * math.pi) * 18 + .5) % 1 - .5) * (2 * math.pi / 18) * 2.68)), np.minimum(v.X - 28.72, 29.38 - v.X))), .04)      # a spanner's cuts in the collar
    # hollow, with a plug at each end: what stands there can come off, and there is no open end behind it
    v.cut(v.rodx(0, 0, 2.02, BACK + 1.0, 27.75, .05))
    v.cut(v.rodx(0, 0, J_['PLUG'] + .05, J - J_['PLUG_L'] - .08, 99), .06)
    v.cut(v.rodx(0, 0, .60, 26, 99), .04)
    v.cut(full(v, np.minimum(np.minimum(np.float32(2.10) - np.hypot(v.Y, v.Z), np.hypot(v.Y, v.Z) - np.float32(1.72)), v.X - np.float32(J - .14))), .03)      # a groove round the front's seat
    v.cut(v.rodx(0, 0, 1.95, -99, BACK + .16), .04)                                         # and the back: a sunk face, a ring, a stud
    v.cut(full(v, np.minimum(.10 - np.abs(np.hypot(v.Y, v.Z) - np.float32(1.25)), np.float32(BACK + .30) - v.X)), .03)
    v.add(v.rodx(0, 0, .62, BACK - .02, BACK + .5, .08), .05)
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.cut(full(v, np.minimum(.20 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.float32(BACK + .42) - v.X)), .03)
    # the port, with a rolled lip
    x0, x1, z0, z1 = PORT
    v.add(full(v, np.minimum(np.minimum(v.box((x0 - .34, x1 + .34), (-9, 0), (z0 - .30, z1 + .30), .30), 2.62 - np.hypot(v.Y, v.Z)), np.hypot(v.Y, v.Z) - 2.2)), .08)
    v.cut(v.box((x0, x1), (-9, -.4), (z0, z1), .22), .07)
    # the handle's slot, and at its back the hook that keeps the bolt open
    v.cut(v.box(SLOT, (.6, 9), (HZ - .46, HZ + .46), .30), .06)
    v.cut(v.box((SLOT[0], SLOT[0] + 1.05), (.6, 9), (HZ - .2, HZ + 1.55), .30), .06)
    for i in range(5):                                                                       # and the holes
        for s in both:
            hole(v, 8.35 + i * 2.35, s * (47 if s > 0 else 62), .52, 1.2, .07)
    for i in range(4):
        hole(v, 9.52 + i * 2.35, -97, .52, 1.2, .07)
    return v.mesh()


LOWER = [(BACK, -.9), (20.9, -.9), (20.9, -5.75), (6.4, -5.75), (4.9, -5.55), (-7.4, -5.55), (BACK, -4.6)]
CRACK = [(16.1, -5.8), (16.7, -4.9), (16.4, -4.2), (17.3, -3.3), (17.0, -2.6), (17.8, -1.2)]


def lower():
    """A slab under the tube, as MP4RD0 has it: a sunk panel with a line round it, three long ribs in the panel."""
    v = vol((BACK - .1, 21.0), (-2.2, 2.2), (-5.95, -.8), .031)
    s_, h, d = fat(v, fil(LOWER, (.05, .05, .15, .5, .6, .9, .5)), 2.06, 1.3, .10, low=.78)
    v.add(s_)
    pan = v.side(fil([(-8.2, -1.95), (14.6, -1.95), (14.6, -4.7), (5.6, -4.95), (-6.8, -4.75), (-8.2, -4.0)], (.4, .4, .5, .8, .7, .5)))
    skin = np.abs(v.Y) - h[:, None, :]
    v.cut(full(v, np.minimum(pan[:, None, :], skin + .13)), .05)
    v.cut(full(v, np.minimum(.045 - np.abs(pan[:, None, :] + .28), skin + .075)), .02)
    for s in both:
        for i in range(3):
            z = -2.72 - .62 * i
            v.add(v.capsule((-6.9 + .3 * i, s * 1.82, z), (13.6, s * 1.82, z), .17), .06)
        for p, q in zip(CRACK, CRACK[1:]):                                                   # cracked right through beside the well
            v.cut(v.capsule((p[0], s * 2.10, p[1]), (q[0], s * 2.10, q[1]), .065))
    return v.mesh()


def staples():
    """Five a side, bent out of fence wire, driven in hot."""
    out = []
    for s in both:
        for i, t in enumerate((.10, .30, .50, .70, .90)):
            q = np.interp(t * (len(CRACK) - 1), range(len(CRACK)), [p[0] for p in CRACK]), np.interp(t * (len(CRACK) - 1), range(len(CRACK)), [p[1] for p in CRACK])
            z = min(max(q[1], -5.05), -1.65)
            a = math.radians((3, -5, 2, -3, 6)[i])
            L = (.88, .78, .92, .80, .86)[i]
            P = [(-L, -.55), (-L, .06), (-L + .10, .20), (0, .24), (L - .10, .20), (L, .06), (L, -.55)]
            y = 2.03 if -4.6 < z < -1.9 else 1.95
            P = spline([(q[0] + u * math.cos(a), s * (y + w), z + u * math.sin(a)) for u, w in P], 7)
            out.append(B.tube(P, .155, 10))
    return join(out)


def well():
    """Steel, deep, with a hole through it that a thumb would fit: the magazine is seen in it."""
    x0, x1 = WELL
    v = vol((x0 - .5, x1 + .5), (-2.35, 2.35), (-8.5, -.9), .028)
    v.add(v.box((x0, x1), (-1.86, 1.86), (-7.4, -1.0), .38))
    v.add(v.box((x0 - .28, x1 + .28), (-2.10, 2.10), (-8.25, -7.15), .34), .16)               # the lip it is fed through
    for z in (-2.35, -6.65):
        v.add(v.box((x0 - .12, x1 + .12), (-1.99, 1.99), (z - .24, z + .24), .13), .07)
    v.add(full(v, np.minimum(np.minimum(1.52 - np.hypot(v.X - np.float32(MX), v.Z + 4.5), np.hypot(v.X - np.float32(MX), v.Z + 4.5) - .9), 2.02 - np.abs(v.Y))), .08)
    v.cut(v.rody(MX, -4.5, 1.10, -9, 9), .09)
    v.cut(v.box((MX - MW / 2 - .06, MX + MW / 2 + .06), (-MH - .06, MH + .06), (-99, 99), .14))
    m = v.box((MX - MW / 2 - .06, MX + MW / 2 + .06), (-MH - .06, MH + .06), (-99, 99), .14)
    v.cut(full(v, np.minimum(m + .55 * np.clip((-7.55 - v.Z) / .7, 0, 1), -7.5 - v.Z)), .05)    # funnelled
    v.cut(v.rodx(0, 0, 2.40, -99, 99))                                                        # it is the tube's shape where it meets it
    return v.mesh()


def catch():
    """The magazine's release, on the left behind the well: a ribbed block to hit with a thumb."""
    v = vol((19.0, 22.6), (1.6, 2.95), (-3.3, -1.2), .020)
    v.add(v.box((19.3, 22.3), (1.7, 2.42), (-3.0, -1.5), .16))
    v.add(v.box((19.35, 20.9), (2.2, 2.78), (-3.02, -1.48), .15), .08)
    for i in range(4):
        x = 19.62 + i * .32
        v.cut(v.box((x, x + .15), (2.62, 9), (-9, 9), .02), .03)
    v.cut(v.rody(21.65, -2.25, .24, 2.3, 9), .03)
    return v.mesh()


GRIP = [(-1.8, -5.2), (-2.15, -7.0), (-3.5, -9.6), (-4.9, -12.6), (-5.55, -14.2), (-6.4, -14.75), (-9.9, -13.75), (-10.35, -12.9), (-9.3, -10.2), (-7.75, -7.6), (-6.95, -6.4), (-7.0, -5.2)]
GA = np.array([-3.75, -8.9]) / np.hypot(3.75, 8.9)                                             # which way the grip runs


def grip():
    """Bakelite, ribbed across: nine ribs a side with a border, a steel shoe under it."""
    v = vol((-10.7, -1.4), (-1.95, 1.95), (-14.95, -5.1), .028)
    s_, h, d = fat(v, fil(GRIP, (.05, .8, 2, 2, .5, .7, .7, .6, 2, 1.2, .5, .05)), 1.70, 1.5, .14, low=.42)
    v.add(s_)
    along = (v.x[:, None] + 4.4) * GA[0] + (v.z[None, :] + 5.4) * GA[1]
    pan = np.minimum(d - .42, np.minimum(along - 1.05, 7.75 - along)).astype(np.float32)
    f = np.abs((along / .78 + .5) % 1 - .5) * .78
    deep = (.20 * np.clip(1 - f / .20, 0, 1) ** .7).astype(np.float32)                         # a groove, round at its lips
    skin = np.abs(v.Y) - h[:, None, :]
    v.cut(full(v, np.minimum(pan[:, None, :], skin + deep[:, None, :] - .002)), .06)
    v.cut(full(v, np.minimum(.055 - np.abs(pan[:, None, :] + .10), skin + .08)), .025)
    v.cut(v.plate([(-4.4 + GA[0] * 8.35 - 6, -5.4 + GA[1] * 8.35 + 2.53), (-4.4 + GA[0] * 8.35 + 6, -5.4 + GA[1] * 8.35 - 2.53)], 9, r=0, width=.07) if False else full(v, np.minimum(.05 - np.abs(along - 8.22)[:, None, :], skin + .07)), .02)
    return v.mesh()


def guard():
    v = vol((-3.2, 6.2), (-.85, .85), (-10.0, -5.3), .022)
    L = spline([(-2.55, -7.2), (-1.55, -8.55), (.25, -9.35), (2.4, -9.2), (4.15, -8.1), (4.95, -6.6), (5.35, -5.45)], 12)
    v.add(v.plate(L, .66, r=.12, width=np.interp(np.linspace(0, 1, len(L)), [0, .3, .8, 1], [.50, .40, .42, .62])))
    v.add(v.box((3.9, 6.1), (-1.05, 1.05), (-6.0, -5.5), .12), .12)
    return v.mesh()


def trigger():
    v = vol((-2.2, 1.3), (-.5, .5), (-8.9, -5.2), .016)
    p = spline([(-.75, -5.3), (-1.05, -6.3), (-1.02, -7.2), (-.55, -8.0), (.25, -8.5)], 12)
    v.add(v.plate(p, .32, r=.10, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.86, .56, .30])))
    for y in (-.14, 0, .14):
        v.cut(v.plate(p + (.28, 0), .028, r=0, y=y, width=.12), .015)
    return v.mesh()


def bolt():
    """Bright, heavy, thrown forward for every shot. Its handle is the round-headed one the drawing shows on the left."""
    v = vol((11.6, FACE + .1), (-2.0, 2.0), (-2.0, 2.0), .026)
    v.add(lathe(v, [(11.8, 1.70), (12.1, 1.93), (FACE - .9, 1.93), (FACE - .7, 1.55), (FACE, 1.50)], .06))
    for x in (12.9, 13.35, 19.3, 19.75):
        line_round(v, x, 1.93, .07, .10)
    for i in range(5):                                                                         # cut across where the port shows it
        v.cut(v.box((22.0 + i * .52, 22.24 + i * .52), (-9, -1.55), (-.7, 1.5), .03), .03)
    v.cut(v.box((24.9, FACE + 1), (-9, -1.30), (.0, .62), .05), .03)                             # the extractor, in its slot
    v.add(v.box((25.0, FACE - .02), (-1.62, -1.2), (.08, .54), .06))
    v.cut(v.rodx(0, 0, .60, FACE - .16, 99), .03)
    v.cut(v.rodx(0, 0, .82, 0, 14.5), .04)
    return v.mesh()


def handle():
    x = SLOT[1] - .70
    v = vol((x - 1.35, x + 1.35), (1.4, 5.4), (HZ - 1.35, HZ + 1.35), .020)
    v.add(v.box((x - .55, x + .55), (1.5, 2.72), (HZ - .40, HZ + .40), .12))
    v.add(v.rody(x, HZ, .40, 2.0, 4.0, .05), .14)
    r = lambda y: .40 + .72 * np.sqrt(np.clip(1 - ((y - 4.40) / .78) ** 2, 0, 1))
    v.add(full(v, np.minimum(np.minimum(r(v.y)[None, :, None].astype(np.float32) - np.hypot(v.X - np.float32(x), v.Z - np.float32(HZ)), v.Y - 3.6), 5.12 - v.Y)), .08)
    v.cut(v.rody(x, HZ, .46, 5.0, 9, 0), .05)
    for y in (4.20, 4.60):
        v.cut(full(v, np.minimum(.045 - np.abs(v.Y - np.float32(y)), np.hypot(v.X - np.float32(x), v.Z - np.float32(HZ)) - np.float32(1.02))), .02)
    return v.mesh()


def telescope():
    """The spring's tube behind the bolt, in three draws."""
    return turned([(BACK + .9, 0), (BACK + .9, 1.10), (-2.2, 1.10), (-2.2, .94), (4.9, .94), (4.9, .78), (14.2, .78), (14.2, 0)], n=36)


def screws():
    out = [B.both(B.screw(.42, 'slot', a), (x, -y, z)) for x, y, z, a in ((-8.75, 1.88, -3.2, 25), (15.35, 2.03, -2.05, -40), (19.75, 2.00, -4.75, 12))]
    out += [B.both(B.screw(.30, 'pin'), (x, -y, z)) for x, y, z in ((-.75, 1.83, -5.18), (20.0, 2.03, -3.7))]
    out += [B.both(B.screw(.34, 'slot', 60), (-4.95, -1.62, -6.05))]
    return join(out)


# ---------------------------------------------------------------- what it eats
def magazine():
    """Straight, and holed all the way down, one hole a round: what is left in it is what is seen."""
    v = vol((MX - 2.35, MX + 2.35), (-1.4, 1.4), (MBOT - .1, MTOP + .1), .028)
    v.add(v.box((MX - MW / 2, MX + MW / 2), (-MH, MH), (MBOT, MTOP), .22))
    for z in np.arange(-9.2, MBOT + 1, -2.62):                                                 # pressed bands across it, between the holes
        for s in both:
            v.add(v.capsule((MX - 1.55, s * (MH - .10), z), (MX - .95, s * (MH - .10), z), .17), .05)
            v.add(v.capsule((MX + .95, s * (MH - .10), z), (MX + 1.55, s * (MH - .10), z), .17), .05)
    for x in (MX - MW / 2, MX + MW / 2):                                                       # a spine down its back and front
        v.add(v.capsule((x, 0, -8.6), (x, 0, MBOT + .4), .24), .10)
    v.cut(v.box((MX - 1.86, MX + 1.86), (-1.05, 1.05), (MBOT + .3, MTOP - .42), .30))
    v.cut(v.box((MX - 1.86, MX + 1.70), (-.50, .50), (-9, 9), .05), .04)                          # its lips
    for y, z in ROUNDS[1:]:
        v.cut(full(v, np.minimum(.44 - np.hypot(v.X - np.float32(MX - .35), v.Z - np.float32(z)), np.sign(y) * v.Y - .5)), .06)
    return v.mesh()


def foot():
    v = vol((MX - 2.7, MX + 2.9), (-1.75, 1.75), (MBOT - 1.2, MBOT + .4), .026)
    v.add(v.box((MX - 2.35, MX + 2.55), (-1.46, 1.46), (MBOT - .95, MBOT + .12), .24))
    for s in both:
        v.cut(v.capsule((MX - 1.7, s * 1.50, MBOT - .42), (MX + 1.9, s * 1.50, MBOT - .42), .13), .04)
    v.cut(v.rodx(0, 0, .1, 0, .1)), v.cut(full(v, np.minimum(.62 - np.hypot(v.X - np.float32(MX), v.Y), np.float32(MBOT - .80) - v.Z)), .05)
    return v.mesh()


def follower():
    z = ROUNDS[-1][1] - .62
    v = vol((MX - 2.0, MX + 2.0), (-1.1, 1.1), (max(z - .8, MBOT + .32), z + .3), .035)
    v.add(v.box((MX - 1.78, MX + 1.6), (-.98, .98), (max(z - .7, MBOT + .4), z + .1), .10))
    return v.mesh()


def round_at(x, y, z):
    return B.cartridge(CASE, .545, .505, 2.15, 1.15, 0, .56, 'round', (x, y, z))


BACKS = MX - 1.72                                                                                # where a round's base is


def body():
    out = dict(tube=tube(), lower=lower(), staples=staples(), well=well(), catch=catch(), grip=grip(), guard=guard(), trigger=trigger(), bolt=bolt(), handle=handle(), telescope=telescope(), screws=screws(), dial=counters.dial(COUNTER, ROUGH[0]), rivets=counters.rivets(COUNTER),
               magazine=magazine(), foot=foot(), follower=follower())
    for k, (y, z) in enumerate(ROUNDS, 1):
        out['brass%d' % k], out['lead%d' % k] = round_at(BACKS, y, z)
    out['cbrass'], out['clead'] = round_at(PORT[0] + 2.1, -.9, .35)                               # the empty one that flies
    return out


# ================================================================ barrels
def plug(v):
    """The end that goes into the body, and the first of the shank: the same on every barrel of the class."""
    v.add(v.rodx(0, 0, J_['PLUG'], J - J_['PLUG_L'], J + .5, .10))
    v.cut(v.rodx(0, 0, .56, -99, J - J_['PLUG_L'] + .5), .06)                                      # the chamber's mouth, shut a little way in
    v.cut(full(v, np.minimum(.07 - np.abs(v.X - np.float32(J - .42)), np.hypot(v.Y, v.Z) - np.float32(J_['PLUG'] - .09))), .02)


def rifled(v, end, bore=.48, n=6):
    for k in range(n):
        a = 2 * math.pi * k / n
        q = [(end - 2.6 + 2.7 * t, bore * math.cos(a + .9 * t), bore * math.sin(a + .9 * t)) for t in np.linspace(0, 1, 5)]
        for a_, b_ in zip(q, q[1:]):
            v.cut(v.capsule(a_, b_, bore * .12))


def ringsight(x, r=1.06):
    """A block on the barrel, a post, and the ring of the drawing with its bead held in the middle of it."""
    v = vol((x - 1.9, x + 1.9), (-1.75, 1.75), (-1.8, EYE + r + .35), .024)
    v.add(v.rodx(0, 0, 1.58, x - 1.35, x + 1.35, .16))
    v.add(v.plate(fil([(x - 1.35, .6), (x + 1.35, .6), (x + .62, 3.0), (x + .50, EYE - r + .15), (x - .42, EYE - r + .15), (x - .55, 3.0)], (.1, .1, .8, .2, .2, .8)), .56, r=.12), .16)
    rad = np.hypot(v.Y, v.Z - np.float32(EYE))
    v.add(full(v, v.meet(full(v, np.minimum(r - rad, rad - (r - .30))), np.minimum(v.X - np.float32(x - .36), np.float32(x + .36) - v.X), .12)), .10)
    v.add(v.plate([(x - .20, EYE - r), (x + .20, EYE - r), (x + .10, EYE - .05), (x - .10, EYE - .05)], .12, r=.03), .05)
    v.cut(v.rodx(0, 0, .9, -99, 99))
    for s in both:                                                                             # a round hole in the post: this set's
        v.cut(v.rody(x, 2.25, .34, -9, 9), .05)
    v.cut(full(v, np.minimum(.05 - np.abs(v.Z + 1.0), np.minimum(np.abs(v.Y) - .6, 9))), .02)
    return v.mesh()


def bead(x):
    return turned([(x - .20, 0), (x - .20, .13), (x - .14, .17), (x + .10, .17), (x + .16, .10), (x + .16, 0)], (0, 0, EYE), 'x', 28)


def pinned(x):
    return B.both(B.screw(.27, 'pin'), (x, -1.50, -.35))


def barrel():
    """Its own: thin, with the bar under it that was meant to hook over the side of a truck."""
    v = vol((J - 1.0, MUZZLE + .1), (-1.6, 1.6), (-2.3, 1.6), .029)
    S = J_['SHANK_R']
    v.add(lathe(v, [(J, S), (J + 11.4, S), (J + 11.6, 1.42), (J + 12.6, 1.42), (J + 12.9, 1.20), (MUZZLE - 2.6, 1.02), (MUZZLE - 2.55, 1.36), (MUZZLE - .35, 1.36), (MUZZLE, 1.16)], .05))
    plug(v)
    for x in (J + 11.9, J + 12.25):
        line_round(v, x, 1.42, .05, .08)
    knurl(v, MUZZLE - 2.35, MUZZLE - .55, 1.36, 26, .13)
    b = v.plate(fil([(J + 12.6, -.8), (MUZZLE - 6.2, -.8), (MUZZLE - 6.2, -2.05), (MUZZLE - 7.0, -2.05), (MUZZLE - 7.4, -1.62), (J + 14.2, -1.62)], (.1, .1, .25, .3, .3, .8)), .36, r=.09)      # the bar and its hook
    v.add(b, .10)
    v.cut(v.rodx(0, 0, .48, J + .8, 99), .05)
    v.cut(v.rodx(0, 0, lambda x: .48 + .30 * ss(MUZZLE - .25, MUZZLE + .05, x), MUZZLE - .3, 99), .04)
    rifled(v, MUZZLE - .25)
    x = MUZZLE - 4.6
    return dict(steel=v.mesh(), ring=ringsight(x), bead=bead(x), pins=pinned(x))


def barrel_short():
    """Cut down, with a holed cone on it: more fire than sound."""
    M = MUZZLE - 9.0
    v = vol((J - 1.0, M + .1), (-2.3, 2.3), (-2.3, 2.3), .029)
    S = J_['SHANK_R']
    v.add(lathe(v, [(J, S), (J + 11.4, S), (J + 11.6, 1.42), (J + 12.4, 1.42), (M - 5.4, 1.30), (M - 5.1, 1.62), (M - 4.5, 1.62), (M - .5, 2.16), (M, 2.06)], .07))
    plug(v)
    v.cut(v.rodx(0, 0, .48, J + .8, 99), .05)
    v.cut(v.rodx(0, 0, lambda x: .48 + 1.30 * np.clip((x - (M - 4.4)) / 4.4, 0, 1) ** .8, M - 4.6, 99), .06)
    for i in range(3):
        for k in range(8):
            a = 45 * k + 22.5 * (i % 2)
            hole(v, M - 3.75 + i * 1.12, a, .25 + .06 * i, .2, .05)
    line_round(v, M - 4.8, 1.62, .06, .09)
    x = J + 14.0
    return dict(steel=v.mesh(), ring=ringsight(x), bead=bead(x), pins=pinned(x))


def barrel_long():
    """Long and heavy: a holed jacket on its far half and a square brake like a fist."""
    M = MUZZLE + 11.0
    v = vol((J - 1.0, M - 4.0), (-1.7, 1.7), (-1.7, 1.7), .031)
    S = J_['SHANK_R']
    v.add(lathe(v, [(J, S), (J + 11.4, S), (J + 11.6, 1.52), (J + 12.8, 1.52), (J + 13.0, 1.34), (M - 5.2, 1.22), (M - 4.1, 1.22)], .05))
    plug(v)
    for k in range(6):
        t = math.radians(60 * k + 30)
        v.cut(v.capsule((J + 18.5, 1.50 * math.sin(t), 1.50 * math.cos(t)), (M - 7.4, 1.44 * math.sin(t), 1.44 * math.cos(t)), .36), .06)
    v.cut(v.rodx(0, 0, .48, J + .8, 99), .05)
    b = vol((M - 5.4, M + .1), (-2.2, 2.2), (-2.2, 2.2), .027)
    flat = np.maximum(np.abs(b.Y), np.maximum(np.abs(b.Z), (np.abs(b.Y) + np.abs(b.Z)) * .7071 * 1.10))
    r = np.interp(b.x, [M - 5.2, M - 4.5, M - 4.3, M - .5, M], [1.45, 1.45, 1.92, 1.92, 1.70]).astype(np.float32)[:, None, None]
    b.add(b.meet(full(b, r - flat), np.minimum(b.X - np.float32(M - 5.2), np.float32(M) - b.X), .12))
    b.cut(b.rodx(0, 0, .62, -99, 99), .05)
    b.cut(b.rodx(0, 0, 1.24, M - 3.9, M - .95), .05)
    for i in range(3):
        for s in both:
            b.cut(b.rody(M - 3.45 + i * 1.02, 0, .40, *sorted((0, s * 9))), .06)
        hole(b, M - 3.45 + i * 1.02, 0, .30, .3, .05)
    x = M - 7.6 + .6
    return dict(steel=v.mesh(), brake=b.mesh(), ring=ringsight(x), bead=bead(x), pins=pinned(x))


# ================================================================ front ends: a holed sleeve over the barrel and a ribbed shell under it, for the hand
def sleeve(L, grip0, gripl, step=2.05):
    """L: how long. The shell he holds is the same on all three, so that the same hand fits; only where it is differs."""
    r0, r1 = J_['OUT'], 2.36
    v = vol((J - .05, J + L + .1), (-2.6, 2.6), (-2.6, 2.6), .029)
    e = J + L
    v.add(lathe(v, [(J, r0), (J + .9, r0), (J + 1.05, r1), (e - 1.0, r1), (e - .85, 2.48), (e - .25, 2.48), (e, 2.30)], .06))
    v.cut(v.rodx(0, 0, 2.06, J + .75, e - .55, .05)), v.cut(v.rodx(0, 0, J_['IN'], -99, 99), .06)
    line_round(v, J + .45, r0, .06, .09), line_round(v, e - .55, 2.48, .05, .08)
    n = int((L - 2.6) / step)
    for i in range(n):
        for k in range(-2, 3):
            if k % 2 and i == n - 1:
                continue
            hole(v, J + 1.3 + (L - 2.6 - step * (n - 1)) / 2 + step * i + (step / 2 if k % 2 else 0), 41 * k, .60, 1.4, .08)
    g0, g1 = J + grip0, J + grip0 + gripl
    g = vol((g0 - .1, g1 + .1), (-2.95, 2.95), (-3.65, .75), .030)
    prof = np.hypot(g.Y, (g.Z + .20) * .93)
    body_ = np.minimum(2.80 - prof, .42 - g.Z)
    g.add(g.meet(full(g, body_), np.minimum(g.X - np.float32(g0), np.float32(g1) - g.X), .30))
    p = (gripl - 1.5) / 6
    for i in range(7):                                                                           # deep cuts across, for his fingers
        x = g0 + .75 + p * i
        g.cut(full(g, np.minimum(.17 - np.abs(g.X - np.float32(x)), np.minimum(prof - 2.62 - .16 * np.clip((g.Z + .95) / .5, 0, 1), -.42 - g.Z))), .07)
    g.cut(g.rodx(0, 0, r1 + .02, -99, 99))
    out = dict(sleeve=v.mesh(), shell=g.mesh())
    s = []
    for x in (g0 + .75 + p * .5, g1 - .75 - p * .5):
        s.append(B.both(B.at(B.screw(.28, 'slot', 30 + 40 * x)), (x, -2.77, .02)))
    out['fscrews'] = join(s)
    return out


GRIPL = 8.6
front = lambda: sleeve(12.0, 1.7, GRIPL)
front_short = lambda: sleeve(9.6, .55, GRIPL)
front_long = lambda: sleeve(16.5, 5.2, GRIPL)


# ================================================================ stocks
def cap(v):
    """The big round end of it."""
    C = J_['CAP']
    prof = [(BACK - 3.6 + t, C * math.sqrt(max(0, 1 - ((2.75 - t) / 2.75) ** 2.3)) if t < 2.75 else C) for t in np.linspace(0, 3.6, 40)]
    v.add(lathe(v, [(a, b + .001) for a, b in prof], .05))
    line_round(v, BACK - .42, C, .07, .11), line_round(v, BACK - .80, C, .05, .08)


HINGE = (BACK - 1.75, -4.35)


def capped(strap_to=-5.3):
    v = vol((BACK - 3.75, BACK + .02), (-2.75, 2.75), (-2.75, 2.75), .029)
    cap(v)
    v.cut(v.rodx(0, 0, .5, BACK - .25, 99), .05)                                                   # it is shut: a shallow seat is all there is
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.add(full(v, np.minimum(.17 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.minimum(np.float32(BACK) - v.X, v.X - np.float32(BACK - 1)))))
    s = vol((BACK - 4.25, BACK + .02), (-1.25, 1.25), (strap_to - .1, 3.15), .026)                  # the strap: over the top, down the back
    D = [(BACK - .25, J_['CAP'] + .14)]                                                            # (it lies on the dome, all the way round)
    for t in np.linspace(3.35, .02, 26):
        r = J_['CAP'] * math.sqrt(max(0, 1 - ((2.75 - t) / 2.75) ** 2.3)) if t < 2.75 else J_['CAP']
        n = np.array(D[-1]) - (BACK - 3.6 + t, r) if False else np.array((-(max(0, 2.75 - t) / 2.75) ** 1.3 * 1.0, (r / J_['CAP']) ** 1.0))
        D.append(tuple(np.array((BACK - 3.6 + t, r)) + .15 * n / np.linalg.norm(n)))
    L = np.array(D + [(BACK - 3.76, .2), (BACK - 3.76, -.9), (BACK - 3.70, -1.9), (BACK - 3.42, -3.4), (BACK - 3.12, strap_to + .1)] if strap_to < -4 else D + [(BACK - 3.76, .2), (BACK - 3.76, -.9), (BACK - 3.72, strap_to + .1)])
    q = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]
    L = np.c_[tuple(np.interp(np.linspace(0, q[-1], 160), q, L[:, i]) for i in (0, 1))]
    s.add(s.plate(L, 1.02, r=.10, width=.36))
    for y in (-.78, .78):                                                                         # a line down each edge, as in the drawing
        s.cut(s.plate(L + np.c_[np.full(len(L), -.18), np.zeros(len(L))], .035, r=0, y=y, width=.14), .02)
    return v, s


def hinge(v):
    x, z = HINGE
    v.add(v.box((BACK - 3.05, BACK - .02), (-1.32, 1.32), (-5.45, -2.2), .22))
    v.add(v.rody(x, z, .98, -2.20, 2.20, .16), .10)
    v.cut(v.rodx(0, 0, J_['CAP'] - .15, -99, 99))
    for s in both:
        v.cut(full(v, np.minimum(np.minimum(.09 - np.abs(v.Y - np.float32(s * 1.42)), 9), np.hypot(v.X - np.float32(x), v.Z - np.float32(z)) - .80)), .02)


def bolts_(xz=HINGE, y=2.22):
    return B.both(B.screw(.74, 'slot', 35), (xz[0], -y, xz[1]))


def rivets(low=False):
    out = []
    for x, z, a in ((BACK - .85, J_['CAP'] + .34, 90), (BACK - 3.95, -.95, 0)) + (((BACK - 3.62, -3.45, -10),) if low else ()):
        q = B.at(B.screw(.24, 'pin'), (0, 0, 0), (0, 0, -90))                                        # it looks back, then is tipped up
        out.append(B.at(q, (x, 0, z), (0, a, 0)))
    return join(out)


def butt(v, c, d):
    """The plate that goes to the shoulder: a stirrup of round bar and flat plate. c its middle (x, z), d the way its long side runs."""
    d, n = np.array(d, float), np.array((-d[1], d[0]), float)
    P = np.array([np.array(c) + d * a + n * b for a, b in ((-3.9, .15), (-3.4, -.10), (0, -.26), (3.4, -.10), (3.9, .15))])
    v.add(v.plate(spline(P, 10), 1.62, r=.16, width=.52), .05)


def stock_folded():
    """As in his hands: folded away underneath. Two arms run forward along the slab, over the guard's front, and the butt lies under it."""
    v, s = capped()
    hx, hz = HINGE
    h = vol((BACK - 3.3, BACK + .02), (-2.4, 2.4), (-5.7, -2.0), .028)
    hinge(h)
    a = []
    for sg in both:
        P = spline([(hx, sg * 2.52, hz), (hx + 3.0, sg * 2.56, hz + .55), (-3.0, sg * 2.56, -3.62), (4.0, sg * 2.56, -3.70), (7.2, sg * 2.52, -4.4), (9.4, sg * 2.30, -5.9), (10.6, sg * 1.75, -6.75)], 12)
        a.append(B.tube(P, np.interp(np.linspace(0, 1, len(P)), [0, .05, .95, 1], [.46, .40, .40, .44]), 16))
    b = vol((9.6, 19.0), (-2.2, 2.2), (-7.9, -6.0), .028)
    butt(b, (14.2, -6.85), (1, .0))
    b.add(b.rody(10.7, -6.80, .60, -2.05, 2.05, .12), .10)
    for x in (12.6, 14.2, 15.8):
        b.cut(full(b, .50 - np.hypot(b.X - np.float32(x), b.Y)), .07)
    return dict(cap=v.mesh(), strap=s.mesh(), hinge=h.mesh(), arms=join(a), butt=b.mesh(), pivots=join([bolts_(), rivets(True)]))


def stock_out():
    """The same one, opened: a shoulder to put behind it."""
    v, s = capped()
    hx, hz = HINGE
    h = vol((BACK - 3.3, BACK + .02), (-2.4, 2.4), (-5.7, -2.0), .028)
    hinge(h)
    a, E = [], (-34.2, -6.6)
    for sg in both:
        P = spline([(hx, sg * 2.52, hz), (hx - 4.0, sg * 2.56, hz - .25), (-24, sg * 2.45, -5.5), (E[0] + 1.6, sg * 2.0, E[1] + .35), (E[0], sg * 1.75, E[1])], 12)
        a.append(B.tube(P, np.interp(np.linspace(0, 1, len(P)), [0, .05, .95, 1], [.46, .40, .40, .44]), 16))
    a.append(B.tube([(-22.0, y, -5.33) for y in (-2.5, 0, 2.5)], .33, 14))
    b = vol((E[0] - 1.5, E[0] + 1.2), (-2.2, 2.2), (E[1] - 5.4, E[1] + 4.0), .030)
    butt(b, (E[0] - .3, E[1] - .8), (-.14, -.99))
    b.add(b.rody(E[0], E[1], .60, -2.05, 2.05, .12), .10)
    for z in (-3.1, -.8, 1.5):
        b.cut(full(b, np.minimum(.50 - np.hypot(b.Z - np.float32(E[1] + z - .3), b.Y), .9)), .07)
    return dict(cap=v.mesh(), strap=s.mesh(), hinge=h.mesh(), arms=join(a), butt=b.mesh(), pivots=join([bolts_(), rivets(True)]))


def stock_none():
    """No stock: the cap, the strap cut short and riveted, and a ring to hang it by."""
    v, s = capped(-2.75)
    C, zc = (BACK - 4.05, -2.05), 0
    a = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    r = B.tube(np.c_[C[0] - .10 + .10 * np.cos(a), 1.12 * np.sin(a), C[1] - 1.05 - 1.10 * np.cos(a)], .20, 12, close=True)
    k = vol((BACK - 4.6, BACK - 2.6), (-.8, .8), (-3.0, -1.1), .022)
    k.add(k.rody(C[0], C[1] - .02, .48, -.62, .62, .10))
    k.add(k.box((BACK - 4.0, BACK - 3.2), (-.6, .6), (-2.45, -1.65), .1))
    k.cut(k.rody(C[0], C[1] - .02, .24, -9, 9), .05)
    return dict(cap=v.mesh(), strap=s.mesh(), eye=k.mesh(), loop=r, pivots=rivets())


# ================================================================ sights
T0 = AT['top'][0]


def sole(v, r=.10, tall=.62):
    L = J_['FOOT_L'] / 2
    v.add(v.box((T0 - L, T0 + L), (-J_['FOOT_W'], J_['FOOT_W']), (LAND, LAND + tall), r))


def topscrews(x=(-1.75, 1.75), z=None, y=J_['FOOT_W']):
    return join([B.both(B.screw(.21, 'slot', 30 * i), (T0 + a, -y, LAND + .32 if z is None else z)) for i, a in enumerate(x)])


def sight_leaf():
    """MPGNA0's stepped block: a wide foot, two ears, a leaf between them with a notch in it, and a bright line under the notch."""
    v = vol((T0 - 2.5, T0 + 2.5), (-1.75, 1.75), (LAND - .05, EYE + .55), .022)
    sole(v)
    v.add(v.plate(fil([(T0 - 2.2, LAND + .3), (T0 + 2.2, LAND + .3), (T0 + 1.5, LAND + 1.02), (T0 - 1.9, LAND + 1.02)], .15), 1.02, r=.08), .05)
    for s in both:                                                                               # ears, to save the leaf when it is dropped
        v.add(v.plate(fil([(T0 - 1.75, LAND + .5), (T0 + .9, LAND + .5), (T0 - .1, EYE - .15), (T0 - .55, EYE + .30), (T0 - 1.3, EYE + .30), (T0 - 1.75, EYE - .2)], (.1, .1, .4, .3, .3, .3)), .17, r=.06, y=s * 1.17), .05)
    for i in range(4):
        x = T0 + .55 + i * .34
        v.cut(v.box((x, x + .16), (-9, 9), (LAND + .90, 9), .02), .03)
    q = vol((T0 - 1.6, T0 - .5), (-1.0, 1.0), (LAND + .8, EYE + .45), .016)
    q.add(q.box((T0 - 1.22, T0 - .90), (-.94, .94), (LAND + .85, EYE + .16), .06))
    q.cut(full(q, np.minimum(np.maximum(.24 - np.hypot(q.Y, q.Z - np.float32(EYE - .02)), np.minimum(.24 - np.abs(q.Y), q.Z - np.float32(EYE - .02))), 9)), .03)
    q.add(q.rody(T0 - 1.06, LAND + 1.0, .30, -.95, .95, .05), .05)
    m = turned([(T0 - 1.27, 0), (T0 - 1.27, .09), (T0 - 1.20, .11), (T0 - 1.20, 0)], (0, 0, EYE - .55), 'x', 24)
    return dict(base=v.mesh(), leaf=q.mesh(), mark=m, tscrews=topscrews())


def sight_ghost():
    """A big ring to look through: quick, and no thought in it."""
    v = vol((T0 - 2.5, T0 + 2.5), (-1.75, 1.75), (LAND - .05, EYE + 1.6), .023)
    sole(v)
    v.add(v.plate(fil([(T0 - 2.1, LAND + .4), (T0 + 1.9, LAND + .4), (T0 + .2, LAND + 1.0), (T0 - .5, EYE - .9), (T0 - 1.5, EYE - .9), (T0 - 1.9, LAND + 1.0)], (.1, .1, .5, .3, .3, .5)), .62, r=.10), .10)
    rad = np.hypot(v.Y, v.Z - np.float32(EYE))
    v.add(v.meet(full(v, np.minimum(1.42 - rad, rad - .98)), np.minimum(v.X - np.float32(T0 - 1.42), np.float32(T0 - .62) - v.X), .14), .08)
    for s in both:                                                                               # wings
        v.add(v.plate(fil([(T0 - 1.7, LAND + .4), (T0 + .8, LAND + .4), (T0 - .5, EYE - .1), (T0 - 1.5, EYE - .1)], .3), .15, r=.06, y=s * 1.50 if False else s * 1.02), .06)
    v.cut(v.rody(T0 - 1.02, LAND + .95, .30, -9, 9), .05)
    return dict(base=v.mesh(), tscrews=topscrews())


def sight_dot():
    """A short fat tube with a lit pane in it, hung low on two rings."""
    v = vol((T0 - 3.0, T0 + 3.4), (-1.9, 1.9), (LAND - .05, EYE + 1.75), .026)
    sole(v)
    for x in (T0 - 1.55, T0 + 1.55):
        v.add(v.box((x - .52, x + .52), (-1.0, 1.0), (LAND + .3, EYE - .9), .10), .08)
        v.add(lathe(v, [(x - .52, 1.66), (x + .52, 1.66)], .10, EYE), .06)
    v.add(lathe(v, [(T0 - 2.7, 1.50), (T0 - 2.2, 1.56), (T0 - 2.15, 1.42), (T0 + 2.2, 1.42), (T0 + 2.5, 1.62), (T0 + 3.1, 1.62)], .07, EYE), .04)
    k = v.rodx(0, EYE, 1.22, -99, 99)
    v.cut(k, .05)
    v.add(v.rody(T0 + .05, EYE, .62, 1.2, 1.78, .10) if False else full(v, np.minimum(np.minimum(.60 - np.hypot(v.X - np.float32(T0), v.Y), v.Z - np.float32(EYE + 1.25)), np.float32(EYE + 1.68) - v.Z)), .05)
    v.cut(full(v, np.minimum(np.minimum(.07 - np.abs(v.Y), .45 - np.abs(v.X - np.float32(T0))), v.Z - np.float32(EYE + 1.60))), .02)
    return dict(base=v.mesh(), tscrews=join([topscrews(), topscrews((-1.55, 1.55), EYE - .95, 1.0)]))


def pane():
    """Its glass and the dot, for the picture (in the game the kit puts them there): from its joint."""
    a, z, x = np.linspace(0, 2 * math.pi, 49)[:-1], EYE - LAND, .4
    disc = lambda r, x: (np.vstack([[(x, 0, z)], np.c_[np.full(48, x), r * np.cos(a), z + r * np.sin(a)]]).astype(np.float32), np.array([(0, i + 1, (i + 1) % 48 + 1) for i in range(48)]))
    return dict(glass=disc(1.21, x), cross=disc(.075, x - .03))


# ================================================================
_K = range(1, N + 1)
_I = [1, 0, 0, 0, 1, 0, 0, 0, 1]
_to = lambda n, k, a: ['%s%d' % (n, a), _I, [0, ROUNDS[k - 1][0] - ROUNDS[a - 1][0], ROUNDS[k - 1][1] - ROUNDS[a - 1][1]]]
SAME = {'%s%d' % (n, k): _to(n, k, 1 if k == 2 else 3) for n in ('brass', 'lead') for k in range(2, N + 1) if k != 3}      # the two on top are looked at in the hand and are rounder than those behind the holes
HUNG = hangs.mp40()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(dial=600, rivets=700, tube=39000, lower=17000, staples=3200, well=9000, catch=2200, grip=13000, guard=2200, trigger=1500, bolt=5200, handle=2600, telescope=700, screws=4800, magazine=20000, foot=1800, follower=300, cbrass=520, clead=300,
            **{'brass%d' % k: 520 if k < 3 else 170 for k in _K}, **{'lead%d' % k: 300 if k < 3 else 110 for k in _K})
PINS = dict(bead=300, pins=500)
# name: (build, its joint, {part: triangles}, {part: how much of the picture it is worth})
ALL = dict(
    body=(body, None, BODY, dict(telescope=.35, follower=.35, bolt=.9, lower=1.05, cbrass=1.0, clead=1.0), SAME),
    barrel=(barrel, 'barrel', dict(steel=9500, ring=5200, **PINS), {}),
    barrel_short=(barrel_short, 'barrel', dict(steel=10500, ring=5200, **PINS), {}),
    barrel_long=(barrel_long, 'barrel', dict(steel=9500, brake=6000, ring=5200, **PINS), {}),
    front=(front, 'front', dict(sleeve=13000, shell=9000, fscrews=900), {}),
    front_short=(front_short, 'front', dict(sleeve=11000, shell=9000, fscrews=900), {}),
    front_long=(front_long, 'front', dict(sleeve=17000, shell=9000, fscrews=900), {}),
    stock_folded=(stock_folded, 'stock', dict(cap=5000, strap=2400, hinge=3000, arms=2600, butt=4000, pivots=2400), {}),
    stock_out=(stock_out, 'stock', dict(cap=5000, strap=2400, hinge=3000, arms=3000, butt=4000, pivots=2400), {}),
    stock_none=(stock_none, 'stock', dict(cap=5000, strap=2000, eye=1200, loop=900, pivots=900), {}),
    sight_leaf=(sight_leaf, 'top', dict(base=6000, leaf=1500, mark=80, tscrews=1200), {}),
    sight_ghost=(sight_ghost, 'top', dict(base=6500, tscrews=1200), {}),
    sight_dot=(sight_dot, 'top', dict(base=9000, tscrews=2000), {}))
# places nobody sees, in the piece's own space
INSIDE = dict(body=dict(tube='np.hypot(y, z) < 2.1', magazine='(abs(x-%.2f) < 1.88) & (abs(y) < 1.07)' % MX, well='(abs(x-%.2f) < 2.12) & (abs(y) < 1.30) & (z > -7.6)' % MX), barrel=dict(steel='(np.hypot(y,z) < .53) & (x < 25)'),
              barrel_short=dict(steel='(np.hypot(y,z) < .53) & (x < 13)'), barrel_long=dict(steel='np.hypot(y,z) < .53'), front=dict(sleeve='np.hypot(y,z) < 2.1'), front_short=dict(sleeve='np.hypot(y,z) < 2.1'), front_long=dict(sleeve='np.hypot(y,z) < 2.1'))
PANES = dict(sight_dot=pane)
HID = ('cbrass', 'clead')
_c = (22.0, 0, -7.6)
CAMS = dict(all=((.24, 1, .24), (18.0, 0, -5.6), 118, 0, .46), hero=((.24, 1, .24), _c, 78, 0, .46), right=((-.26, -1, .24), _c, 78, 0, .46), eye=((-1, .30, .46), (4.0, 0, -1.0), 64, 0, .60), close=((.10, 1, .24), (20.0, 0, -4.5), 40, 0, .56), port=((.25, -1, .30), (20, 0, -1.5), 36, 0, .56))
STAGE = 'dict(fstop=16,wall=90,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock_folded', 'sight_leaf'), whole_short=('barrel_short', 'front_short', 'stock_none', 'sight_ghost'), whole_long=('barrel_long', 'front_long', 'stock_out', 'sight_dot'))

if __name__ == '__main__':
    sections.run(globals())
