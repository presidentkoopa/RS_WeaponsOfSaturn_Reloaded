"""Weapons of Saturn's Coach Gun, forged. Two barrels, no stock to speak of, no manners at all.

Traced from DBBLA0 (38 x 11, its right side) and held to CCHGA0 (the two round fences with a bright eye in each, three lines between them), PKS2B0..E0 (browned barrels, a sunk rib,
a fat pale forend in a black pebbled cup) and PKS2H0, SH2RA0 (the breech open). 1.6 cm a pixel, x = 0 at the trigger, z = 0 between the bores, y to its left.

    python weapon.py [coarse]        parts.npz, weapon.json.   coarse=2: twice as rough, for a look

What is its own and why:
  peepholes  three round holes over each chamber, as the Riot Gun has all down its shield: brass and red behind them when it is loaded, black when it is not.
  sunk rib   the drawing has a dark valley between the barrels and nothing standing up in it. You aim down the valley.
  cap        the stock was sawn off with the saw that did the barrels. An iron cap is screwed over the cut, with a ring for a strap: it is for the back of a head.
  cup        black iron, pebbled so that a wet hand holds it. The wood behind it split once; the cup is what keeps it."""
import json
import math
import os
import sys

import numpy as np
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import Vol, join, save, spline, turned  # noqa: E402

S = 1.6
X = lambda p: (p - 11.8) * S
Z = lambda q: (1.25 - q) * S
P = lambda *a: [(X(p), Z(q)) for p, q in a]
ROUGH = 1.0
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
BORE, R = 2.02, 1.96                             # how far each barrel is from the middle, and its radius
FACE, BREECH = 3.22, 3.28
MOUTH = X(38.0)
HX, HZ, KNUCKLE = 11.2, -4.75, 1.25              # what it turns on
SHELL_R, SHELL_L, CHAMBER = 1.10, 7.0, 1.135
tube_r = lambda x: R - .10 * ss(X(20), X(37), x) + .24 * (1 - ss(5.0, 14.0, x))
CUP0, CUP1, WOOD1 = HX - .1, 14.6, X(32.6)       # the cup, and the wood in front of it

STOCK = P((.3, 6.3), (1.0, 5.1), (2.0, 4.05), (3.1, 3.15), (4.6, 2.55), (6.2, 1.95), (7.6, 1.34), (8.7, 1.16), (10.2, 1.45), (10.2, 4.4), (9.4, 4.75), (8.2, 5.45), (7.0, 6.4), (5.9, 7.6), (5.0, 8.8), (4.35, 10.0), (4.05, 10.75), (.75, 10.15), (.15, 8.4))
CAP = P((.40, 9.0), (.72, 10.12), (4.03, 10.72), (4.45, 9.85), (4.62, 9.95), (4.30, 11.0), (4.05, 11.22), (.52, 10.62), (.28, 10.42), (.10, 9.1))
GUARD = P((9.4, 4.9), (9.55, 6.1), (10.2, 7.15), (11.8, 7.45), (13.2, 7.0), (14.0, 5.9), (14.2, 4.9))
TRIG = P((10.75, 4.5), (10.45, 5.4), (10.42, 6.0), (10.62, 6.5), (10.95, 6.85))


def vol(x, y, z, vox):
    return Vol(x, y, z, vox * ROUGH)


def meet(v, a, b, r=0.0):
    return v.meet(np.broadcast_to(a, v.F.shape), np.broadcast_to(b, v.F.shape), r)


def egg(d, half, drop, reach, vox=0.0):
    """Half the thickness, from how far in from the outline."""
    t = 1 - np.clip(d / reach, 0, 1)
    h = (half - drop * (1 - np.sqrt(np.clip(1 - t * t, 0, 1)))).astype(np.float32)
    return nd.gaussian_filter(h, .20 / vox) if vox else h


def skin(v, x, z, side):
    i, k = int(np.argmin(abs(v.x - x))), int(np.argmin(abs(v.z - z)))
    on = np.nonzero(v.F[i, :, k] > 0)[0]
    return float(v.y[on[-1] if side > 0 else on[0]]) if len(on) else side * 1.4


