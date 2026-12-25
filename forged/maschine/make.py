"""Weapons of Saturn's Maschine Rifle, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Its drawings: ASLTA0 / IRONA0 (from behind: a black hood with two red lamps and a channel to look down between them, a bright bar right across under it with a green lamp in the middle, two mesh panels either side of a rib nearer the eye, a
wedge of a front sight), ASLRD0 / ASLRK0 (from the left: a handle over the back as a long arch, its broad rear leg, a black fore-end cut slantwise, a bright tube with three slots over it, a round knob of a brake), RIFLA0 (from the side:
a long flat body, a magazine right up at the fore-end, a stock to the shoulder). Sizes: an assault rifle of the big sort at 1.12 of life; rounds of 7.62 x 39. The launcher under it is Led's M203, 40 mm.
x = 0 at the trigger, z = 0 at the bore, y to its left, cm. Joints: ../tools/joints.py (RIFLE).

What is its own and why:
  bar        the bright plate of the drawing right across its back; the green lamp in the middle of it is where the rounds left are read.
  handle     the arch is its sight: he looks down the inside of it, between two red lamps. Take it off and the back is flat steel.
  mesh       the two panels are in the comb of the stock, where the eye has them.
  patch      it has been shot through the body once: an iron plate either side, six rivets each.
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
from shapes import ROUGH, both, fat, fil, full, hole, holes, knurl, lathe, line_round, plug, rifled, rounded, ss, vol  # noqa: E402

BACK, J, MUZZLE = -13.0, 31.0, 68.0
HW, Z0, LAND, RC = 2.62, -2.75, 2.90, 1.25      # the body: half as wide, its underside, its flat top, how round
T0 = -4.8
AT = dict(barrel=(J, 0, 0), front=(J, 0, 0), stock=(BACK, 0, 0), top=(T0, 0, LAND))
EYE = 7.60
COUNTER = dict(look='Number in the Gun', at=(-11.45, 0, 4.02), size=1.45, says='30', face=((-12.40, 3.32), (-10.50, 4.72), 2.7), why='the green lamp in the middle of the bright bar, as Saturn drew it: the number is that lamp')
SIX = dict(k=.9, d=2, left=(1.6, 2.6), metal=((-12.40, 3.32), (-10.50, 4.72), 2.7), plate=(-10.0, 6.1, 3.3), side=(23.4, .55, 3.0, 1.4), tube=(1.5, 4.6, 2.75, .32), arc=(12.0, .85, 15))
RACK, FACE = 9.0, 26.9
SLOT, HZ = (7.4, 17.8), .60
PORT = (19.6, 27.2, -.95, 1.35)
MX, MW, MH = 23.4, 6.9, 1.32
WELL = (19.35, 27.75)
MTOP, MBOT, N = -1.9, -23.6, 30
CASE, PITCH, BEND = .62, .675, .0095
GZ, GR, GB = -6.05, 2.62, 2.12                  # the launcher: how far under the bore, its barrel outside and in
lean = lambda d: 2 * BEND * d
ROUNDS = [(.46 * (1 if k % 2 == 0 else -1), -2.5 - PITCH * k) for k in range(N)]


# ================================================================ the body
def receiver():
    v = vol((BACK - .1, J + .1), (-3.05, 3.05), (-2.95, 3.05), .032)
    s = rounded(v, HW, Z0, LAND, RC)
    v.add(v.meet(s, np.minimum(v.X - np.float32(BACK), np.float32(J) - v.X), .14))
    for sg in both:                                                                              # the long bright shoulder the drawing has down each side
        v.add(v.capsule((-9.6, sg * 2.18, 1.70), (J - 2.0, sg * 2.18, 1.70), .72), .10)
        v.cut(v.box((-9.0, J - 2.6), *[sorted((sg * 2.50, sg * 9))], (-.02 + 0, .10), 0), .03)
        v.cut(v.box((-9.0, J - 2.6), *[sorted((sg * 2.50, sg * 9))], (-1.72, -1.62), 0), .03)
    # the flat its sights stand on: a bed, sunk a hair, cross cut
    v.cut(v.box((-7.4, 20.6), (-1.02, 1.02), (LAND - .16, 9), .05), .05)
    for i in range(7):
        x = -.6 + i * 1.9
        v.add(v.box((x, x + 1.05), (-1.10, 1.10), (LAND - .4, LAND - .02), .05), .04)
    v.add(v.box((T0 - 2.35, T0 + 2.35), (-1.10, 1.10), (LAND - .4, LAND), .04))
    v.add(v.box((13.0, 17.9), (-1.10, 1.10), (LAND - .4, LAND), .04))
    # hollow, shut at both ends
    v.cut(v.rodx(0, 0, 1.62, BACK + 3.4, J - 2.4, .05))
    v.cut(v.rodx(0, 0, J_['PLUG'] + .05, J - J_['PLUG_L'] - .08, 99), .06)
    v.cut(v.rodx(0, 0, .62, 26, 99), .04)
    v.cut(full(v, np.minimum(np.minimum(np.float32(2.10) - np.hypot(v.Y, v.Z), np.hypot(v.Y, v.Z) - np.float32(1.72)), v.X - np.float32(J - .14))), .03)
    v.cut(v.rodx(0, 0, 1.95, -99, BACK + .16), .04)                                               # its back, finished: a sunk face, a stud, four sockets
    v.cut(full(v, np.minimum(.10 - np.abs(np.hypot(v.Y, v.Z) - np.float32(1.25)), np.float32(BACK + .30) - v.X)), .03)
    v.add(v.rodx(0, 0, .62, BACK - .02, BACK + .5, .08), .05)
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.cut(full(v, np.minimum(.20 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.float32(BACK + .42) - v.X)), .03)
    x0, x1, z0, z1 = PORT                                                                          # the port, with a lip, and a hump behind it that throws the brass clear
    v.add(v.box((x0 - .38, x1 + .38), (-2.82, -2.0), (z0 - .34, z1 + .34), .22), .08)
    v.add(v.plate([(x0 - 2.3, -.7), (x0 - .3, -.95), (x0 - .3, 1.45), (x0 - 1.0, 1.35)], np.interp(v.x, [x0 - 2.3, x0 - .3], [2.55, 2.98]).astype(np.float32)[:, None] * np.ones((1, len(v.z)), np.float32), r=.12) if False else v.capsule((x0 - 2.0, -2.45, .1), (x0 - .5, -2.62, .1), .46), .12)
    v.cut(v.box((x0, x1), (-9, -.4), (z0, z1), .24), .07)
    v.cut(v.box(SLOT, (.6, 9), (HZ - .46, HZ + .46), .30), .06)                                    # the handle's slot, and the notch that holds it back
    v.cut(v.box((SLOT[0], SLOT[0] + 1.05), (.6, 9), (HZ - .2, HZ + 1.35), .30), .06)
    for i in range(6):                                                                             # the set's holes, right side: the red spring runs behind them
        hole(v, 1.2 + i * 2.55, -87, .56, 1.2, .08)
    for i in range(3):
        hole(v, -.8 + i * 2.4, 87, .56, 1.2, .08)
    return v.mesh()


def bar():
    """The bright bar across its back, on a block of its own: a bolt at each end, black glass in the middle."""
    v = vol((BACK + .02, -8.7), (-2.75, 2.75), (LAND - .75, 5.35), .024)
    P = fil([(-12.86, LAND - .7), (-12.86, 3.02), (-10.62, 4.90), (-9.25, 4.90), (-8.80, 4.3), (-8.80, LAND - .7)], (.05, .18, .22, .3, .2, .05))
    v.add(v.plate(P, 2.02, r=.16))
    v.cut(full(v, -rounded(v, HW - .02, Z0, LAND - .02, RC)[0:1] * -1) if False else full(v, rounded(v, HW - .03, Z0, LAND - .03, RC)))
    d = np.array((1.90, 1.40)) / math.hypot(1.90, 1.40)
    t = (v.X + np.float32(11.45)) * np.float32(-d[1]) + (v.Z - np.float32(4.02)) * np.float32(d[0])     # out of its sloped face
    b = (v.X + np.float32(11.45)) * np.float32(d[0]) + (v.Z - np.float32(4.02)) * np.float32(d[1])      # up it
    v.add(full(v, v.meet(full(v, np.minimum(2.62 - np.abs(v.Y), .86 - np.abs(b))), full(v, np.minimum(t + .75, .10 - t)), .08)), .06)
    for s in both:                                                                                 # two lines run out from the glass to the ends, as the drawing's bright edges do
        for q in (-.52, .52):
            v.cut(full(v, np.minimum(np.minimum(.04 - np.abs(b - np.float32(q)), s * v.Y - 1.72), np.minimum(2.45 - s * v.Y, t))), .02)
    counters.cut(v, COUNTER, rim=.17, up=.17, deep=1.0)
    for i in range(3):                                                                             # cooling cuts across its top
        x = -10.15 + i * .42
        v.cut(v.box((x, x + .17), (-1.55, 1.55), (4.62, 9), .04), .03)
    return v.mesh()


def barbolts():
    d = np.array((1.90, 1.40)) / math.hypot(1.90, 1.40)
    n = np.array((-d[1], 0, d[0]))
    out = []
    for s in both:
        q = B.at(B.at(B.screw(.27, 'hex', 20), (0, 0, 0), (0, 0, -90)), (0, 0, 0), (0, math.degrees(math.atan2(d[1], d[0])) + 0 if False else math.degrees(math.atan2(n[2], -n[0])), 0))
        out.append(B.at(q, tuple(np.array((-11.45, s * 2.12, 4.02)) + n * .11)))
    return join(out)


LOWER = [(BACK + .05, -2.3), (19.8, -2.3), (19.8, -6.6), (7.2, -6.6), (5.4, -6.35), (-8.4, -6.35), (-11.6, -5.2), (BACK + .05, -4.1)]


def lower():
    v = vol((BACK - .05, 20.0), (-2.7, 2.7), (-6.8, -2.0), .032)
    s_, h, d = fat(v, fil(LOWER, (.05, .05, .2, .6, .7, 1.0, 1.2, .3)), 2.50, 1.2, .12, low=.74)
    v.add(s_)
    v.cut(full(v, rounded(v, HW - .01, Z0, LAND, RC)))
    skin = np.abs(v.Y) - h[:, None, :]
    pan = v.side(fil([(-10.4, -3.25), (18.4, -3.25), (18.4, -5.85), (7.6, -5.85), (5.6, -5.60), (-8.0, -5.60), (-10.4, -4.65)], (.3, .3, .4, .8, .8, .9, .5)))
    v.cut(full(v, np.minimum(pan[:, None, :], skin + .15)), .05)                                    # a sunk panel, a line round it, ribs that lean the way the fore-end's cuts do
    v.cut(full(v, np.minimum(.045 - np.abs(pan[:, None, :] + .26), skin + .08)), .02)
    X, Z = v.x[:, None], v.z[None, :]
    f = np.abs(((X + .75 * Z) / 1.25 + .5) % 1 - .5) * 1.25
    ribs = np.minimum(np.minimum(.24 - f, pan - .22), X - 10.4).astype(np.float32)
    v.add(full(v, np.minimum(ribs[:, None, :], np.minimum(-skin - .01, -(-skin - .5)))), .06)
    return v.mesh()


def patch():
    """Shot through once. An iron plate cut with a chisel, dished by the hammer."""
    out = []
    for s in both:
        v = vol((1.2, 9.6), (1.7, 2.95), (-6.1, -2.4), .024)
        c, a = np.array((5.4, -4.35)), math.radians(-5 if s > 0 else 4)
        R_ = lambda x, z: (c[0] + x * math.cos(a) - z * math.sin(a), c[1] + x * math.sin(a) + z * math.cos(a))
        Q = [R_(*p) for p in ((-3.5, -1.15), (-3.3, 1.10), (-.8, 1.28), (3.2, 1.05), (3.55, -.2), (3.2, -1.25), (.4, -1.12))]
        v.add(v.plate(fil(Q, (.35, .2, .1, .4, .1, .3, .1)), .20, r=.07, y=2.44))
        d = v.side(Q)
        q = np.hypot((v.X - np.float32(c[0] + .4)) / 1.25, v.Z - np.float32(c[1]))
        v.cut(full(v, .62 - np.sqrt(q ** 2 + (v.Y - 3.10) ** 2)), .12)                              # where the hole behind it is, the plate has sunk
        m = v.mesh()
        out.append(m if s > 0 else B.at(m, mirror=True))
        for x, z in ((-2.9, -.65), (-2.8, .62), (0, .82), (2.75, .62), (2.75, -.72), (0, -.72)):
            p = R_(x, z)
            k = B.at(B.screw(.25, 'rivet'), (p[0], -2.63, p[1]))
            out.append(B.at(k, mirror=True) if s > 0 else k)
    return join(out)


def well():
    x0, x1 = WELL
    v = vol((x0 - .6, x1 + .6), (-2.75, 2.75), (-9.2, -2.2), .030)
    v.add(v.box((x0, x1), (-2.12, 2.12), (-8.2, -2.3), .40))
    v.add(v.box((x0 - .32, x1 + .32), (-2.38, 2.38), (-9.0, -7.9), .34), .16)
    v.add(v.box((x0 - .14, x1 + .14), (-2.26, 2.26), (-3.4, -2.3), .15), .10)
    for i in range(4):                                                                             # the same lean as the fore-end's cuts
        for s in both:
            x = x0 + 1.55 + i * 1.72
            v.add(v.capsule((x - 1.0, s * 2.12, -4.35), (x + 1.0, s * 2.12, -7.05), .19), .07)
    v.cut(full(v, rounded(v, HW - .01, Z0, LAND, RC)))
    sh = lambda z: BEND * np.clip(-z - 1.9, 0, None) ** 2
    X = v.X - full(v, sh(v.Z))
    m = np.minimum(np.minimum(X - np.float32(MX - MW / 2 - .08), np.float32(MX + MW / 2 + .08) - X), MH + .07 - np.abs(v.Y))
    v.cut(full(v, m), .05)
    v.cut(full(v, np.minimum(m + .5 * np.clip((-8.2 - v.Z) / .8, 0, 1), -8.1 - v.Z)), .05)
    return v.mesh()


def catch():
    v = vol((16.6, 19.9), (-1.1, 1.1), (-9.0, -6.3), .022)
    v.add(v.plate(fil([(19.5, -6.4), (17.9, -6.4), (17.9, -6.9), (18.3, -7.4), (17.2, -8.4), (17.6, -8.8), (18.9, -7.9), (19.5, -7.7)], (.1, .1, .2, .3, .2, .2, .4, .1)), .85, r=.10))
    for i in range(3):
        z = -7.72 - i * .30
        v.cut(full(v, np.minimum(.055 - np.abs((v.Z - np.float32(z)) + .8 * (v.X - 17.7) * 0), 18.25 - v.X)), .03)
    return v.mesh()


GRIP = [(-2.3, -6.1), (-2.6, -7.9), (-3.7, -10.6), (-4.9, -13.6), (-5.5, -15.4), (-6.3, -16.0), (-10.0, -15.1), (-10.5, -14.2), (-9.6, -11.4), (-8.3, -8.6), (-7.6, -7.3), (-7.8, -6.1)]
GA = np.array([-3.35, -9.4]) / np.hypot(3.35, 9.4)


def grip():
    """Black, chequered deep, three finger swells in front, a steel shoe line under it."""
    v = vol((-10.9, -1.8), (-2.05, 2.05), (-16.3, -6.0), .029)
    s_, h, d = fat(v, fil(GRIP, (.05, .8, 1.5, 1.5, .5, .7, .7, .6, 2, 1.2, .5, .05)), 1.80, 1.5, .14, low=.44)
    v.add(s_)
    X, Z = v.x[:, None], v.z[None, :]
    al, ac = (X + 5.0) * GA[0] + (Z + 6.2) * GA[1], (X + 5.0) * -GA[1] + (Z + 6.2) * GA[0]
    pan = np.minimum(d - .46, np.minimum(al - 1.35, 8.0 - al)).astype(np.float32)
    w = .62
    a, b = np.abs(((al + ac) / w) % 1 - .5) * w, np.abs(((al - ac) / w) % 1 - .5) * w
    deep = (.17 * np.clip(1 - np.minimum(w / 2 - a, w / 2 - b) / .13, 0, 1)).astype(np.float32)
    skin = np.abs(v.Y) - h[:, None, :]
    v.cut(full(v, np.minimum(pan[:, None, :], skin + deep[:, None, :] - .002)), .035)
    v.cut(full(v, np.minimum(.055 - np.abs(pan[:, None, :] + .12), skin + .09)), .025)
    v.cut(full(v, np.minimum(.05 - np.abs(al - 8.75)[:, None, :], skin + .07)), .02)
    return v.mesh()


def guard():
    v = vol((-3.7, 8.4), (-1.0, 1.0), (-11.1, -6.0), .023)
    L = spline([(-3.0, -8.4), (-2.2, -9.5), (-.3, -10.35), (3.0, -10.35), (5.4, -9.55), (6.6, -8.1), (7.1, -6.4)], 12)
    v.add(v.plate(L, .74, r=.13, width=np.interp(np.linspace(0, 1, len(L)), [0, .3, .8, 1], [.54, .44, .46, .70])))
    v.add(v.box((5.6, 8.2), (-1.2, 1.2), (-6.95, -6.2), .12), .14)
    holes(v, [(6.35, -8.0)], .001)
    return v.mesh()


def trigger():
    v = vol((-2.4, 1.5), (-.55, .55), (-9.9, -6.0), .016)
    p = spline([(-.85, -6.1), (-1.15, -7.1), (-1.12, -8.0), (-.60, -8.9), (.25, -9.45)], 12)
    v.add(v.plate(p, .36, r=.11, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.90, .60, .32])))
    for y in (-.16, 0, .16):
        v.cut(v.plate(p + (.30, 0), .030, r=0, y=y, width=.12), .015)
    return v.mesh()


def lever():
    """What picks one shot or all of them: a thumb's length of steel each side."""
    v = vol((-7.6, -2.0), (1.8, 3.25), (-5.3, -3.0), .020)
    v.add(v.rody(-3.2, -4.15, .74, 1.9, 2.95, .08))
    v.add(v.capsule((-3.2, 2.80, -4.15), (-6.4, 2.86, -3.85), .27), .10)
    v.add(v.box((-7.1, -5.9), (2.55, 3.13), (-4.25, -3.45), .12), .10)
    for i in range(3):
        v.cut(v.box((-6.92 + i * .34, -6.78 + i * .34), (3.02, 9), (-9, 9), .02), .03)
    v.cut(v.rody(-3.2, -4.15, .30, 2.80, 9), .04)
    m = v.mesh()
    return join([m, B.at(m, mirror=True)])


def bolt():
    v = vol((9.0, FACE + .1), (-1.62, 1.62), (-1.62, 1.62), .024)
    v.add(lathe(v, [(9.2, 1.35), (9.5, 1.52), (FACE - 1.1, 1.52), (FACE - .9, 1.20), (FACE, 1.15)], .06))
    for x in (10.3, 10.75, 18.6, 19.0):
        line_round(v, x, 1.52, .07, .10)
    for i in range(6):
        v.cut(v.box((20.3 + i * .52, 20.54 + i * .52), (-9, -1.16), (-.7, 1.2), .03), .03)
    v.cut(v.box((24.3, FACE + 1), (-9, -1.0), (-.1, .56), .05), .03)
    v.add(v.box((24.4, FACE - .02), (-1.30, -.9), (-.02, .48), .06))
    v.cut(v.rodx(0, 0, .72, FACE - .16, 99), .03)
    v.cut(v.rodx(0, 0, .80, 0, 12.0), .04)
    return v.mesh()


def handle():
    """Its bolt's handle: a bent finger of steel with a holed knob."""
    x = SLOT[1] - .70
    v = vol((x - 1.5, x + 2.6), (1.0, 5.2), (HZ - 1.1, HZ + 1.1), .021)
    v.add(v.box((x - .60, x + .60), (1.1, 2.95), (HZ - .40, HZ + .40), .12))
    v.add(v.capsule((x, 2.6, HZ), (x + 1.0, 4.1, HZ), .40), .16)
    v.add(v.box((x + .15, x + 2.15), (3.45, 4.85), (HZ - .80, HZ + .80), .34), .14)
    v.cut(v.rody(x + 1.15, HZ, .38, 3.6, 9), .07)
    for i in range(3):
        v.cut(v.box((-99, 99), (3.72 + i * .34, 3.86 + i * .34), (HZ + .70, 9), .03), .03), v.cut(v.box((-99, 99), (3.72 + i * .34, 3.86 + i * .34), (-99, HZ - .70), .03), .03)
    return v.mesh()