# ================================================================ the grip
def grip_side(v):
    return v.side(spline(STOCK, 8, closed=True))


def grip_half(v, d):
    return egg(d, v.map(lambda x, z: 1.62 + .28 * ss(Z(6.5), Z(10), z) - .12 * ss(X(8.2), X(9.6), x)), 1.25, 2.0, v.vox)


def stock():
    v = vol((X(-.1), X(11.2)), (-2.3, 2.3), (Z(11.0), Z(.2)), .032)
    d = grip_side(v)
    h = grip_half(v, d)
    v.add(v.plate(d, h, r=.10))
    # sawn, and the end left as the saw left it: the cap sits on that
    c0, c1 = np.array(P((.6, 10.05))[0]), np.array(P((4.2, 10.7))[0])
    n = np.array([c1[1] - c0[1], -(c1[0] - c0[0])])
    n = n / np.linalg.norm(n)
    v.cut(np.broadcast_to((v.X - c0[0]) * n[0] + (v.Z - c0[1]) * n[1], v.F.shape))
    # cut diamonds where the palm is, coarse, gone smooth in the middle
    G = spline(P((3.2, 4.7), (5.9, 3.7), (6.9, 4.2), (6.0, 6.1), (4.3, 8.6), (2.2, 8.3), (1.9, 6.6)), 8, closed=True)
    G = v.side(G)
    a, b = (v.X * .97 + v.Z * .25), (v.X * .25 - v.Z * .97)
    k = .56
    groove = np.minimum(np.abs((a % k) - k / 2), np.abs((b % k) - k / 2))
    v.cut(np.broadcast_to(np.minimum(np.minimum(.095 - groove, np.abs(v.Y) - h[:, None, :] + .085), G[:, None, :]), v.F.shape))
    e = np.minimum(G + .10, .05 - np.abs(G))
    v.cut(np.broadcast_to(np.minimum(e[:, None, :], np.abs(v.Y) - h[:, None, :] + .08), v.F.shape), r=.02)
    # a groove down the back for the tang
    return v.mesh()


def cap():
    v = vol((X(-.3), X(5.0)), (-2.35, 2.35), (Z(11.6), Z(8.6)), .026)
    out = v.side(spline(P((.0, 8.95), (.10, 9.7), (.45, 10.55), (.9, 10.72), (3.9, 11.25), (4.3, 11.12), (4.72, 10.1), (4.9, 9.72), (3.3, 9.35), (1.6, 9.05)), 6, closed=True))
    d = grip_side(v)
    h = grip_half(v, np.maximum(d, .02)) + .16
    body = np.minimum(h[:, None, :] - np.abs(v.Y), out[:, None, :])
    v.add(meet(v, np.minimum(h[:, None, :] - np.abs(v.Y), 9), out[:, None, :], .16))
    inner = np.minimum(np.minimum(grip_half(v, d)[:, None, :] - np.abs(v.Y) + .01, d[:, None, :] + .01), 9)
    c0, c1 = np.array(P((.6, 10.05))[0]), np.array(P((4.2, 10.7))[0])
    n = np.array([c1[1] - c0[1], -(c1[0] - c0[0])])
    n = n / np.linalg.norm(n)
    v.cut(np.broadcast_to(np.minimum(inner, -((v.X - c0[0]) * n[0] + (v.Z - c0[1]) * n[1])), v.F.shape))
    u = (c1 - c0) / np.linalg.norm(c1 - c0)
    t = (v.X - c0[0]) * u[0] + (v.Z - c0[1]) * u[1]
    s = (v.X - c0[0]) * n[0] + (v.Z - c0[1]) * n[1]
    for i in range(7):                              # filed across its foot, so that it bites
        v.cut(np.broadcast_to(np.minimum(.10 - np.abs(t - (.75 + i * .72)), s - .74), v.F.shape), r=.04)
    return v.mesh()


def ring():
    x, z = X(2.6), Z(11.05)
    v = vol((x - .9, x + 1.0), (-.8, .8), (z - 1.6, z + .5), .020)
    v.add(v.capsule((x, 0, z + .3), (x, 0, z - .42), .24), r=.10)
    t = np.hypot(np.hypot(v.X - x - .02, v.Z - (z - .84)) - .48, v.Y)
    v.add(np.broadcast_to(.155 - t, v.F.shape), r=.08)
    return v.mesh()


def tang():
    """Down the back of the grip from the block, let in, two screws."""
    line = spline(P((4.4, 2.62), (6.2, 1.99), (7.6, 1.32), (8.9, 1.0), (10.6, .84)), 12)
    v = vol((X(4.0), X(11.2)), (-.9, .9), (Z(3.1), Z(.3)), .024)
    v.add(v.plate(line, .66, r=.07, width=np.interp(np.linspace(0, 1, len(line)), [0, .08, 1], [.10, .24, .30])))
    return v.mesh()


# ================================================================ the action: what stays
def frame(v, grow=0.0):
    half = v.map(lambda x, z: 1.80 + 1.05 * ss(X(10.0), X(12.4), x)) + grow
    q = spline(P((9.0, 1.4), (10.2, .85), (12.0, .62), (14.4, .55), (14.4, 4.9), (11.0, 4.95), (9.2, 4.75)), 6, closed=True)
    v.add(v.plate(q, half, r=.34))
    for sg in (1, -1):                              # the fences: two balls, as round as CCHGA0's
        e = 1 - np.sqrt(((v.X - np.float32(3.1)) / 3.0) ** 2 + ((v.Y - np.float32(sg * (BORE + .06))) / 2.26) ** 2 + ((v.Z - np.float32(.05)) / 2.28) ** 2)
        v.add(np.broadcast_to(e * 2.2 + grow, v.F.shape).astype(np.float32), r=.16)


def action():
    v = vol((X(8.6), HX + 1.45), (-4.45, 4.45), (HZ - 1.45, 2.6), .034)
    frame(v)
    v.cut(v.box((FACE - .11, 99), (-9, 9), (Z(4.25), 9)))
    bar = v.plate(spline(P((9.4, 4.9), (11.0, 4.3), (13.0, 4.0), (HX / S + 11.8, 4.05), (HX / S + 11.8, 5.15), (12.0, 5.2)), 5, closed=True), v.map(lambda x, z: 1.45 + 1.10 * ss(X(9.8), X(12.4), x)), r=.14)
    v.add(np.where(np.broadcast_to(v.X < FACE - .3, v.F.shape), bar, np.minimum(bar, 9)), r=.12)
    v.cut(v.box((FACE - .11, 99), (-9, 9), (Z(4.2), 9)), r=.03)
    v.add(v.rody(HX, HZ, KNUCKLE, -2.6, 2.6, .10), r=.02)
    v.cut(v.box((4.10, 6.36), (-.86, .86), (HZ - 3, Z(3.9)), r=.05), r=.03)                               # the slot the lump drops into
    v.cut(v.box((-9, 9), (-.60, .60), (1.02, 9)), r=.03)                                                  # and the one the latch runs in
    v.cut(v.box((X(10.1), X(11.3)), (-.27, .27), (HZ - 3, Z(4.7)), r=.05), r=.03)                         # the trigger's
    for sg in (1, -1):                              # the eyes' seats
        p, n = eye(sg)
        t = sum((c - np.float32(a)) * b for c, a, b in zip((v.X, v.Y, v.Z), p, n))
        rr = np.sqrt(np.maximum((v.X - np.float32(p[0])) ** 2 + (v.Y - np.float32(p[1])) ** 2 + (v.Z - np.float32(p[2])) ** 2 - t * t, 0))
        v.cut(np.broadcast_to(np.minimum(.60 - rr, t + .12), v.F.shape), r=.05)
    # a border let in along each flank, and the flat inside it
    q = v.side(spline(P((9.9, 2.1), (11.8, 1.9), (12.9, 2.6), (12.9, 4.35), (10.2, 4.45)), 5, closed=True))
    half = v.map(lambda x, z: 1.80 + 1.05 * ss(X(10.0), X(12.4), x))
    v.cut(np.broadcast_to(np.minimum(np.abs(v.Y) - (half[:, None, :] - .07), q[:, None, :]), v.F.shape), r=.03)
    return v.mesh()