def telescope():
    return turned([(BACK + 3.5, 0), (BACK + 3.5, 1.05), (-3.0, 1.05), (-3.0, .90), (3.5, .90), (3.5, .74), (12.0, .74), (12.0, 0)], n=36)


def screws():
    out = [B.both(B.screw(.42, 'hex', a), (x, -y, z)) for x, y, z, a in ((-10.9, 2.47, -3.55, 25), (12.0, 2.5, -5.9, 10), (18.9, 2.42, -2.95, 0))]
    out += [B.both(B.screw(.32, 'pin'), (x, -y, z)) for x, y, z in ((-.85, 2.40, -6.05), (3.9, 2.42, -6.0))]
    out += [B.both(B.screw(.36, 'slot', 60), (-5.4, -1.72, -7.0))]
    return join(out)


# ---------------------------------------------------------------- what it eats
def _way(k):
    """Where round k (0 the top one) sits: (x, y, z, how it is tipped)."""
    y, z = ROUNDS[k]
    d = -z - 1.9
    return MX + BEND * d * d, y, z, -math.degrees(math.atan(lean(d)))


def magazine():
    v = vol((MX - 3.7, MX + 10.0), (-1.55, 1.55), (MBOT - 1.8, MTOP + .1), .032)
    X = v.X - np.float32(BEND) * (-v.Z - np.float32(1.9)) ** 2
    slab = lambda hx0, hx1, hy, e: v.meet(full(v, np.minimum(X - np.float32(MX - hx0), np.float32(MX + hx1) - X)), full(v, np.float32(hy) - np.abs(v.Y)), e)
    m = lean(-MBOT - 1.9)
    low = (v.Z - np.float32(MBOT) - np.float32(m) * (v.X - np.float32(MX + BEND * (-MBOT - 1.9) ** 2))) / math.hypot(1, m)              # its floor leans as its foot does
    lid = full(v, np.minimum(low, np.float32(MTOP) - v.Z))
    v.add(v.meet(slab(MW / 2, MW / 2, MH, .24), lid, .08))
    for u in (-MW / 2, MW / 2):                                                                     # a spine down its back and front
        v.add(full(v, np.minimum(np.minimum(.30 - np.hypot(X - np.float32(MX + u), v.Y), -8.9 - v.Z), low - .1)), .10)
    for u in (-2.35, 2.55):                                                                         # and the two long ribs of the drawing
        v.add(full(v, np.minimum(np.minimum(.27 - np.hypot(X - np.float32(MX + u), np.abs(v.Y) - np.float32(MH - .06)), -9.6 - v.Z), low - .5)), .08)
    v.cut(v.meet(slab(3.12, 3.12, 1.16, .25), full(v, np.minimum(low - .3, np.float32(MTOP - .55) - v.Z)), .1))
    v.cut(full(v, np.minimum(np.minimum(np.minimum(X - np.float32(MX - 3.12), np.float32(MX + 2.9) - X), .58 - np.abs(v.Y)), v.Z + 4)), .04)
    for k in range(1, N):
        x, y, z, _ = _way(k)
        v.cut(full(v, np.minimum(.46 - np.hypot(v.X - np.float32(x - .55), v.Z - np.float32(z)), np.sign(y) * v.Y - .5)), .07)
    return v.mesh()


def _deep(p, d0):
    """A piece made straight at MX, z from the magazine's depth d0: carried along its bend."""
    a = math.degrees(math.atan(lean(d0)))
    q = B.at(p, (0, 0, 0), (0, -a, 0))
    return B.at(q, (MX + BEND * d0 * d0, 0, -1.9 - d0))


def foot():
    v = vol((-4.0, 4.3), (-1.85, 1.85), (-1.15, .55), .026)
    v.add(v.box((-3.75, 3.95), (-1.62, 1.62), (-.90, .28), .26))
    for s in both:
        v.cut(v.capsule((-3.0, s * 1.68, -.30), (3.1, s * 1.68, -.30), .15), .04)
    v.cut(full(v, np.minimum(.75 - np.hypot(v.X, v.Y), -.72 - v.Z)), .05)
    return _deep(v.mesh(), -MBOT - 1.9 - .05)


def follower():
    v = vol((-3.1, 3.1), (-1.15, 1.15), (-.6, .4), .035)
    v.add(v.box((-2.95, 2.8), (-1.08, 1.08), (-.5, .12), .10))
    return _deep(v.mesh(), -ROUNDS[-1][1] - 1.9 + .66)


def rnd(x, y, z, a):
    q = B.cartridge(CASE, .39, .37, 4.05, 1.45, .55, .62, 'sharp')
    return [B.at(B.at(p, (-2.80, 0, 0)), (x, y, z), (0, a, 0)) for p in q]


def body():
    out = dict(receiver=receiver(), bar=bar(), barbolts=barbolts(), dial=counters.dial(COUNTER, ROUGH[0]), lower=lower(), patch=patch(), well=well(), catch=catch(), grip=grip(), guard=guard(), trigger=trigger(), lever=lever(), bolt=bolt(), handle=handle(),
               telescope=telescope(), screws=screws(), magazine=magazine(), foot=foot(), follower=follower())
    for k in range(1, N + 1):
        out['brass%d' % k], out['lead%d' % k] = rnd(*_way(k - 1))
    out['cbrass'], out['clead'] = rnd(PORT[0] + 3.6, -1.0, .2, 0)
    return out


# ================================================================ barrels
def wedge(x):
    """The front sight: a wedge as broad as a hand at its foot, a round hole through it, a post between two ears at the line of sight."""
    v = vol((x - 3.4, x + 2.8), (-1.95, 1.95), (-1.95, EYE + .55), .026)
    v.add(v.rodx(0, 0, 1.78, x - 2.5, x + 2.1, .18))
    P = fil([(x - 2.7, .4), (x + 2.1, .4), (x + 1.35, 3.4), (x + .72, 6.35), (x - .55, 6.35), (x - 1.5, 3.4)], (.1, .1, 1.5, .15, .25, 1.5))
    half = np.interp(v.z, [.4, 1.6, 6.3], [1.62, 1.50, .74]).astype(np.float32)[None, :] * np.ones((len(v.x), 1), np.float32)
    v.add(v.plate(P, half, r=.16), .12)
    v.add(v.rodx(0, 2.75, .98, x - 3.3, x - .5, .10), .10)                                         # the gas tube's other end
    v.cut(v.rodx(0, 2.75, .74, -99, x - 2.9), .05)
    v.cut(v.rody(x - .22, 4.55, .62, -9, 9), .10)
    for s in both:                                                                                 # its flanks are sunk, so the edges catch the light
        k = np.abs(v.Y) - half[:, None, :]
        v.cut(full(v, np.minimum(np.minimum(v.side(P)[:, None, :] - .30, k + .10), np.minimum(v.Z - 1.7, np.hypot(v.X - np.float32(x - .22), v.Z - 4.55) - .95))), .04)
        break
    v.cut(v.box((x - 9, x + 9), (-.40, .40), (5.95, 9), .08), .05)                                  # ears
    for s in both:
        v.add(v.plate(fil([(x - .50, 6.0), (x + .60, 6.0), (x + .40, EYE + .12), (x + .10, EYE + .42), (x - .22, EYE + .30)], (.05, .05, .2, .15, .15)), .15, r=.05, y=s * .60), .05)
    v.cut(v.rodx(0, 0, 1.0, -99, 99))
    v.cut(full(v, np.minimum(.05 - np.abs(v.Z + 1.15), np.abs(v.Y) - .8)), .02)
    p = turned([(5.8, 0), (5.8, .20), (6.5, .20), (6.62, .135), (EYE, .115), (EYE, 0)], (x + .08, 0, 0), 'x', 24)
    P_ = p[0].copy()
    P_ = np.c_[p[0][:, 1] + x + .08, p[0][:, 2], p[0][:, 0] - x - .08].astype(np.float32)
    return dict(wedge=v.mesh(), post=(P_, p[1], p[2]), pins=join([B.both(B.screw(.30, 'pin'), (x - 1.5, -1.70, -.45)), B.both(B.screw(.30, 'pin'), (x + 1.2, -1.70, -.45))]))