def eye(sg):
    """The bright point on each fence, and which way it looks: back, up and a little out, at the one who holds it."""
    n = np.array((-.66, sg * .26, .70))
    n /= np.linalg.norm(n)
    c, r = np.array((3.1, sg * (BORE + .06), .05)), np.array((3.0, 2.26, 2.28))
    k = 1 / np.linalg.norm(n / r)
    return c + n * k * .985, n


def eyes():
    out = []
    for sg, turn in ((1, 25), (-1, -48)):
        p, n = eye(sg)
        v, f, c = B.screw(.54, 'slot', turn)
        y = -n
        x = np.cross(y, (0, 0, 1.0))
        x /= np.linalg.norm(x)
        M = np.stack([x, y, np.cross(x, y)], 1)
        out.append(((v @ M.T + p - n * .03).astype(np.float32), f, c))
    return join(out)


def face():
    """What the shells rest against."""
    v = vol((2.9, 3.35), (-4.45, 4.45), (Z(4.3), 2.6), .026)
    frame(v, -.035)
    v.cut(v.box((-9, 3.02), (-9, 9), (-9, 9))), v.cut(v.box((FACE, 9), (-9, 9), (-9, 9)), r=.03)
    v.cut(v.box((-9, 9), (-.62, .62), (1.0, 9)))
    for sg in (1, -1):
        v.cut(meet(v, .56 - np.hypot(v.Y - np.float32(sg * BORE), v.Z), v.X - (FACE - .05)), r=.015)
        v.cut(meet(v, .035 - np.abs(np.hypot(v.Y - np.float32(sg * BORE), v.Z) - 1.18), v.X - (FACE - .022)))
    return v.mesh()


def firing():
    out = []
    for sg in (1, -1):
        f = FACE
        out.append(turned([(f - .12, 0), (f - .12, .53), (f - .02, .53), (f, .50), (f, .20), (f - .035, .17), (f - .035, .10), (f + .055, .095), (f + .085, .055), (f + .09, 0)], (0, sg * BORE, 0), n=48))
    return join(out)


def guard():
    v = vol((X(8.6), X(15.0)), (-1.0, 1.0), (Z(8.0), Z(4.5)), .024)
    v.add(v.plate(spline(GUARD, 10), v.map(lambda x, z: .62 + 0 * x), r=.15, width=.50), r=.05)
    v.add(v.box((X(8.9), X(10.0)), (-.66, .66), (Z(5.25), Z(4.8)), r=.10), r=.12)
    v.add(v.box((X(13.7), X(14.8)), (-.86, .86), (Z(5.40), Z(4.95)), r=.10), r=.12)
    return v.mesh()


def trigger():
    v = vol((X(9.7), X(11.7)), (-.5, .5), (Z(7.3), Z(4.2)), .016)
    p = spline(TRIG, 12)
    v.add(v.plate(p, .26, r=.09, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.62, .48, .30])))
    return v.mesh()


# ================================================================ what swings
def barrel(sg):
    v = vol((BREECH - .1, MOUTH + .25), (sg * BORE - 2.35, sg * BORE + 2.35), (-2.35, 2.35), .034)
    y, z = v.Y - np.float32(sg * BORE), v.Z
    v.add(v.rodx(sg * BORE, 0, tube_r, BREECH, 99, .05))
    v.add(v.rodx(sg * BORE, 0, lambda x: tube_r(x) + .13, MOUTH - 1.5, 99, .10), r=.12)                     # a thick lip: SH2RA0 and PKS2H0 have walls you could stand on
    end = MOUTH + (.04 if sg > 0 else -.05) + .045 * z - .02 * y * sg                                        # by eye, with a hacksaw
    v.F = meet(v, v.F, (end - v.X).astype(np.float32), .06).astype(np.float32)
    v.cut(np.broadcast_to(.008 - sg * v.Y, v.F.shape))
    v.cut(v.rodx(sg * BORE, 0, lambda x: 1.115 + .26 * ss(X(20), X(37), x), 0, 99))
    v.cut(v.rodx(sg * BORE, 0, lambda x: CHAMBER - .02 * ss(9.6, 10.6, x), 0, 10.6))
    v.cut(v.rodx(sg * BORE, 0, 1.27, 0, BREECH + .19), r=.025)
    bell = np.hypot(y, z) - (1.375 + .42 * np.clip((v.X - end + .30) / .30, 0, 1))
    v.cut(meet(v, -bell, v.X - (end - .31)), r=.03)                                                         # and a round file run round inside: that is the bright edge
    a = math.radians(34) * sg                       # the peepholes, leaning out
    u, w = y * math.sin(a) + z * math.cos(a), y * math.cos(a) - z * math.sin(a)
    for x in (4.35, 6.0, 7.65):
        v.cut(np.broadcast_to(np.minimum(.42 + .5 * np.clip(u - 1.62, 0, .5) - np.hypot(v.X - x, w), u - .5), v.F.shape), r=.06)
    return v.mesh()