def tube_(v, M, prof, bore=.46, cone=.30):
    v.add(lathe(v, prof, .05))
    plug(v, J, J_)
    v.cut(v.rodx(0, 0, bore, J + .8, 99), .05)
    v.cut(v.rodx(0, 0, lambda x: bore + cone * ss(M - .3, M + .05, x), M - .35, 99), .04)


S = J_['SHANK_R']


def barrel():
    """Its own: the round knob of a brake the drawing has, three ports a side and a notch on top."""
    M, x = MUZZLE, MUZZLE - 11.6
    v = vol((J - 1.0, M - 5.0), (-1.4, 1.4), (-1.4, 1.4), .029)
    v.add(lathe(v, [(J, S), (x - 2.6, S), (x + 2.1, 1.10), (x + 2.4, 1.10), (M - 4.8, 1.04)], .05))
    plug(v, J, J_)
    v.cut(v.rodx(0, 0, .46, J + .8, 99), .05)
    for q in (x + 3.0, x + 3.4):
        line_round(v, q, 1.08, .05, .07)
    b = vol((M - 6.2, M + .1), (-1.95, 1.95), (-1.95, 1.95), .025)
    b.add(lathe(b, [(M - 6.0, 1.32), (M - 5.2, 1.32), (M - 4.9, 1.74), (M - 1.6, 1.80), (M - .7, 1.66), (M - .2, 1.30), (M, 1.10)], .10))
    b.cut(b.rodx(0, 0, .62, -99, 99), .05), b.cut(b.rodx(0, 0, 1.22, M - 4.3, M - 1.0), .06)
    for i in range(3):
        for s in both:
            hole(b, M - 3.95 + i * 1.12, s * 90, .40, .3, .07), hole(b, M - 3.95 + i * 1.12, s * 40, .30, .3, .06)
    b.cut(b.box((M - 1.05, M + 1), (-.34, .34), (.5, 9), .10), .06)
    knurl(b, M - 5.95, M - 5.25, 1.32, 30, .10)
    rifled(b, M - .1, .62)
    return dict(steel=v.mesh(), brake=b.mesh(), **wedge(x))


def barrel_short():
    """Cut back to the sight, a holed trumpet on what is left: all fire."""
    M, x = MUZZLE - 9.4, MUZZLE - 14.2
    v = vol((J - 1.0, x + 2.6), (-1.4, 1.4), (-1.4, 1.4), .029)
    v.add(lathe(v, [(J, S), (x + 2.5, S)], .05))
    plug(v, J, J_)
    v.cut(v.rodx(0, 0, .46, J + .8, 99), .05)
    b = vol((x + 1.9, M + .1), (-2.6, 2.6), (-2.6, 2.6), .029)
    b.add(lathe(b, [(x + 2.1, 1.50), (x + 2.7, 1.50), (M - .55, 2.40), (M, 2.30)], .08))
    b.cut(b.rodx(0, 0, .52, -99, 99), .04)
    b.cut(b.rodx(0, 0, lambda q: .60 + 1.42 * np.clip((q - x - 2.6) / (M - x - 2.6), 0, 1) ** .75, x + 2.4, 99), .06)
    for i in range(2):
        for k in range(9):
            hole(b, x + 3.35 + i * 1.25, 40 * k + 20 * (i % 2), .30 + .10 * i, .3, .06)
    return dict(steel=v.mesh(), cone=b.mesh(), **wedge(x))


def barrel_long():
    """A machine gun's: heavy, holed, with two legs folded under it."""
    M, x = MUZZLE + 13.0, MUZZLE - 11.6
    v = vol((J - 1.0, M - 5.0), (-1.75, 1.75), (-1.75, 1.75), .032)
    v.add(lathe(v, [(J, S), (x - 2.6, S), (x + 2.1, 1.30), (x + 2.3, 1.58), (x + 3.4, 1.58), (x + 3.6, 1.40), (M - 4.8, 1.26)], .05))
    plug(v, J, J_)
    v.cut(v.rodx(0, 0, .46, J + .8, 99), .05)
    for k in range(6):
        t = math.radians(60 * k + 30)
        v.cut(v.capsule((x + 5.6, 1.62 * math.sin(t), 1.62 * math.cos(t)), (M - 6.6, 1.52 * math.sin(t), 1.52 * math.cos(t)), .42), .06)
    b = vol((M - 6.3, M + .1), (-2.55, 2.55), (-2.0, 2.0), .028)
    b.add(b.plate(fil([(M - 6.1, -1.45), (M - 5.4, -1.72), (M - .6, -1.72), (M, -1.35), (M, 1.35), (M - .6, 1.72), (M - 5.4, 1.72), (M - 6.1, 1.45)], .25), np.interp(b.x, [M - 6.1, M - 5.0, M - .5, M], [1.5, 2.3, 2.3, 1.9]).astype(np.float32)[:, None] * np.ones((1, len(b.z)), np.float32), r=.22))
    b.cut(b.rodx(0, 0, .62, -99, 99), .05)
    for i in range(3):
        b.cut(b.box((M - 4.85 + i * 1.45, M - 3.95 + i * 1.45), (-9, 9), (-.95, .95), .22), .08)
    for i in range(3):
        hole(b, M - 4.4 + i * 1.45, 0, .32, .7, .05)
    X0 = x + 2.9                                                                                   # two legs, folded forward
    c = vol((X0 - 1.3, X0 + 1.6), (-2.6, 2.6), (-3.1, 1.9), .027)
    c.add(c.rodx(0, 0, 1.92, X0 - .75, X0 + .75, .12)), c.add(c.box((X0 - .75, X0 + .75), (-1.0, 1.0), (-2.75, -1.2), .15), .15)
    c.add(c.rody(X0, -2.25, .62, -2.35, 2.35, .10), .10), c.cut(c.rodx(0, 0, 1.45, -99, 99)), c.cut(c.rody(X0, -2.25, .22, -9, 9), .04)
    legs = []
    for s in both:
        legs.append(B.tube([(X0, s * 1.75, -2.25), (X0 + 8.0, s * 1.62, -2.42), (X0 + 14.8, s * 1.50, -2.55)], np.array([.40, .36, .30]), 16))
        f = vol((X0 + 14.2, X0 + 16.6), (-.75, .75), (-3.5, -1.7), .022)
        f.add(f.plate(fil([(X0 + 14.4, -2.95), (X0 + 14.4, -2.15), (X0 + 15.5, -2.1), (X0 + 16.4, -2.9), (X0 + 16.2, -3.3), (X0 + 15.4, -3.1)], .2), .50, r=.12))
        legs.append(B.at(f.mesh(), (0, s * 1.50, 0)))
        for q in (3.4, 4.0, 4.6):
            legs.append(B.at(B.ring(.42, .07), (X0 + q, s * 1.70, -2.32), (0, 0, 0)) if False else turned([(q - .1, .36), (q - .1, .47), (q + .1, .47), (q + .1, .36)], (X0, s * 1.70, -2.31 - .02 * q), 'x', 20))
    return dict(steel=v.mesh(), brake=b.mesh(), collar=c.mesh(), legs=join(legs), **wedge(x))


# ================================================================ front ends
def ribbed(L, z0=-3.05, end=None):
    """The black shell of the drawing, cut slantwise deep enough for fingers; and the ring that stands against the body."""
    v = vol((J + .9, J + L - .5), (-3.05, 3.05), (z0 - .1, 2.6), .031)
    sec = rounded(v, 2.86, z0, 2.35, 1.35)
    v.add(v.meet(sec, np.minimum(v.X - np.float32(J + 1.0), np.float32(J + L - .6) - v.X), .22))
    X, Z = v.X, v.Z
    w = 1.55
    f = np.abs(((X - .80 * Z - J) / w) % 1 - .5) * w
    deep = .34 * np.clip(1 - (f / .34) ** 2, 0, 1) ** .5
    lim = np.minimum(np.minimum(X - np.float32(J + 1.75), np.float32(J + L - 1.35) - X), np.minimum(1.25 - Z, Z - np.float32(z0 + .35)))
    v.cut(full(v, np.minimum(np.minimum(deep - sec, lim), np.abs(v.Y) - 1.9)), .07)
    for s in both:                                                                                 # a line over the cuts
        v.cut(v.box((J + 1.6, J + L - 1.2), *[sorted((s * 2.74, s * 9))], (1.50, 1.60), 0), .03)
    v.cut(v.rodx(0, 0, 1.62, -99, 99)), v.cut(v.rodx(0, 2.75, 1.12, -99, 99), .05)
    r = vol((J - .05, J + 1.5), (-3.05, 3.05), (z0 - .1, 2.75), .029)
    r.add(r.rodx(0, 0, J_['OUT'], J, J + 1.0, .06)), r.add(r.meet(rounded(r, 2.62, z0 + .15, 2.55, 1.25), np.minimum(r.X - np.float32(J + .35), np.float32(J + 1.15) - r.X), .08), .08)
    r.cut(r.rodx(0, 0, J_['IN'], -99, 99), .06)
    return v, r


def gastube(L):
    """Bright, three slots in its back: what goes past in it is red with heat."""
    v = vol((J + .7, J + L + .5), (-1.25, 1.25), (1.5, 4.05), .025)
    v.add(lathe(v, [(J + .8, .98), (J + L - 2.0, .98), (J + L - 1.9, 1.10), (J + L - 1.0, 1.10), (J + L - .9, .92), (J + L + .4, .92)], .06, 2.75))
    for i in range(3):
        x = J + 3.0 + i * (L - 8.0) / 2
        v.cut(v.box((x, x + 2.1), (-9, 9), (3.18, 9), .20), .07)
    v.cut(v.rodx(0, 2.75, .70, J + 1.4, J + L - .4, .05)), line_round(v, J + 1.7, .98, .05, .08, 2.75), line_round(v, J + 2.1, .98, .05, .08, 2.75)
    core = turned([(J + 1.4, 0), (J + 1.4, .50), (J + L - .5, .50), (J + L - .5, 0)], (0, 0, 2.75), 'x', 24)
    return v.mesh(), core