def lump():
    v = vol((BREECH - .1, HX + .3), (-3.2, 3.2), (HZ - 1.1, .75), .034)
    q = spline(P((13.86, 1.0), (17.6, 1.0), (18.2, 1.7), (18.2, 4.0), (13.86, 4.0)), 1, closed=True)
    v.add(meet(v, v.plate(q, 2.95, r=.26), v.X - BREECH, .04))
    v.add(meet(v, v.plate(P((13.97, 3.4), (15.5, 3.4), (15.5, 4.85), (15.2, 5.2), (14.4, 5.25), (13.97, 5.0)), .80, r=.08), 9 - v.X))
    v.cut(v.box((0, 4.72), (-2, 2), (Z(4.95), Z(4.6)), r=.03), r=.03)
    flat = v.side(P((14.6, 1.7), (17.3, 1.7), (17.7, 2.2), (17.7, 3.5), (14.6, 3.5)))
    v.cut(np.broadcast_to(np.minimum(np.abs(v.Y) - 2.88, flat[:, None, :]), v.F.shape), r=.03)
    for sg in (1, -1):
        v.cut(v.rodx(sg * BORE, 0, lambda x: tube_r(x) - .10, 0, 99))
    v.cut(v.rody(HX, HZ, KNUCKLE + .06, -9, 9))
    return v.mesh()


def forehalf(x):
    """How wide the forend is: fat at the cup, running to a blunt nose."""
    return 3.42 - 1.25 * ss(CUP1, WOOD1, x) ** 1.3


FORE = P((17.8, 1.9), (32.6, 1.9), (32.6, 2.7), (31.6, 3.7), (29.0, 4.55), (24.0, 5.25), (17.8, 5.5))


def fore_h(v, grow=0.0):
    long = P((8, -4), (32.6, -4), (32.6, 2.7), (31.6, 3.7), (29.0, 4.55), (24.0, 5.25), (17.8, 5.5), (8, 5.5))
    return egg(v.side(long) + grow, v.map(lambda x, z: forehalf(x) + grow), 1.9, 2.5, v.vox)


def forend():
    v = vol((CUP1 - .3, WOOD1 + .3), (-3.7, 3.7), (Z(5.8), Z(1.6)), .034)
    q = P((20, 1.9), (32.6, 1.9), (32.6, 2.7), (31.6, 3.7), (29.0, 4.55), (24.0, 5.25), (20, 5.45))
    v.add(meet(v, v.plate(v.side(q), fore_h(v), r=.14), v.X - CUP1 + .02))
    for sg in (1, -1):
        v.cut(v.rodx(sg * BORE, 0, lambda x: tube_r(x) + .02, X(10), X(40)))
        for a, b in zip(SPLIT, SPLIT[1:]):          # it split from the cup forward
            if sg > 0:
                v.cut(v.capsule((a[0], skin(v, *a, sg), a[1]), (b[0], skin(v, *b, sg), b[1]), .04))
    for i in range(3):                              # three broad flutes a side: where the fingers have ended up
        for sg in (1, -1):
            v.cut(v.capsule((CUP1 + 1.2, sg * (3.72 - .12 * i), Z(3.1 + .75 * i)), (X(28.2), sg * (2.95 - .20 * i), Z(2.95 + .62 * i)), .26), r=.10)
    return v.mesh()