def cap_(L, z0=-3.05):
    v = vol((J + L - 1.1, J + L + .1), (-3.1, 3.1), (z0 - .15, 3.95), .028)
    v.add(v.meet(rounded(v, 2.92, z0 - .05, 2.42, 1.38), np.minimum(v.X - np.float32(J + L - .95), np.float32(J + L) - v.X), .12))
    v.add(v.rodx(0, 2.75, 1.26, J + L - .95, J + L, .10), .10)
    v.cut(v.rodx(0, 0, 1.45, -99, 99), .05), v.cut(v.rodx(0, 2.75, .99, -99, 99))
    for s in both:
        for z in (-1.0, .4):
            v.cut(full(v, np.minimum(.30 - np.hypot(v.Y - np.float32(s * 2.10), v.Z - np.float32(z)), v.X - np.float32(J + L - .35))), .05)
    return v


FL = 18.6


def launcher():
    """Under it, a barrel for a fist-sized shell, that slides ahead to be loaded."""
    g = vol((J + .3, J + 5.0), (-3.0, 3.0), (GZ - 3.1, -2.3), .030)                                  # its breech
    g.add(g.rodx(0, GZ, GR + .18, J + .6, J + 3.3, .14))
    g.add(g.box((J + .6, J + 3.3), (-1.75, 1.75), (GZ, -2.7), .18), .25)
    g.add(g.box((J + 1.0, J + 4.8), (-1.15, 1.15), (GZ - 3.0, GZ - 1.6), .15), .20)
    g.cut(g.rodx(0, GZ, 1.30, -99, J + .85), .05), g.add(g.rodx(0, GZ, .55, J + .55, J + 1.2, .08))
    g.cut(g.rodx(0, GZ, GB + .12, J + 2.75, 99), .05)
    for s in both:
        g.cut(g.rody(J + 1.95, -3.75, .42, *sorted((s * 1.1, s * 9))), .06)
        g.cut(full(g, np.minimum(.05 - np.abs(g.X - np.float32(J + 2.9)), np.hypot(g.Y, g.Z - np.float32(GZ)) - (GR + .09))), .02)
    b = vol((J + 3.3, J + 22.6), (-2.95, 2.95), (GZ - 2.95, GZ + 2.95), .034)                         # its barrel: ribbed where the hand draws it, holed ahead of that only skin deep
    b.add(lathe(b, [(J + 3.4, GR), (J + 6.0, GR), (J + 6.2, GR - .16), (J + 19.9, GR - .16), (J + 20.1, GR + .10), (J + 21.9, GR + .10), (J + 22.4, GR - .10)], .07, GZ))
    rad = np.hypot(b.Y, b.Z - np.float32(GZ))
    for i in range(9):
        x = J + 7.4 + i * .82
        b.add(full(b, np.minimum(np.minimum(GR + .16 - rad, .21 - np.abs(b.X - np.float32(x))), -(b.Z - np.float32(GZ)) + 1.6)), .07)
    b.cut(b.rodx(0, GZ, GB, -99, 99), .08), line_round(b, J + 21.0, GR + .10, .07, .11, GZ), line_round(b, J + 4.4, GR, .06, .09, GZ)
    b.add(b.box((J + 3.5, J + 19.5), (-.42, .42), (GZ + GR - .35, GZ + GR + .22), .08), .06)          # the rail it runs on
    k = cap_(FL)
    h = vol((J + FL - 1.9, J + FL + .05), (-3.2, 3.2), (GZ - 3.05, -2.2), .030)                       # the hanger it slides through
    h.add(h.rodx(0, GZ, GR + .34, J + FL - 1.5, J + FL - .15, .12)), h.add(h.box((J + FL - 1.5, J + FL - .15), (-1.5, 1.5), (GZ + 1.6, -2.75), .14), .30)
    h.cut(h.rodx(0, GZ, GR + .10, -99, 99), .05)
    q = vol((J + .1, J + 6.0), (-.9, .9), (GZ - 6.5, GZ - 2.6), .022)
    L_ = spline([(J + .9, GZ - 3.0), (J + 1.0, GZ - 4.6), (J + 2.2, GZ - 5.9), (J + 4.0, GZ - 5.6), (J + 5.1, GZ - 4.2), (J + 5.2, GZ - 2.8)], 10)
    q.add(q.plate(L_, .62, r=.11, width=.40))
    t = vol((J + 1.3, J + 4.4), (-.5, .5), (GZ - 5.6, GZ - 2.7), .017)
    p = spline([(J + 2.5, GZ - 2.8), (J + 2.2, GZ - 3.7), (J + 2.4, GZ - 4.5), (J + 3.1, GZ - 5.1)], 10)
    t.add(t.plate(p, .32, r=.10, width=np.interp(np.linspace(0, 1, len(p)), [0, .4, 1], [.8, .5, .3])))
    c = J + 3.55                                                                                   # the shell: a fat brass cup and a red nose, a ring round it
    cup = turned([(c, 0), (c, .55), (c + .05, .62), (c + .05, .72), (c, .80), (c, GB + .16), (c + .24, GB + .16), (c + .30, GB - .10), (c + 4.3, GB - .06), (c + 4.4, GB - .12), (c + 4.4, 1.6)], (0, 0, GZ), 'x', 48)
    nose = turned([(c + 4.3, GB - .16), (c + 5.0, GB - .16), (c + 5.1, GB - .30), (c + 5.3, GB - .30), (c + 5.4, GB - .18), (c + 6.1, GB - .22), (c + 7.3, 1.55), (c + 8.1, .90), (c + 8.4, .45), (c + 8.45, 0)], (0, 0, GZ), 'x', 48)
    m = B.at(cup, (0, 0, 0)), B.at(nose, (0, 0, 0))
    return dict(breech=g.mesh(), glbarrel=b.mesh(), hanger=h.mesh(), glguard=q.mesh(), gltrigger=t.mesh(), glbrass=cup, glnose=nose, cglbrass=m[0]), k


def fscrews(L, z=-2.0):
    return join([B.both(B.screw(.30, 'hex', 15), (J + .78, -2.60, .3))])


def front():
    s, r = ribbed(FL)
    G, k = launcher()
    t, core = gastube(FL)
    return dict(shell=s.mesh(), ring=r.mesh(), cap=k.mesh(), gas=t, hot=core, fscrews=fscrews(FL), **G)


def front_plain():
    """The same shell with nothing hung under it: holes along its belly, a hand stop at its end."""
    s, r = ribbed(FL)
    for i in range(6):
        s.cut(full(s, np.minimum(.62 - np.hypot(s.X - np.float32(J + 3.2 + i * 2.35), s.Y), -1.2 - s.Z)), .10)
    k = cap_(FL)
    h = vol((J + FL - 3.6, J + FL + .3), (-1.6, 1.6), (-5.6, -2.7), .026)
    h.add(h.plate(fil([(J + FL - 3.2, -2.9), (J + FL - .1, -2.9), (J + FL - .1, -4.2), (J + FL - .5, -5.3), (J + FL - 1.2, -5.2), (J + FL - 1.9, -3.8)], (.05, .05, .5, .3, .4, .8)), 1.15, r=.18))
    h.cut(h.rody(J + FL - .85, -4.15, .34, -9, 9), .06)
    t, core = gastube(FL)
    return dict(shell=s.mesh(), ring=r.mesh(), cap=k.mesh(), gas=t, hot=core, stop=h.mesh(), fscrews=fscrews(FL))


def front_grip():
    """Bare steel round the barrel, holed all over, and a walnut handle hanging from it."""
    L = FL
    v = vol((J - .05, J + L + .1), (-2.75, 2.75), (-2.75, 2.75), .030)
    v.add(lathe(v, [(J, J_['OUT']), (J + 1.0, J_['OUT']), (J + 1.15, 2.40), (J + L - 1.0, 2.40), (J + L - .85, 2.62), (J + L - .2, 2.62), (J + L, 2.45)], .06))
    v.cut(v.rodx(0, 0, 2.10, J + .85, J + L - .6, .05)), v.cut(v.rodx(0, 0, J_['IN'], -99, 99), .06)
    v.add(v.box((J + 5.0, J + 12.6), (-1.1, 1.1), (-2.72, -2.0), .12), .10)
    line_round(v, J + .5, J_['OUT'], .06, .09), line_round(v, J + L - .52, 2.62, .05, .09)
    n = 7
    for i in range(n):
        for k in range(8):
            a = 45 * k + (22.5 if i % 2 else 0)
            if abs(a - 180) < 40 and 1 < i < 6 or abs(a) < 1 or abs(a) > 359:
                continue
            hole(v, J + 2.35 + i * 2.28, a, .72, 1.3, .09)
    x, w = J + 8.8, vol((J + 6.6, J + 11.4), (-1.75, 1.75), (-13.2, -2.6), .029)
    prof = np.interp(w.z, [-13.0, -12.4, -11.2, -9.0, -6.5, -4.6, -3.6, -2.7], [1.10, 1.55, 1.62, 1.38, 1.52, 1.30, 1.42, 1.42]).astype(np.float32)[None, None, :]
    c = np.float32(x) - (w.Z + 3.0) * np.float32(-.10)
    w.add(w.meet(full(w, prof - np.hypot(w.X - c, w.Y)), full(w, np.minimum(w.Z + 13.0, -3.35 - w.Z)), .35))
    for z in (-5.4, -6.35, -7.3, -8.25, -9.2, -10.15):
        w.cut(full(w, np.minimum(.13 - np.abs(w.Z - np.float32(z)), np.hypot(w.X - c, w.Y) - (prof - .12))), .06)
    f = vol((x - 2.2, x + 2.2), (-1.8, 1.8), (-3.75, -2.2), .024)
    f.add(f.box((x - 1.75, x + 1.75), (-1.30, 1.30), (-3.0, -2.45), .12)), f.add(full(f, np.minimum(1.60 - np.hypot(f.X - np.float32(x), f.Y), np.minimum(f.Z + 3.70, -2.6 - f.Z))), .10)
    f.cut(f.rodx(0, 0, 2.38, -99, 99))
    t, core = gastube(L)
    sad = vol((J + .9, J + L + .05), (-1.5, 1.5), (1.4, 4.1), .030)                                    # two straps hold the bright tube on
    for a in (J + 1.2, J + L - .9):
        sad.add(sad.rodx(0, 2.75, 1.24, a - .28, a + .55, .08)), sad.add(sad.box((a - .28, a + .55), (-1.0, 1.0), (1.9, 2.8), .08), .15)
    sad.cut(sad.rodx(0, 2.75, 1.0, -99, 99)), sad.cut(sad.rodx(0, 0, 2.36, -99, 99))
    return dict(sleeve=v.mesh(), wood=w.mesh(), saddle=f.mesh(), straps=sad.mesh(), gas=t, hot=core, fscrews=join([B.at(B.screw(.42, 'slot', 30), (0, 0, 0), (0, 0, 0)) if False else B.both(B.screw(.26, 'hex', 10), (x + q, -1.32, -2.72)) for q in (-1.35, 1.35)]))


# ================================================================ stocks
def collar(v):
    """What stands against the body's back: a plate CAP across, four pegs in its four sockets."""
    v.add(v.rodx(0, 0, J_['CAP'], BACK - 1.1, BACK, .10))
    for k in range(4):
        t = math.radians(45 + 90 * k)
        v.add(full(v, np.minimum(.17 - np.hypot(v.Y - np.float32(1.60 * math.sin(t)), v.Z - np.float32(1.60 * math.cos(t))), np.minimum(np.float32(BACK + .3) - v.X, v.X - np.float32(BACK - 1)))))
    v.cut(v.rodx(0, 0, .70, BACK - .3, 99), .05), line_round(v, BACK - .55, J_['CAP'], .07, .11)
    return v


STOCK = [(BACK - .7, 2.45), (-18.0, 2.45), (-34.5, 2.05), (-36.6, 1.7), (-37.6, -9.6), (-36.4, -10.2), (-33.0, -9.6), (-22.0, -5.3), (-16.4, -3.4), (BACK - .7, -2.5)]
MESH = [(s, x0, x1) for s in both for x0, x1 in ((-25.0, -17.4), (-33.6, -26.4))]


def stock():
    """The drawing's: a broad black comb with two panels of mesh in it either side of a rib, bright bars across, a steel plate at the shoulder."""
    v = vol((-37.9, BACK + .35), (-2.75, 2.75), (-10.4, 2.75), .036)
    P = fil(STOCK, (.1, 1.0, 1.2, .5, .8, .6, 1.2, 3.0, 2.0, .1))
    d = v.side(P)
    X, Z = v.x[:, None], v.z[None, :]
    wide = np.interp(Z, [-10, -5, -1.0, .8, 2.5], [1.50, 1.75, 2.30, 2.56, 2.50]) * np.interp(X, [-37, -30, -16, BACK - .5], [1.0, 1.0, 1.0, 1.02])
    t = 1 - np.clip(d / 1.1, 0, 1)
    top = ss(.6, 1.6, Z)
    h = (wide * (1 - (1 - .72) * (1 - np.sqrt(np.clip(1 - t ** 2.2, 0, 1))) * (1 - top))).astype(np.float32)
    v.add(v.plate(d.astype(np.float32), h, r=.42))
    collar(v)
    skin = np.abs(v.Y) - h[:, None, :]
    comb = np.interp(v.x, [-34.5, -18.0], [2.05, 2.45]).astype(np.float32)[:, None, None]
    for s, a, b in MESH:                                                                           # beds for the mesh, black behind
        v.cut(v.meet(full(v, np.minimum(np.minimum(v.X - np.float32(a), np.float32(b) - v.X), np.minimum(s * v.Y - .50, 2.02 - s * v.Y))), full(v, v.Z - (comb - .75)), .10), .06)
    v.cut(full(v, np.minimum(np.minimum(.11 - np.abs(v.Y), v.Z - (comb - .10)), np.minimum(v.X + 33.8, -16.6 - v.X))), .04)
    e = v.side(fil([(-34.4, .6), (-19.5, .6), (-19.5, -2.4), (-22.8, -3.5), (-33.0, -7.6), (-34.9, -8.0)], (.7, .5, .5, 2, .8, .6)))
    v.cut(full(v, np.minimum(e[:, None, :], skin + .16)), .06), v.cut(full(v, np.minimum(.05 - np.abs(e[:, None, :] + .30), skin + .08)), .02)
    holes(v, [(-31.0, -3.4)], 1.18, lip=.14)
    for x, z in ((-27.6, -2.7), (-24.7, -2.05)):                                                    # two more, smaller, only sunk
        for s in both:
            v.cut(v.rody(x, z, .74, *sorted((s * 1.35, s * 9))), .10)
    g = vol((-34.0, -17.0), (-2.2, 2.2), (.6, 2.7), .024)                                            # the mesh
    cg = np.interp(g.x, [-34.5, -18.0], [2.05, 2.45]).astype(np.float32)[:, None, None]
    for s, a, b in MESH:
        g.add(full(g, np.minimum(np.minimum(np.minimum(g.X - np.float32(a - .1), np.float32(b + .1) - g.X), np.minimum(s * g.Y - .42, 2.10 - s * g.Y)), np.minimum(cg - .20 - g.Z, g.Z - (cg - .42)))))
    row = np.floor((g.Y + 5) / .37)
    u = np.abs(((g.X + .33 * (row % 2)) / .66) % 1 - .5) * .66
    w_ = np.abs(((g.Y + 5) / .37) % 1 - .5) * .37
    g.cut(full(g, np.minimum(.115 - np.hypot(np.maximum(u - .10, 0), w_), 9)), .02)
    k = vol((-38.2, -14.0), (-2.95, 2.95), (.4, 3.0), .030)                                            # the bright bars
    ck = np.interp(k.x, [-34.5, -18.0], [2.05, 2.45]).astype(np.float32)[:, None, None]
    for a, b in ((-26.25, -25.15), (-17.25, -16.5), (-34.5, -33.75)):
        k.add(k.meet(full(k, np.minimum(k.X - np.float32(a), np.float32(b) - k.X)), full(k, np.minimum(2.16 - np.abs(k.Y), np.minimum(ck + .10 - k.Z, k.Z - (ck - .5)))), .06))
        k.cut(full(k, np.minimum(np.minimum(.05 - np.abs(k.X - np.float32((a + b) / 2)), k.Z - ck - .03), 1.9 - np.abs(k.Y))), .02)
    p = vol((-38.7, -36.2), (-2.55, 2.55), (-10.7, 2.4), .032)                                          # the plate at the shoulder
    L_ = np.array([(-37.0, 1.75), (-37.55, -3.6), (-37.95, -9.9)])
    hw = np.interp(p.z, [-10, -5, 0, 2], [1.55, 1.85, 2.42, 2.30]).astype(np.float32)[None, :] * np.ones((len(p.x), 1), np.float32)
    p.add(p.plate(spline(L_, 12), hw, r=.18, width=.62))
    for i in range(9):
        z = .9 - i * 1.15
        x = np.interp(z, L_[::-1, 1], L_[::-1, 0])
        p.cut(full(p, np.minimum(.11 - np.abs(p.Z - np.float32(z)), np.float32(x - .22) - p.X)), .05)
    q = turned([(-1.95, 1.18), (-1.95, 1.50), (-1.80, 1.56), (1.80, 1.56), (1.95, 1.50), (1.95, 1.18), (-1.95, 1.18)], (0, 0, 0), 'x', 40)         # a steel ring through it
    Q = np.c_[q[0][:, 1] - 31.0, q[0][:, 0], q[0][:, 2] - 3.4].astype(np.float32)
    return dict(stock=v.mesh(), mesh=g.mesh(), bars=k.mesh(), plate=p.mesh(), eye=(Q, q[1][:, ::-1], q[2]), sscrews=join([B.both(B.screw(.36, 'hex', 15), (-15.4, -2.33, -.4)), B.both(B.screw(.36, 'hex', 40), (-35.7, -1.73, -6.6))]))