SPLIT = [(CUP1 + .05, Z(3.35)), (CUP1 + 1.6, Z(3.12)), (CUP1 + 3.2, Z(3.22)), (CUP1 + 4.9, Z(2.9))]


def cup():
    """The black iron the wood sits in. Hollow behind, it rides on the round."""
    v = vol((X(17.9), CUP1 + .9), (-3.9, 3.9), (Z(6.0), Z(1.5)), .032)
    h = fore_h(v, .14)
    edge = CUP1 + .55 - .55 * np.clip(np.abs(v.Y) / 3.4, 0, 1) ** 2                                          # its lip is a curve, as PKS2D0's
    d = np.minimum(np.minimum(np.maximum(v.X - (HX + .05), np.minimum(v.X - (X(18.2) + .03), v.Z - (HZ + .75))), edge - v.X), np.minimum(v.Z - Z(5.62), Z(1.95) - v.Z))
    v.add(meet(v, h[:, None, :] - np.abs(v.Y), d, .10))
    v.add(meet(v, h[:, None, :] + .10 - np.abs(v.Y), np.minimum(np.minimum(.22 - np.abs(v.X - (edge - .26)), 9), np.minimum(v.Z - Z(5.68), Z(1.95) - v.Z)), .08), r=.06)
    v.cut(v.rody(HX, HZ, KNUCKLE + .06, -9, 9), r=.03)
    for sg in (1, -1):
        v.cut(v.rodx(sg * BORE, 0, lambda x: tube_r(x) + .01, 0, 99))
    v.cut(np.broadcast_to(np.minimum(v.X - CUP1 + .02, fore_h(v, .0)[:, None, :] - np.abs(v.Y)), v.F.shape))
    return v.mesh()


def rib():
    """Sunk between the barrels, lined across; and behind it the latch, three ridges for a thumb, which is part of the barrels and goes up with them."""
    v = vol((X(9.7), MOUTH - .05), (-1.1, 1.1), (.35, 2.5), .030)
    v.add(v.box((BREECH + .02, MOUTH - .35), (-.95, .95), (.4, 1.22), r=.05))
    a = np.abs(((v.X - 5) % .40) - .20)
    v.cut(np.broadcast_to(np.minimum(np.minimum(.06 - a, v.Z - 1.13), np.minimum(v.X - 5, MOUTH - 1.6 - v.X)), v.F.shape))
    for sg in (1, -1):
        v.cut(v.rodx(sg * BORE, 0, lambda x: tube_r(x) - .06, 0, 99))
    v.add(v.box((.2, 4.4), (-.55, .55), (1.08, 1.62), r=.05), r=.06)
    q = spline(P((13.0, .30), (11.6, .22), (10.6, .02), (10.05, -.12), (10.0, .25), (10.6, .52), (13.0, .62)), 6, closed=True)
    v.add(v.plate(q, v.map(lambda x, z: .55 + .32 * (1 - ss(X(10.4), X(11.4), x))), r=.09), r=.04)
    for i in range(3):
        x = X(10.32) + i * .46
        z = float(np.interp(x, [X(10.05), X(10.6), X(11.6)], [Z(-.12), Z(.02), Z(.22)]))
        v.cut(v.capsule((x, -2, z + .04), (x, 2, z + .04), .12), r=.03)
    return v.mesh()


def bead():
    x = MOUTH - 1.05
    return turned([(1.15, 0), (1.15, .30), (1.95, .27), (2.05, .20), (2.14, .24), (2.26, .24), (2.36, .16), (2.41, .07), (2.415, 0)], (x, 0, 0), 'z', 40)


def under_rib():
    v = vol((X(31.5), MOUTH - .8), (-1.0, 1.0), (-1.7, -.5), .030)
    v.add(v.box((X(31.6), MOUTH - 1.0), (-.80, .80), (-1.40, -.6), r=.10))
    for sg in (1, -1):
        v.cut(v.rodx(sg * BORE, 0, lambda x: tube_r(x) - .06, 0, 99))
    return v.mesh()