def stock_bones():
    """Cut out of plate: as light as it can be made, and a slip of walnut for the cheek."""
    v = vol((-37.3, BACK + .35), (-2.75, 2.75), (-10.2, 2.75), .034)
    collar(v)
    O = fil([(BACK - .8, 2.0), (-35.4, 1.3), (-36.6, -9.2), (-34.8, -9.6), (-30.0, -7.0), (-20.0, -3.6), (BACK - .8, -2.1)], (.3, .8, .6, .7, 2, 4, .4))
    v.add(v.plate(O, np.interp(v.x, [-37, -18, BACK - .9], [.62, .72, 1.9]).astype(np.float32)[:, None] * np.ones((1, len(v.z)), np.float32), r=.18), .20)
    W = fil([(-19.2, .2), (-33.6, -.35), (-34.5, -7.4), (-30.8, -5.9), (-20.6, -2.3)], (.6, .8, .9, 1.8, .8))
    v.cut(v.plate(W, 9, r=0), .14)
    v.add(v.plate(spline([(-26.2, .1), (-27.2, -4.7)], 6), .55, r=.14, width=1.0), .22)
    holes(v, [(-16.4 - i * 1.25, .1 - .0 * i) for i in range(2)], .34, lip=.07)
    holes(v, [(-35.45 - .09 * i, -.6 - i * 1.55) for i in range(5)], .30, lip=.06)
    w = vol((-32.6, -19.4), (-1.75, 1.75), (.3, 2.95), .030)
    q = v.side(O)
    w.add(w.meet(full(w, np.minimum(np.minimum(w.X + 32.4, -19.6 - w.X), np.minimum(1.52 - np.hypot(w.Y, (w.Z - .95) * .86), w.Z - .5))), full(w, w.Z - .5), .15))
    w.cut(full(w, np.minimum(.78 - np.abs(w.Y), (1.28 + (w.X + 35.4) * .031) + .34 - w.Z)))
    p = vol((-38.0, -35.4), (-1.9, 1.9), (-10.3, 2.2), .030)
    L_ = np.array([(-36.1, 1.7), (-36.7, -3.8), (-37.2, -9.7)])
    p.add(p.plate(spline(L_, 12), 1.55, r=.18, width=.60))
    for z in (-8.0, -5.9, -3.8, -1.7, .4):
        p.cut(full(p, .52 - np.hypot(p.Y, p.Z - np.float32(z))), .08)
    return dict(frame=v.mesh(), cheek=w.mesh(), plate=p.mesh(), sscrews=join([B.both(B.screw(.26, 'slot', 30), (x, -1.44, .95)) for x in (-30.6, -21.4)]))


def stock_none():
    """Nothing: a dome of steel over its back with a ring to hang it by."""
    v = vol((BACK - 3.0, BACK + .35), (-2.75, 2.75), (-2.75, 2.75), .029)
    C = J_['CAP']
    v.add(lathe(v, [(BACK - 2.4 + t, C * math.sqrt(max(0, 1 - ((1.7 - t) / 1.7) ** 2.4)) + .001 if t < 1.7 else C) for t in np.linspace(0, 2.4, 30)], .05))
    collar(v)
    for i in range(6):
        t = math.radians(60 * i)
        v.cut(full(v, np.minimum(.30 - np.hypot(v.Y - np.float32(1.42 * math.sin(t)), v.Z - np.float32(1.42 * math.cos(t))), np.float32(BACK - 1.75) - v.X)), .08)
    k = vol((BACK - 3.9, BACK - 1.8), (-.85, .85), (-.95, .95), .022)
    k.add(k.rody(BACK - 3.0, 0, .72, -.50, .50, .10)), k.add(k.box((BACK - 3.0, BACK - 2.0), (-.50, .50), (-.72, .72), .08))
    k.cut(k.rody(BACK - 3.05, 0, .36, -9, 9), .06)
    a = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    r = B.tube(np.c_[BACK - 3.05 - .12 * (1 - np.cos(a)), 1.30 * np.sin(a), -1.25 + 1.28 * np.cos(a)], .20, 12, close=True)
    return dict(dome=v.mesh(), eyelet=k.mesh(), loop=r)


# ================================================================ sights
def sole(v, half=1.10, tall=.55, x0=None, x1=None):
    v.add(v.box((T0 - J_['FOOT_L'] / 2 if x0 is None else x0, T0 + J_['FOOT_L'] / 2 if x1 is None else x1), (-J_['FOOT_W'], J_['FOOT_W']), (LAND, LAND + tall), .08))


ARCH = [(-7.05, LAND + .1), (-7.05, 8.25), (6.0, 8.05), (9.8, 7.85), (12.0, 6.9), (16.9, 3.75), (17.2, LAND + .1), (13.1, LAND + .1), (12.4, 3.75), (9.2, 5.55), (8.4, 5.70), (-.4, 5.85), (-2.0, 3.6), (-2.5, LAND + .1)]


def sight():
    """The drawing's: the arch over its back, and he looks along the inside of it."""
    v = vol((-7.3, 17.5), (-1.95, 1.95), (LAND - .05, 8.5), .031)
    half = np.interp(v.x, [-7, -2, 9, 13, 17], [1.62, 1.55, 1.48, 1.20, 1.12]).astype(np.float32)[:, None] * np.ones((1, len(v.z)), np.float32)
    d = v.side(fil(ARCH, (.05, .25, 1, 2.0, 2.0, .3, .1, .05, .8, 1.2, 1.0, 1.6, .8, .05)))
    v.add(v.plate(d, half, r=.24))
    sole(v), sole(v, x0=13.0, x1=17.2, tall=.45)
    v.cut(v.box((-99, 11.4), (-.92, .92), (6.95, 99), .25), .08)                                      # the channel
    skin = np.abs(v.Y) - half[:, None, :]
    e = v.side(fil([(-6.3, 3.6), (-6.3, 7.4), (-1.6, 7.4), (-1.6, 5.3), (-2.9, 3.6)], (.3, .4, .6, .8, .4)))         # the broad leg: a sunk face, a round mark in it, a square port
    v.cut(full(v, np.minimum(e[:, None, :], skin + .10)), .05)
    for s in both:
        v.add(full(v, np.minimum(np.minimum(1.02 - np.hypot(v.X + 4.25, v.Z - 6.05), s * v.Y - 1.0), 1.60 - s * v.Y)), .06)
        v.cut(full(v, np.minimum(.66 - np.hypot(v.X + 4.25, v.Z - 6.05), s * v.Y - 1.10)), .07)
        v.cut(v.box((-5.35, -3.65), *[sorted((s * 1.05, s * 9))], (3.80, 4.62), .12), .06)
    for i in range(5):                                                                               # holes along the arch
        x = .6 + i * 1.85
        for s in both:
            v.cut(v.rody(x, 7.42, .36, *sorted((s * .5, s * 9))), .06)
    v.cut(full(v, np.minimum(.045 - np.abs(v.Z - 6.50), np.minimum(skin + .07, np.minimum(v.X + 1.0, 10.2 - v.X)))), .02)
    h = vol((-9.0, -6.6), (-2.4, 2.4), (LAND + 1.9, 8.95), .024)                                        # the black hood
    P = fil([(-8.62, 5.05), (-8.45, 8.35), (-8.05, 8.75), (-6.8, 8.75), (-6.8, 5.05)], (.1, .35, .3, .2, .1))
    h.add(h.plate(P, np.interp(h.z, [5, 7.2, 8.75], [2.18, 2.10, 1.86]).astype(np.float32)[None, :] * np.ones((len(h.x), 1), np.float32), r=.18))
    h.cut(h.box((-99, 99), (-.55, .55), (6.98, 99), .14), .07)
    h.cut(h.box((-99, -8.18), (-1.75, 1.75), (5.35, 6.55), .15), .06)                                  # a sunk face under the lamps
    for s in both:
        h.cut(full(h, np.minimum(.42 - np.hypot(h.Y - np.float32(s * 1.22), h.Z - np.float32(EYE)), -8.14 - h.X)), .07)
        h.cut(h.box((-7.95, -7.7), *[sorted((s * 1.9, s * 9))], (5.6, 8.1), .05), .03), h.cut(h.box((-7.45, -7.2), *[sorted((s * 1.9, s * 9))], (5.6, 8.1), .05), .03)
    lamps = join([turned([(-8.40, 0), (-8.38, .16), (-8.30, .28), (-8.12, .34), (-8.02, .34), (-8.02, 0)], (0, s * 1.22, EYE), 'x', 28) for s in both])
    red = join([turned([(0, 0), (0, .64), (.05, .64), (.05, 0)], (0, 0, 0), 'x', 28)])
    R = []
    for s in both:
        q = red[0]
        R.append((np.c_[q[:, 1] - 4.25, s * (1.13 + q[:, 0]), q[:, 2] + 6.05].astype(np.float32), red[1] if s < 0 else red[1][:, ::-1], red[2]))
    return dict(arch=v.mesh(), hood=h.mesh(), lamps=lamps, red=join(R), tscrews=join([B.both(B.screw(.24, 'hex', 30 * i), (x, -1.16, LAND + .27)) for i, x in enumerate((14.0, 16.3))]))


def riser(v, x0, x1, top, h=.62):
    """What lifts another sight to the wedge's line: a holed web on the same foot."""
    sole(v)
    a, b = T0 - 2.1, T0 + 2.1
    v.add(v.plate(fil([(a, LAND + .3), (b, LAND + .3), (x1, top), (x0, top)], (.1, .1, .2, .2)), h, r=.12), .16)


def sight_dot():
    v = vol((T0 - 3.6, T0 + 4.0), (-2.15, 2.15), (LAND - .05, EYE + 2.15), .029)
    riser(v, T0 - 2.6, T0 + 2.8, EYE - 1.5)
    holes(v, [(T0 - 1.15, LAND + 1.55), (T0 + 1.15, LAND + 1.55)], .62, lip=.10)
    for x in (T0 - 1.7, T0 + 1.9):
        v.add(v.rodx(0, EYE, 1.95, x - .45, x + .45, .10), .08), v.add(v.box((x - .45, x + .45), (-1.25, 1.25), (EYE - 2.2, EYE - 1.3), .10), .12)
    v.add(lathe(v, [(T0 - 3.1, 1.72), (T0 - 2.6, 1.80), (T0 - 2.5, 1.66), (T0 + 2.7, 1.66), (T0 + 3.0, 1.88), (T0 + 3.7, 1.88)], .07, EYE), .04)
    v.cut(v.rodx(0, EYE, 1.44, -99, 99), .05)
    v.add(full(v, np.minimum(np.minimum(.66 - np.hypot(v.X - np.float32(T0 + .1), v.Y), v.Z - np.float32(EYE + 1.5)), np.float32(EYE + 2.05) - v.Z)), .05)
    v.cut(full(v, np.minimum(np.minimum(.075 - np.abs(v.Y), .48 - np.abs(v.X - np.float32(T0 + .1))), v.Z - np.float32(EYE + 1.95))), .02)
    return dict(base=v.mesh(), tscrews=join([B.both(B.screw(.24, 'hex', 20), (T0 + a, -1.16, LAND + .28)) for a in (-1.85, 1.85)] + [B.both(B.screw(.22, 'hex', 0), (T0 + a, -1.27, EYE - 1.75)) for a in (-1.7, 1.9)]))