def band():
    """One iron band near the mouths, hammered shut."""
    x0, x1 = MOUTH - 3.7, MOUTH - 2.35
    v = vol((x0 - .1, x1 + .1), (-4.4, 4.4), (-2.75, 2.4), .028)
    o = np.maximum(R + .10 - np.hypot(np.abs(v.Y) - BORE, v.Z), np.minimum(BORE - np.abs(v.Y), np.minimum(1.30 - v.Z, v.Z + 1.80)))
    v.add(meet(v, o, np.minimum(v.X - x0, x1 - v.X), .07))
    v.add(v.box((x0 + .12, x1 - .12), (-.62, .62), (-2.5, -1.3), r=.10), r=.10)
    for sg in (1, -1):
        v.cut(v.rodx(sg * BORE, 0, lambda x: tube_r(x) - .02, 0, 99))
    v.cut(v.box((0, 99), (-.045, .045), (-9, -.9)))
    return v.mesh()


# ================================================================ small things
def screws():
    out = [B.both(B.screw(.32, 'slot', a), (X(p), -y, Z(q))) for p, q, a, y in ((10.35, 2.6, 30, 2.02), (12.45, 3.9, -35, 2.75))]
    out += [B.both(B.screw(.24, 'pin'), (X(10.85), -2.22, Z(4.1)))]
    line = P((6.0, 2.02), (8.4, 1.06))
    for (x, z), lean in zip(line, (26, 17)):
        a = B.at(B.at(B.screw(.27, 'slot', 0), (0, 0, 0), (-90, 0, 0)), (0, 0, 0), (0, -lean, 0))
        out.append(B.at(a, (x, 0, z + .15)))
    for p, q, y in ((1.35, 9.85, 1.93), (3.75, 10.25, 1.90)):                                              # through the cap, either side
        out.append(B.both(B.screw(.30, 'cross', 20 * p), (X(p), -y, Z(q))))
    return join(out)


def pivot():
    a = turned([(2.4, 0), (2.4, 1.02), (2.80, 1.02), (2.90, .92), (2.90, .60), (2.85, .56), (2.85, 0)], (HX, 0, HZ), 'y', 72)
    s = B.at(B.screw(.50, 'hex', 62), (HX, -2.88, HZ))
    return join([a, B.at(a, (2 * HX, 0, 0), (0, 0, 180)), s, B.at(s, mirror=True)])


def screws_up():
    x = MOUTH - 3.02
    out = [B.both(B.screw(.34, 'slot', 12), (x, -.65, -2.1))]
    out += [B.both(B.screw(.30, 'slot', a), (X(p), -2.88, Z(q))) for p, q, a in ((15.0, 3.05, 20), (17.2, 3.05, -50))]
    out += [B.at(B.screw(.50, 'slot', 24), (X(25.0), 0, Z(5.12)), (90, 0, 0))]
    return join(out)


# ================================================================ what it eats
HELD = (X(14) - 2.0, 1.25)                       # the pair in his fingers
SPIN = [[1, 0, 0], [0, math.cos(2.2), -math.sin(2.2)], [0, math.sin(2.2), math.cos(2.2)]]


def build():
    out = dict(stock=stock(), cap=cap(), ring=ring(), tang=tang(), action=action(), eyes=eyes(), face=face(), firing=firing(), guard=guard(), trigger=trigger(), barrell=barrel(1), barrelr=barrel(-1), lump=lump(), forend=forend(), cup=cup(), rib=rib(),
               bead=bead(), underrib=under_rib(), band=band(), screws=screws(), pivot=pivot(), screwsup=screws_up())
    out['hbrass1'], out['hred1'] = B.shell(SHELL_R, SHELL_L, 1.6, (HELD[0], HELD[1], 0))
    T = np.array(SPIN)
    for n in ('brass', 'red'):
        v, f, c = out['h%s1' % n]
        o = v - np.array((0, HELD[1], 0))
        out['h%s2' % n] = ((o @ T.T + (0, -HELD[1], 0)).astype(np.float32), f, c)
        for k, y in ((1, BORE), (2, -BORE)):
            out['m%s%d' % (n, k)] = (((o if k == 1 else o @ T.T) + (BREECH + .03 - HELD[0], y, 0)).astype(np.float32), f, c)
    return out