def sight_scope():
    """A short fat glass, for the shot the mod's other trigger looked closer for."""
    v = vol((T0 - 6.4, T0 + 12.6), (-2.75, 2.75), (LAND - .05, EYE + 2.85), .034)
    riser(v, T0 - 2.4, T0 + 7.4, EYE - 1.5)
    v.add(v.box((T0 + 1.0, T0 + 7.0), (-.62, .62), (EYE - 2.4, EYE - 1.5), .1), .2)
    holes(v, [(T0 - 1.1, LAND + 1.5), (T0 + 1.35, LAND + 1.7)], .62, lip=.10)
    for x in (T0 - 1.4, T0 + 6.2):
        v.add(v.rodx(0, EYE, 1.86, x - .55, x + .55, .10), .08), v.add(v.box((x - .55, x + .55), (-1.2, 1.2), (EYE - 2.2, EYE - 1.2), .10), .12)
    v.add(lathe(v, [(T0 - 6.0, 1.98), (T0 - 5.7, 2.10), (T0 - 3.7, 2.10), (T0 - 2.8, 1.50), (T0 + 7.2, 1.50), (T0 + 8.9, 2.45), (T0 + 11.9, 2.52), (T0 + 12.3, 2.40)], .08, EYE), .05)
    v.add(v.box((T0 + 1.5, T0 + 3.7), (-1.72, 1.72), (EYE - 1.62, EYE + 1.62), .30), .12)
    v.cut(v.rodx(0, EYE, 1.62, -99, T0 - 5.0), .05), v.cut(v.rodx(0, EYE, 2.16, T0 + 11.2, 99), .05)
    for i in range(3):
        line_round(v, T0 - 5.2 + i * .45, 2.10, .09, .10, EYE)
    line_round(v, T0 + 11.4, 2.52, .06, .09, EYE)
    k = []
    for turn_, to in (((0, -90, 0), (T0 + 2.6, 0, EYE + 1.55)), ((0, 0, -90), (T0 + 2.6, -1.62, EYE))):
        q = vol((-.05, 1.25), (-1.1, 1.1), (-1.1, 1.1), .022)
        q.add(lathe(q, [(0, .86), (.30, .86), (.36, 1.0), (1.05, 1.0), (1.15, .90)], .05)), knurl(q, .45, 1.0, 1.0, 26, .09), q.cut(full(q, np.minimum(.08 - np.abs(q.Y), q.X - 1.08)), .02)
        k.append(B.at(q.mesh(), to, turn_))
    disc = turned([(0, 0), (0, 1.60), (.04, 1.60), (.04, 0)], (T0 - 5.02, 0, EYE), 'x', 40), turned([(0, 0), (0, 2.14), (.04, 2.14), (.04, 0)], (T0 + 11.22, 0, EYE), 'x', 40)
    return dict(tubes=v.mesh(), knobs=join(k), lens=join(disc), tscrews=join([B.both(B.screw(.24, 'hex', 20), (T0 + a, -1.16, LAND + .28)) for a in (-1.85, 1.85)] + [B.both(B.screw(.24, 'hex', 0), (T0 + a, -1.22, EYE - 1.65)) for a in (-1.4, 6.2)]))


def pane():
    a, z, x = np.linspace(0, 2 * math.pi, 49)[:-1], EYE - LAND, .6
    disc = lambda r, x: (np.vstack([[(x, 0, z)], np.c_[np.full(48, x), r * np.cos(a), z + r * np.sin(a)]]).astype(np.float32), np.array([(0, i + 1, (i + 1) % 48 + 1) for i in range(48)]))
    return dict(glass=disc(1.43, x), cross=disc(.085, x - .03))


# ================================================================
def _turn(a):
    s, q = math.sin(math.radians(a)), math.cos(math.radians(a))
    return np.array([(q, 0, s), (0, 1, 0), (-s, 0, q)])


def _to(n, k, a):
    (xa, ya, za, ta), (xk, yk, zk, tk) = _way(a - 1), _way(k - 1)
    R = _turn(tk) @ _turn(ta).T
    return ['%s%d' % (n, a), [round(float(q), 7) for q in R.ravel()], [round(float(q), 6) for q in np.array((xk, yk, zk)) - R @ np.array((xa, ya, za))]]


_K = range(1, N + 1)
SAME = {'%s%d' % (n, k): _to(n, k, 1 if k == 2 else 3) for n in ('brass', 'lead') for k in range(2, N + 1) if k != 3}
HUNG = hangs.maschine()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(receiver=36000, bar=8000, barbolts=700, dial=500, lower=15000, patch=4200, well=8000, catch=1500, grip=15000, guard=2400, trigger=1500, lever=3000, bolt=4600, handle=3000, telescope=600, screws=4200, magazine=21000, foot=1800, follower=300, cbrass=560, clead=260,
            **{'brass%d' % k: 560 if k < 3 else 200 for k in _K}, **{'lead%d' % k: 260 if k < 3 else 110 for k in _K})
PINS = dict(wedge=6500, post=200, pins=700)
SHELL = dict(shell=13000, ring=3000, cap=3600, gas=5000, hot=120, fscrews=500)
ALL = dict(
    body=(body, None, BODY, dict(telescope=.35, follower=.35, bolt=.9, cbrass=1.0, clead=1.0, bar=1.2), SAME),
    barrel=(barrel, 'barrel', dict(steel=4500, brake=6500, **PINS), {}),
    barrel_short=(barrel_short, 'barrel', dict(steel=3500, cone=7500, **PINS), {}),
    barrel_long=(barrel_long, 'barrel', dict(steel=9000, brake=6000, collar=3500, legs=5200, **PINS), {}),
    front=(front, 'front', dict(breech=6000, glbarrel=13000, hanger=2600, glguard=1300, gltrigger=700, glbrass=1100, glnose=900, cglbrass=1100, **SHELL), dict(hot=.3), dict(cglbrass=['glbrass', [1, 0, 0, 0, 1, 0, 0, 0, 1], [0, 0, 0]])),
    front_plain=(front_plain, 'front', dict(stop=1600, **SHELL), dict(hot=.3)),
    front_grip=(front_grip, 'front', dict(sleeve=17000, wood=5500, saddle=1800, straps=2600, gas=5000, hot=120, fscrews=500), dict(hot=.3)),
    stock=(stock, 'stock', dict(stock=16000, mesh=22000, bars=1800, plate=4500, eye=900, sscrews=900), {}),
    stock_bones=(stock_bones, 'stock', dict(frame=13000, cheek=3200, plate=4500, sscrews=700), {}),
    stock_none=(stock_none, 'stock', dict(dome=5500, eyelet=1200, loop=900), {}),
    sight=(sight, 'top', dict(arch=14000, hood=4500, lamps=700, red=200, tscrews=900), {}),
    sight_dot=(sight_dot, 'top', dict(base=9500, tscrews=1500), {}),
    sight_scope=(sight_scope, 'top', dict(tubes=11000, knobs=3500, lens=200, tscrews=1500), {}))
_bore = '(np.hypot(y,z) < .50)'
INSIDE = dict(body=dict(receiver='np.hypot(y, z) < 1.66', magazine='(abs(y) < 1.18) & (abs(x-%.2f-%.4f*(-z-1.9)**2) < 3.14)' % (MX, BEND), well='(abs(y) < 1.42) & (abs(x-%.2f-%.4f*(-z-1.9)**2) < 3.6) & (z > -8.3)' % (MX, BEND)),
              barrel=dict(steel=_bore), barrel_short=dict(steel=_bore), barrel_long=dict(steel=_bore), front=dict(shell='np.hypot(y,z) < 1.7', glbarrel='np.hypot(y,z-(%.2f)) < 2.16' % GZ), front_plain=dict(shell='np.hypot(y,z) < 1.7'), front_grip=dict(sleeve='np.hypot(y,z) < 2.14'))
PANES = dict(sight_dot=pane)
HID = ('cbrass', 'clead', 'cglbrass')
_c = (18.0, 0, -4.8)
CAMS = dict(all=((.24, 1, .24), (19.0, 0, -5.4), 138, 0, .46), hero=((.24, 1, .24), (18.5, 0, -4.8), 126, 0, .46), right=((-.26, -1, .24), (16.0, 0, -4.8), 112, 0, .46), eye=((-1, .30, .46), (2.0, 0, -1.0), 72, 0, .60), close=((-.30, 1, .34), (4.0, 0, 0), 44, 0, .56), port=((.25, -1, .30), (20, 0, -1.5), 40, 0, .56))
STAGE = 'dict(fstop=16,wall=90,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_short=('barrel_short', 'front_grip', 'stock_none', 'sight_dot'), whole_long=('barrel_long', 'front_plain', 'stock_bones', 'sight_scope'))

if __name__ == '__main__':
    sections.run(globals())