MADE = dict(stock=('walnut', 34000), cap=('blued', 14000), ring=('steel', 3000), tang=('blued', 3000), action=('blued', 36000), eyes=('steel', 3400), face=('ground', 6000), firing=('steel', 1200), guard=('blued', 7000), trigger=('steel', 3000),
            barrell=('blued', 34000), barrelr=('blued', 34000), lump=('blued', 12000), forend=('walnut', 26000), cup=('blued', 16000), rib=('blued', 16000), bead=('brass', 900), underrib=('blued', 900), band=('blued', 9000), screws=('steel', 11000),
            pivot=('steel', 3400), screwsup=('steel', 6000), hbrass1=('brass', 1600), hred1=('red_hull', 3400), hbrass2=('brass', 1600), hred2=('red_hull', 3400), mbrass1=('brass', 1600), mred1=('red_hull', 3400), mbrass2=('brass', 1600), mred2=('red_hull', 3400))

# ---- in the game
_x = MOUTH - 3.02
MOUNTS = dict(muzzle=((MOUTH + .02, 0, 0), 'charge'), top=((HX + 1.0, 0, 1.22), 'charge'), side=((_x, BORE + R + .10, 0), 'charge'), under=((_x, 0, -2.5), 'charge'), charm=((X(2.6) + .02, 0, Z(11.05) - 1.4), 'body'))


def _same(to_x, y, turn):
    M = np.array(SPIN) if turn else np.eye(3)
    return M.ravel().tolist(), (np.array((to_x, y, 0.0)) - M @ np.array((0, HELD[1], 0.0))).tolist()


SAME = {}
for _n in ('brass', 'red'):
    SAME['h%s2' % _n] = ['h%s1' % _n, *_same(0, -HELD[1], True)]
    SAME['m%s1' % _n] = ['h%s1' % _n, *_same(BREECH + .03 - HELD[0], BORE, False)]
    SAME['m%s2' % _n] = ['h%s1' % _n, *_same(BREECH + .03 - HELD[0], -BORE, True)]


def dim(part, p):
    """How much of the picture a place is worth."""
    r = np.hypot(np.abs(p[:, 1]) - BORE, p[:, 2])
    x = p[:, 0]
    if part in ('barrell', 'barrelr'):
        deep = np.where((x > 11) & (x < MOUTH - 6), .14, .55)
        hid = np.where((np.abs(p[:, 1]) < .75) & (np.abs(p[:, 2]) < 1.3) & (x > BREECH + .4) & (x < MOUTH - 1), .15, 1.0)
        wood = np.where((p[:, 2] < -1.3) & (x > CUP0) & (x < WOOD1), .15, 1.0)
        return np.where((r < 1.55) & (x < MOUTH - .4) & (x > BREECH + .3), deep, np.minimum(hid, wood))
    if part in ('forend', 'cup'):
        return np.where((r < 2.22) | ((np.abs(p[:, 1]) < 1.95) & (p[:, 2] > -1.7)), .15, 1.0)
    if part == 'lump':
        return np.where((r < 2.2) & (x > BREECH + .2) & (np.abs(p[:, 1]) < 2.8), .15, 1.0)
    if part == 'action':
        return np.where((x < X(11.0)) & (np.abs(p[:, 1]) < 1.4) & (p[:, 2] > Z(4.2)) & (p[:, 2] < Z(1.2)), .3, 1.0)
    if part == 'stock':
        return np.where(x > X(10.2), .2, 1.0)
    if part == 'rib':
        return np.where((p[:, 2] < 1.05) & (x > BREECH + .3), .2, 1.0)
    if part == 'band':
        return np.where(r < 1.95, .15, 1.0)
    return np.ones(len(p))


UP = ('barrell', 'barrelr', 'lump', 'cup', 'rib', 'bead', 'underrib', 'band', 'screwsup', 'forend')
LOADED = ('mbrass1', 'mred1', 'mbrass2', 'mred2')

if __name__ == '__main__':
    import time
    ROUGH = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    t = time.time()
    json.dump(dict(parts=MADE, pack='plain', sky='gun', same=SAME), open(os.path.join(HERE, 'weapon.json'), 'w'))
    save(os.path.join(HERE, 'parts.npz'), build())
    print('%.0f s' % (time.time() - t))
