"""Weapons of Saturn's Riot Gun, forged. "WoS is loud, punchy, tough" (his words, 2026-12-24 10:21): Doom's voice, a few steps to the left of Vanilla.

Traced from SHATA0 (58 x 12, its right side) and held to RGSWD0, RGSWF0, RGSWH0 (the shield, the bulb at the muzzle, the pump) and SHZMC0, ZMCKB0 (the sight, the black back).
1.6 cm a pixel, x = 0 at the trigger, z = 0 on the bore, y to its left.

    python weapon.py [coarse]        parts.npz, weapon.json.   coarse=2: twice as rough, for a look

What is its own and why:
  shield     the drawing's heat shield, holed all round: every shot lights the holes from inside.
  bulb       the round lump at the muzzle, 1.3 times the shield. It is a ram: its front is cut in teeth that have been put through doors.
  pump       fat, sixteen staves by nine rings, cut like brick. A black rubber bell behind it, as RGSWD0 has.
  spine      from the side the stock is brown wood, from behind the gun is black with a groove down it. Both are true: a black steel spine is let into the top of the wood and bolted through.
  strap      the wrist cracked from being swung. A steel strap is bolted round it, and that is where it is mended.
  gauge      one long slot down each side of the tube, the whole load behind it: eight brass heads, and the one in the chamber makes Saturn's nine."""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import Vol, join, save, spline, turned  # noqa: E402

S = 1.6
X = lambda p: (p - 19.6) * S
Z = lambda q: (2 - q) * S
P = lambda *a: [(X(p), Z(q)) for p, q in a]
ROUGH = 1.0
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
HW = 2.05                                       # half the receiver
TOP, REC0, REC1 = Z(.95), X(16.7), X(31.0)      # its top, back and front
TZ, TR, TI = -3.42, 1.50, 1.20                  # the tube: its axis, outside, inside
MUZZLE, TUBE_END = X(58), 55.2
PITCH, FIRST, N = 4.62, 17.45, 8                # a shell in the tube, where the first one's rim is, how many
SH0, SH1, SHR = REC1 + .35, 56.1, 2.06          # the shield, from where to where, and its outside
BULB0, BULBR = 55.6, 2.62
PUMP0, PUMPL = X(36.6), 18.6
RACK, BOLT_FACE = 8.2, 11.0
SHELL_R = 1.06
STRAP = (X(12.0), X(13.3))

STOCK = P((.9, 4.45), (4.5, 3.75), (9.6, 2.75), (12.4, 2.85), (14.4, 2.75), (16.2, 2.35), (17.9, 2.3), (17.9, 6.0), (16.9, 6.5), (15.7, 7.9), (14.8, 8.95), (13.7, 9.1), (12.5, 8.35), (11.4, 7.95), (7.0, 9.45), (3.0, 11.2))
PAD = P((-.35, 4.25), (1.02, 4.38), (1.55, 6.1), (2.2, 8.2), (3.1, 11.2), (2.3, 12.0), (1.15, 9.0), (.25, 6.4))
RECEIVER = P((16.7, 1.72), (17.8, 1.18), (19.2, .95), (31.0, .95), (31.0, 6.15), (17.2, 6.15), (16.7, 5.6))
GUARD = P((17.0, 5.95), (17.2, 7.2), (18.0, 8.35), (19.6, 8.7), (21.3, 8.4), (22.3, 7.25), (22.5, 5.95))
TRIG = P((18.55, 5.6), (18.2, 6.35), (18.1, 7.0), (18.3, 7.55), (18.65, 7.85))


def vol(x, y, z, vox):
    return Vol(x, y, z, vox * ROUGH)


def oval(d, half, soft, flat=0.0):
    t = 1 - np.clip(d / soft, 0, 1)
    return (half * (flat + (1 - flat) * np.sqrt(np.clip(1 - t ** 2.3, 0, 1)))).astype(np.float32)


def comb(x):
    """The top line of the stock."""
    q = np.array(STOCK[:7])
    return np.interp(x, q[:, 0], q[:, 1])


# ================================================================ the stock
def halfwood(x):
    return 1.42 + .36 * ss(X(12.5), X(3), x) + .16 * ss(X(15.5), X(17.5), x)


def stock():
    v = vol((X(.2), X(18.2)), (-2.05, 2.05), (Z(11.6), Z(1.4)), .034)
    d = v.side(spline(STOCK, 8, closed=True))
    v.add(v.plate(d, oval(d, v.map(lambda x, z: halfwood(x)), 2.0, .12), r=.12))
    # let in along the top for the spine, and round the wrist for the strap
    v.cut(np.broadcast_to(np.minimum(np.minimum(v.Z - (comb(v.x)[:, None, None].astype(np.float32) - .62), 1.02 - np.abs(v.Y)), np.minimum(v.X - X(1.0), X(18.5) - v.X)), v.F.shape), r=.02)
    v.cut(np.broadcast_to(np.minimum(np.minimum(v.X - STRAP[0] + .04, STRAP[1] + .04 - v.X), np.abs(v.Y) - 1.20), v.F.shape), r=.02)
    # the crack that the strap holds: forward and back of it, both sides
    for sg in (1, -1):
        for a, b in zip(CRACK, CRACK[1:]):
            on = [sg * float(halfwood(np.array(p[0]))) * .985 for p in (a, b)]
            v.cut(v.capsule((a[0], on[0], a[1]), (b[0], on[1], b[1]), .05))
    return v.mesh()


CRACK = [(X(9.4), Z(5.6)), (X(10.6), Z(5.2)), (X(11.5), Z(5.35)), (X(12.7), Z(4.7)), (X(14.0), Z(4.55)), (X(15.1), Z(3.9))]


def spine():
    """Black steel down the back of the wood, a groove in it to look along: ZMCKB0."""
    v = vol((X(.9), X(17.6)), (-1.2, 1.2), (Z(5.4), Z(1.0)), .028)
    c = comb(v.x)[:, None, None].astype(np.float32)
    dome = c + .20 - .10 * np.abs(v.Y) ** 2.2
    v.add(np.broadcast_to(v.meet(np.broadcast_to(np.minimum(dome - v.Z, v.Z - (c - .58)), v.F.shape), np.minimum(np.minimum(v.X - X(1.12), X(17.3) - v.X), 1.0 - np.abs(v.Y)), .10), v.F.shape))
    v.cut(np.broadcast_to(np.minimum(.24 - np.hypot(v.Y, v.Z - (c + .30)), X(16.2) - v.X), v.F.shape), r=.05)
    for x in (X(4.2), X(8.0), X(15.0)):             # the bolts' seats
        for y in (.62, -.62):
            v.cut(np.broadcast_to(np.minimum(.24 - np.hypot(v.X - x, v.Y - y), v.Z - (c + .02)), v.F.shape), r=.03)
    return v.mesh()


def spinebolts():
    out = []
    for x in (X(4.2), X(8.0), X(15.0)):
        for i, y in enumerate((.62, -.62)):
            out.append(B.at(B.screw(.205, 'hex', 17 * x + 40 * i), (x, y, float(comb(x)) + .09), (-90, 0, 0)))
    return join(out)


def strap():
    """Quarter inch steel, bent round the wrist hot, and two bolts right through."""
    a, b = STRAP
    v = vol((a - .15, b + .15), (-2.2, 2.2), (Z(8.6), Z(2.2)), .026)
    d = v.side(spline(STOCK, 8, closed=True))
    h = oval(d, v.map(lambda x, z: halfwood(x)), 2.0, .12)
    skin = np.broadcast_to(h[:, None, :] - np.abs(v.Y), v.F.shape)
    solid = np.minimum(skin, d[:, None, :])
    v.add(v.meet(np.broadcast_to(np.minimum(solid + .13, .30 - solid), v.F.shape), np.broadcast_to(np.minimum(np.minimum(v.X - a, b - v.X), (comb(v.x)[:, None, None].astype(np.float32) - .62) - v.Z), v.F.shape), .07))
    for z in (Z(4.6), Z(6.5)):
        v.cut(v.rody((a + b) / 2, z, .36, -3, -1.45)), v.cut(v.rody((a + b) / 2, z, .36, 1.45, 3))
    return v.mesh()


def strapbolts():
    x = sum(STRAP) / 2
    return join([B.both(B.screw(.42, 'hex', t), (x, -1.60, z)) for z, t in ((Z(4.6), 12), (Z(6.5), 41))])


def pad():
    v = vol((X(-.8), X(3.6)), (-2.15, 2.15), (Z(12.4), Z(4.0)), .030)
    d = v.side(spline(PAD, 8, closed=True))
    v.add(v.plate(d, oval(d, v.map(lambda x, z: 1.90 + 0 * z), .85, .70), r=.18))
    a, b = np.array(P((.45, 5.3))[0]), np.array(P((2.35, 10.9))[0])
    n = np.array([b[1] - a[1], a[0] - b[0]])
    n = n / np.linalg.norm(n)
    for i in range(9):                              # it is a tyre: chevrons across the back of it
        c = a + (b - a) * (i + .5) / 9
        back = c + n * .95 * (1 if n[0] < 0 else -1)
        for sg in (1, -1):
            v.cut(v.capsule((back[0], 0, back[1] - .35), (back[0] + .25, sg * 2.4, back[1] + .55), .17), r=.05)
    e = v.side(P((1.0, 4.2), (1.53, 6.1), (2.18, 8.2), (3.05, 11.4)), width=.06)
    v.cut(np.broadcast_to(np.minimum(e[:, None, :], np.abs(v.Y) - 1.2), v.F.shape))
    return v.mesh()


# ================================================================ the pump
def pumpr(t):
    """Its radius from the back (0) to the front (1): fat behind, as in RGSWF0."""
    return 3.02 - .34 * ss(.25, 1.0, t) - .10 * np.exp(-(t / .05) ** 2)


def pump():
    x0, L = PUMP0 + 1.9, PUMPL - 1.9                # (the bell is behind it)
    v = vol((x0 - .3, x0 + L + .3), (-3.2, 3.2), (TZ - 3.2, TZ + 3.2), .032)
    v.add(v.rodx(0, TZ, lambda x: pumpr((x - x0) / L), x0, x0 + L, .22))
    v.F = v.meet(v.F, np.broadcast_to(2.66 - np.abs(v.Y), v.F.shape), .7).astype(np.float32)
    n, a0, a1 = 9, .25, 2.1                         # nine courses, and a plain block in front
    step = (L - a0 - a1) / n
    t = v.X - x0 - a0
    r = np.hypot(v.Y, v.Z - TZ)
    R = np.minimum(pumpr((v.x - x0) / L)[:, None, None].astype(np.float32), 9)
    lim = np.minimum(R, 2.66 / np.maximum(np.abs(v.Y) / np.maximum(r, .01), 1e-3))          # (where its skin is, flats and all)
    f = np.abs((t / step + .5) % 1 - .5) * step
    band = np.minimum(t + .05, x0 + L - a1 + .05 - v.X)
    v.cut(np.broadcast_to(np.minimum(np.minimum(.17 - f, r - (lim - .34)), band + .15), v.F.shape), r=.09)              # between the courses, deep
    a = np.arctan2(v.Y, v.Z - TZ)
    k = np.floor(t / step)
    m = 26
    g = np.abs(((a / (2 * math.pi) * m + .5 * (k % 2)) + .5) % 1 - .5) * (2 * math.pi / m) * r
    v.cut(np.broadcast_to(np.minimum(np.minimum(.055 - g, r - (lim - .13)), band), v.F.shape), r=.05)                   # and the bricks in each, laid half over the last
    v.cut(v.rodx(0, 0, SHR + .10, x0 - 1, x0 + L + 1), r=.08)
    v.cut(v.rodx(0, TZ, TR + .05, x0 - 1, x0 + L + 1))
    for sg in (1, -1):                              # the gauge can be read through it
        c = np.clip(v.X, x0 + 2.0, x0 + L - 2.6)
        v.cut(np.broadcast_to(np.minimum(.52 + .25 * np.clip(sg * v.Y - 1.8, 0, 1) - np.hypot(v.X - c, v.Z - TZ), sg * v.Y - .8), v.F.shape), r=.10)
    return v.mesh()


def bell():
    """Black rubber, flared: it stops the hand, and it slaps the receiver."""
    x0 = PUMP0
    v = vol((x0 - .2, x0 + 2.2), (-3.5, 3.5), (TZ - 3.5, TZ + 3.5), .032)
    v.add(v.rodx(0, TZ, lambda x: 3.26 - .30 * ss(x0 + .5, x0 + 1.9, x), x0, x0 + 1.95, .30))
    v.F = v.meet(v.F, np.broadcast_to(2.92 - np.abs(v.Y), v.F.shape), .7).astype(np.float32)
    for x in (x0 + .72, x0 + 1.22):
        r = np.hypot(v.Y, v.Z - TZ)
        v.cut(np.broadcast_to(np.minimum(.09 - np.abs(v.X - x), np.maximum(r - 2.95, np.abs(v.Y) - 2.72)), v.F.shape), r=.04)
    v.cut(v.rodx(0, 0, SHR + .10, x0 - 1, x0 + 4), r=.08), v.cut(v.rodx(0, TZ, TR + .06, x0 - 1, x0 + 4), r=.05)
    return v.mesh()


def bars():
    out = []
    v = vol((X(29.6), PUMP0 + 2.6), (-2.0, 2.0), (TZ + .35, TZ + 1.2), .028)
    for sg in (1, -1):
        v.add(v.box((X(29.8), PUMP0 + 2.4), (min(sg * 1.56, sg * 1.78), max(sg * 1.56, sg * 1.78)), (TZ + .50, TZ + 1.02), r=.05))
    out.append(v.mesh())
    x = PUMP0 + PUMPL - .1
    v = vol((x - .1, x + .75), (-2.7, 2.7), (TZ - 2.7, TZ + 2.7), .028)                                     # the nut that holds the wood
    v.add(v.rodx(0, TZ, 2.32, x, x + .62, .12))
    for k in range(12):
        a = 2 * math.pi * k / 12
        v.cut(v.capsule((x - 1, 2.42 * math.sin(a), TZ + 2.42 * math.cos(a)), (x + 1, 2.42 * math.sin(a), TZ + 2.42 * math.cos(a)), .20), r=.03)
    v.cut(v.rodx(0, TZ, TR + .04, x - 1, x + 2)), v.cut(v.rodx(0, 0, SHR + .08, x - 1, x + 2))
    out.append(v.mesh())
    return join(out)


# ================================================================ steel
def receiver():
    v = vol((X(16.4), REC1 + .2), (-2.35, 2.35), (Z(6.6), Z(.3)), .026)
    d = v.side(RECEIVER)
    # a slab with its shoulders knocked off: flat sides, a broad bevel, a flat top
    v.add(v.plate(d, HW, r=.10))
    v.F = v.meet(v.F, np.broadcast_to((HW + TOP - .72 - np.abs(v.Y) - v.Z) / math.sqrt(2), v.F.shape), .05).astype(np.float32)
    v.F = v.meet(v.F, np.broadcast_to((HW - Z(6.15) - .55 - np.abs(v.Y) + v.Z) / math.sqrt(2), v.F.shape), .05).astype(np.float32)
    # armour: a plate stands proud on each side, cut away at the port
    face = v.side(P((17.9, 2.55), (19.4, 1.95), (30.1, 1.95), (30.55, 2.6), (30.55, 4.9), (29.9, 5.5), (18.5, 5.5), (17.9, 4.8)))
    v.add(v.plate(face, HW + .16, r=.10), r=.04)
    lip = v.box((3.55 - .42, 10.95 + .42), (-9, 9), (-1.08 - .42, 1.02 + .30), r=.42)
    lip = np.minimum(lip, -v.box((3.55 - .02, 10.95 + .02), (-9, 9), (-1.10, 1.04), r=.18))
    v.add(np.broadcast_to(np.minimum(np.minimum(lip, HW + .27 + v.Y), -v.Y), v.F.shape), r=.08)
    for sg in (1, -1):
        v.add(v.capsule((X(18.1), sg * (HW - .02), Z(5.78)), (X(30.4), sg * (HW - .02), Z(5.78)), .15), r=.06)
    for i in range(5):                              # five ribs pressed in it behind the port, leaning forward
        x = X(18.75) + i * .95
        for sg in (1, -1):
            v.cut(v.plate([(x - .35, Z(4.55)), (x + .35, Z(2.75))], .22, r=0, width=.34, y=sg * (HW + .20)), r=.05)
    # lines along the top, so that it does not shine in the eye
    a = np.abs(((v.Y + .11) % .22) - .11)
    v.cut(np.broadcast_to(np.minimum(np.minimum(.05 - a, v.Z - (TOP - .05)), np.minimum(np.minimum(v.X - X(24.3), X(30.4) - v.X), .95 - np.abs(v.Y))), v.F.shape))
    # hollow
    v.cut(v.rodx(0, 0, 1.33, -.45, BOLT_FACE + .15), r=.02)
    v.cut(v.box((-3.95, 3.0), (-1.30, -.45), (-1.0, -.18)))
    v.cut(v.rodx(0, 0, 1.13, BOLT_FACE, X(32)), r=.03)
    v.cut(v.box((3.55, 10.95), (-9, -.2), (-1.08, 1.02), r=.18), r=.09)                                    # the port
    v.cut(v.box((X(24.0), X(30.2)), (-1.26, 1.26), (Z(8), TZ + .2), r=.30), r=.10)                        # where shells go in
    v.cut(v.rodx(0, TZ, 1.27, 9.5, X(32)), r=.02)
    v.cut(v.box((X(17.95), X(19.05)), (-.27, .27), (Z(8), Z(4.9)), r=.05), r=.03)
    for sg in (1, -1):
        v.cut(v.box((X(26), X(32)), (min(sg * 1.48, sg * 1.86), max(sg * 1.48, sg * 1.86)), (TZ + .42, TZ + 1.10)))
    v.cut(v.box((X(16), X(18.4)), (-1.50, 1.50), (Z(5.95), Z(2.1)), r=.4), r=.02)
    return v.mesh()


def sight():
    """SHZMC0: a broad foot with a bright edge, two ears, a bright bar let into each."""
    x0, x1 = X(20.6), X(23.6)
    v = vol((x0 - .3, x1 + .3), (-2.0, 2.0), (TOP - .3, TOP + 2.2), .020)
    v.add(v.plate([(x0, TOP - .1), (x0 + .05, TOP + .34), (x1 - .5, TOP + .34), (x1, TOP - .1)], 1.62, r=.07))
    d = v.side([(x0 + .22, TOP + .2), (x0 + .22, TOP + 1.42), (x0 + .75, TOP + 1.62), (x0 + 1.55, TOP + 1.52), (x1 - .75, TOP + .2)])
    v.add(v.plate(d, 1.16, r=.09), r=.10)
    v.cut(v.box((x0 - 1, x1 + 1), (-.30, .30), (TOP + .80, 9), r=.05), r=.04)
    v.cut(v.box((x0 + .95, x1), (-.72, .72), (TOP + .62, 9), r=.08), r=.05)                                # hollow ahead of the notch: nothing to catch the light
    for sg in (1, -1):
        c = np.clip(v.Y, min(sg * .50, sg * .96), max(sg * .50, sg * .96))
        v.cut(np.broadcast_to(np.minimum(.115 - np.hypot(v.Y - c, v.Z - (TOP + 1.05)), x0 + .30 - v.X), v.F.shape))
    return v.mesh()


def sightbars():
    x0 = X(20.6)
    v = vol((x0 + .05, x0 + .40), (-1.15, 1.15), (TOP + .85, TOP + 1.25), .014)
    for sg in (1, -1):
        c = np.clip(v.Y, min(sg * .50, sg * .96), max(sg * .50, sg * .96))
        v.add(np.broadcast_to(v.meet(np.broadcast_to(.105 - np.hypot(v.Y - c, v.Z - (TOP + 1.05)), v.F.shape), np.broadcast_to(np.minimum(v.X - x0 - .19, x0 + .34 - v.X), v.F.shape), .03), v.F.shape))
    return v.mesh()


def guard():
    v = vol((X(16.3), X(23.4)), (-.9, .9), (Z(9.3), Z(5.5)), .022)
    v.add(v.plate(spline(GUARD, 10), .60, r=.13, width=.44), r=.05)
    v.add(v.box((X(16.95), X(23.7)), (-1.30, 1.30), (Z(6.37), Z(5.98)), r=.08), r=.10)
    v.cut(v.box((X(17.95), X(19.05)), (-.27, .27), (Z(7), Z(5)), r=.05), r=.03)
    return v.mesh()


def trigger():
    v = vol((X(17.4), X(19.4)), (-.5, .5), (Z(8.2), Z(5.2)), .016)
    p = spline(TRIG, 12)
    v.add(v.plate(p, .26, r=.09, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [.62, .42, .26])))
    return v.mesh()


def barrel():
    v = vol((REC1 - .5, MUZZLE + .1), (-1.7, 1.7), (-1.7, 1.7), .032)
    v.add(v.rodx(0, 0, 1.46, REC1 - .2, MUZZLE - .25, .08))
    v.cut(v.rodx(0, 0, 1.06, X(30), MUZZLE + 1), r=.06)
    return v.mesh()


VENTS = [(k, i) for k in range(-2, 3) for i in range(8)]


def ventat(k, i):
    """The middle of a hole: along x, and round from the top in radians. Every other row is half a step on."""
    n = 8 if k % 2 == 0 else 7
    if i >= n:
        return None
    p = (BULB0 - .7 - SH0 - 2.4) / 7.0
    return SH0 + 2.2 + p * (i + (.5 if k % 2 else 0)), math.radians(39 * k)


def shield():
    """Rolled plate over the top two thirds of the barrel. Five rows of holes, longer round the gun than along it."""
    v = vol((SH0 - .3, SH1 + .3), (-2.4, 2.4), (-1.5, 2.4), .030)
    r = np.hypot(v.Y, v.Z)
    a = np.arctan2(v.Y, v.Z)
    lim = math.radians(117)
    v.add(v.meet(np.broadcast_to(np.minimum(SHR - r, r - (SHR - .20)), v.F.shape), np.broadcast_to(np.minimum(np.minimum(v.X - SH0, SH1 - v.X), (lim - np.abs(a)) * SHR), v.F.shape), .04))
    for x in (SH0 + .55, SH1 - 1.15):               # rolled beads where the bands sit
        v.add(np.broadcast_to(np.minimum(np.minimum(SHR + .10 - np.sqrt((v.X - x) ** 2 * .35) - r, r - (SHR - .15)), np.minimum(.42 - np.abs(v.X - x), (lim - np.abs(a)) * SHR)), v.F.shape), r=.05)
    for q in VENTS:
        c = ventat(*q)
        if c is None or 50.2 < c[0] < 53.4:
            continue
        s = np.abs((a - c[1] + math.pi) % (2 * math.pi) - math.pi) * SHR
        v.cut(np.broadcast_to(np.minimum(.50 - np.hypot(v.X - c[0], np.maximum(s - .22, 0)), r - 1.6), v.F.shape), r=.07)
    return v.mesh()


def bands():
    """Two bands hold the shield on, a hex bolt each side."""
    out = []
    for x in (REC1 + .06,):
        v = vol((x - .1, x + .95), (-2.6, 2.6), (-2.6, 2.6), .028)
        r = np.hypot(v.Y, v.Z)
        v.add(v.rodx(0, 0, SHR + .22, x, x + .80, .10))
        v.cut(v.rodx(0, 0, SHR + .01, x + .30, x + 9)), v.cut(v.rodx(0, 0, 1.47, x - 1, x + 9)), v.cut(v.rodx(0, TZ, TR + .02, x - 1, x + 9))
        for sg in (1, -1):
            v.cut(np.broadcast_to(np.minimum(np.minimum(v.X - x + .2, x + 9 - v.X), .06 - np.abs(np.arctan2(sg * v.Y, v.Z) - math.radians(62)) * r), v.F.shape))
        out.append(v.mesh())
    # the yoke between barrel and tube, ahead of the pump
    x0, x1 = 50.9, 52.7
    v = vol((x0 - .2, x1 + .2), (-2.6, 2.6), (TZ - 2.1, 2.6), .028)
    o = np.maximum(SHR + .24 - np.hypot(v.Y, v.Z), TR + .30 - np.hypot(v.Y, v.Z - TZ))
    o = np.maximum(o, np.minimum(1.35 - np.abs(v.Y), np.minimum(v.Z - TZ, -v.Z)))
    v.add(v.meet(np.broadcast_to(o, v.F.shape), np.broadcast_to(np.minimum(v.X - x0, x1 - v.X), v.F.shape), .12))
    v.add(v.rody((x0 + x1) / 2, TZ / 2 - .02, .62, -1.72, 1.72, .07), r=.10)
    v.cut(v.rodx(0, 0, SHR + .01, x0 - 1, x1 + 1)), v.cut(v.rodx(0, TZ, TR + .01, x0 - 1, x1 + 1))
    out.append(v.mesh())
    return join(out)


def bulb():
    """The lump at the muzzle. Round in the drawing and round here; the teeth are in its face, where you see them last."""
    L = MUZZLE - BULB0
    v = vol((BULB0 - .2, MUZZLE + .6), (-2.9, 2.9), (-2.9, 2.9), .030)
    prof = lambda x: BULBR * np.sqrt(np.clip(1 - np.abs((x - (BULB0 + L * .50)) / (L * .74)) ** 2.6, 0, 1))
    v.add(v.rodx(0, 0, prof, BULB0, MUZZLE + .35, .22))
    r = np.hypot(v.Y, v.Z)
    for x in (BULB0 + 1.02, MUZZLE - 1.45):         # two lines turned in it
        v.cut(np.broadcast_to(np.minimum(.075 - np.abs(v.X - x), r - (prof(v.x)[:, None, None].astype(np.float32) - .12)), v.F.shape), r=.03)
    for k in range(8):                              # ports, blowing outward and back
        a = math.radians(45 * k + 22.5)
        c = np.array([math.sin(a), math.cos(a)])
        m = (BULB0 + 1.02 + MUZZLE - 1.45) / 2
        v.cut(v.capsule((m + .35, *(c * 1.3)), (m - .40, *(c * 3.2)), .40), r=.10)
    v.cut(v.rodx(0, 0, SHR + .02, BULB0 - 1, SH1 + .02)) if SH1 > BULB0 else None
    v.cut(v.rodx(0, 0, 1.47, BULB0 - 1, MUZZLE - .25))
    v.cut(v.rodx(0, 0, lambda x: 1.10 + .55 * ss(MUZZLE - .55, MUZZLE + .3, x), MUZZLE - .9, MUZZLE + 2), r=.05)
    for k in range(8):                              # the teeth
        a = math.radians(45 * k)
        s = v.Y * math.cos(a) - v.Z * math.sin(a)
        u = v.Y * math.sin(a) + v.Z * math.cos(a)
        v.cut(np.broadcast_to(np.minimum(np.minimum((v.X - (MUZZLE - .42)) * .8 - np.abs(s) * .6 + .18, u), .9 - np.abs(s)), v.F.shape), r=.05)
    return v.mesh()


def bead():
    x = SH1 - 1.15
    return turned([(SHR - .05, 0), (SHR - .05, .34), (SHR + .16, .32), (SHR + .24, .20), (SHR + .38, .21), (SHR + .50, .18), (SHR + .58, .09), (SHR + .60, 0)], (x, 0, 0), 'z', 40)


def tube():
    v = vol((REC1 - .3, TUBE_END + 2.7), (-2.0, 2.0), (TZ - 2.0, TZ + 1.75), .030)
    v.add(v.rodx(0, TZ, TR, REC1 - .2, TUBE_END + .4, .03))
    v.add(v.rodx(0, TZ, lambda x: 1.72 - .42 * ss(TUBE_END + 1.1, TUBE_END + 2.2, x), TUBE_END, TUBE_END + 2.15, .18))
    for k in range(6):                              # a cap that a big spanner fits
        a = math.pi / 3 * k + math.pi / 6
        u = v.Y * math.sin(a) + (v.Z - TZ) * math.cos(a)
        v.cut(np.broadcast_to(np.minimum(u - 1.56, np.minimum(v.X - TUBE_END - .45, TUBE_END + 9 - v.X)), v.F.shape), r=.05)
    v.cut(v.rodx(0, TZ, TI, X(30), TUBE_END + 1.7))
    v.cut(v.rodx(0, TZ, .40, TUBE_END + 1.6, TUBE_END + 3), r=.05)
    a, b = FIRST + 1.6, FIRST + PITCH * N + 1.0
    for sg in (1, -1):                              # the gauge: one long slot, with a bridge at every other shell so that it stays a tube
        for k in range(0, N, 2):
            p, q = max(a, FIRST + PITCH * k + .25), min(b, FIRST + PITCH * (k + 2) - .35)
            c = np.clip(v.X, p + .42, q - .42)
            v.cut(np.broadcast_to(np.minimum(.42 - np.hypot(v.X - c, v.Z - TZ), sg * v.Y), v.F.shape), r=.05)
    return v.mesh()


def bolt():
    f = BOLT_FACE
    v = vol((2.9, f + .25), (-1.5, 1.5), (-1.5, 1.5), .022)
    v.add(v.rodx(0, 0, 1.27, 5.2, f, .06))
    for i in range(6):                              # cut across like a saw's teeth: it is thrown as a hammer is
        v.cut(v.box((5.7 + i * .55, 5.93 + i * .55), (-3, -1.02), (-.95, .95)), r=.03)
    v.cut(v.rodx(0, 0, 1.10, f - .10, f + 1))
    hook = v.box((f - 1.9, f + .16), (-1.36, -1.02), (-.30, .30), r=.05)
    v.cut(v.box((f - 2.0, f + .5), (-3, -1.0), (-.37, .37)))
    v.add(hook)
    return v.mesh()


def lifter():
    v = vol((X(23.7), X(30.4)), (-1.25, 1.25), (TZ - 2.7, TZ + .2), .026)
    t = v.X - X(24.0)
    top = TZ - 1.42 - .055 * t
    v.add(np.broadcast_to(np.minimum(np.minimum(top - v.Z, v.Z - (top - .26)), np.minimum(np.minimum(v.X - X(24.0), X(29.7) - v.X), 1.08 - np.abs(v.Y))), v.F.shape))
    v.cut(v.capsule((X(24.8), 0, TZ - 3.0), (X(29.9), 0, TZ - 3.3), 1.36), r=.05)
    v.cut(v.capsule((X(28.8), 0, TZ - 3.2), (X(30.6), 0, TZ - .8), .34), r=.04)
    return v.mesh()


def screws():
    F = HW + .15
    out = [B.both(B.screw(.40, 'hex', a), (X(p), -F, Z(q))) for p, q, a in ((18.55, 4.95, 25), (29.75, 2.55, -10), (29.75, 4.9, 33))]
    out += [B.both(B.screw(.24, 'pin'), (X(p), -F, Z(q))) for p, q in ((22.4, 4.9), (24.2, 4.9))]
    out += [B.both(B.screw(.48, 'hex', 8), (51.8, -1.76, TZ / 2 - .02))]
    return join(out)


# ================================================================ what it eats
def shell_at(x, z, long, spent=False, r=SHELL_R):
    brass, hull = B.shell(r, long, 1.55, (x, 0, z))
    if spent:                                       # its mouth has opened: a thin wall, frayed into six, black inside
        p = [(1.5, r * .965)] + [(a, r * (.965 - .02 * (i % 2))) for i, a in enumerate(np.arange(1.7, long - 1.0, .2))]
        hull = turned(p + [(long - .8, r * .97), (long - .1, r * 1.03), (long, r * 1.0), (long - .1, r * .90), (long - 1.0, r * .84), (2.2, r * .82), (2.2, 0)], (x, 0, z), n=72)
        v, f, c = hull
        a = np.arctan2(v[:, 1], v[:, 2] - z)
        t = np.clip((v[:, 0] - (x + long - 1.1)) / 1.1, 0, 1)
        k = 1 + .10 * t * np.abs(np.sin(3 * a))
        v = v.copy()
        v[:, 1] *= k
        v[:, 2] = z + (v[:, 2] - z) * k
        v[:, 0] -= t * .32 * (1 - np.abs(np.sin(3 * a))) ** 3
        hull = (v.astype(np.float32), f, c)
    return brass, hull


def follower():
    x = FIRST + PITCH * N + .06
    return turned([(x, 0), (x, .95), (x + .10, 1.08), (x + 1.15, 1.08), (x + 1.25, .98), (x + 1.25, .80), (x + .4, .78), (x + .4, 0)], (0, 0, TZ), n=56)


HELD_TOP, HELD_D = np.array([X(28.6), 0, Z(5.5)]), np.array([.88, 0, .475])
HELD_R = np.array([[HELD_D[0], 0, -HELD_D[2]], [0, 1, 0], [HELD_D[2], 0, HELD_D[0]]])


def build():
    out = dict(stock=stock(), spine=spine(), spinebolts=spinebolts(), strap=strap(), strapbolts=strapbolts(), pad=pad(), pump=pump(), bell=bell(), bars=bars(), receiver=receiver(), sight=sight(), sightbars=sightbars(),
               guard=guard(), trigger=trigger(), barrel=barrel(), shield=shield(), bands=bands(), bulb=bulb(), bead=bead(), tube=tube(), bolt=bolt(), lifter=lifter(), screws=screws(), follower=follower())
    out['spring'] = B.at(B.spring(.98, .085, 26, 1.0, 18, 8), (0, 0, TZ))                                   # 1 cm long: the kit draws it out to the cap
    for k in range(N):
        out['brass%d' % (k + 1)], out['red%d' % (k + 1)] = shell_at(FIRST + PITCH * k, TZ, PITCH - .06)
    out['sbrass'], out['shull'] = shell_at(BOLT_FACE - .06, 0, 6.9, True)
    out['mbrass'], out['mred'] = shell_at(8.6, TZ, 7.0)
    for n, (v, f, c) in zip(('hbrass', 'hred'), shell_at(0, 0, 7.0)):
        out[n] = ((v @ HELD_R.T + HELD_TOP - HELD_D * 7).astype(np.float32), f, c)
    return out


_K = range(1, N + 1)
MADE = dict(stock=('walnut', 22000), spine=('blued', 9000), spinebolts=('steel', 2600), strap=('steel', 7000), strapbolts=('steel', 2400), pad=('ebonite', 9000), pump=('walnut', 38000), bell=('ebonite', 9000), bars=('steel', 7000),
            receiver=('blued', 46000), sight=('blued', 8000), sightbars=('steel', 900), guard=('blued', 7000), trigger=('steel', 3000), barrel=('steel', 6000), shield=('blued', 38000), bands=('blued', 13000), bulb=('blued', 20000),
            bead=('brass', 700), tube=('blued', 24000), bolt=('steel', 11000), lifter=('steel', 4000), screws=('steel', 7000), follower=('steel', 700), spring=('steel', 5000), sbrass=('brass', 1400), shull=('red_hull', 4200),
            hbrass=('brass', 1400), hred=('red_hull', 2600), mbrass=('brass', 500), mred=('red_hull', 700), **{'brass%d' % k: ('brass', 900) for k in _K}, **{'red%d' % k: ('red_hull', 1100) for k in _K})

# ---- in the game
MOUNTS = dict(muzzle=(MUZZLE + .3, 0, 0), top=(X(27.0), 0, TOP), side=(51.8, 1.72, TZ / 2), under=(51.8, 0, TZ - TR - .30), stock=(X(1.0), 0, Z(8.0)), magazine=(TUBE_END + 2.15, 0, TZ), charm=(X(17.6), HW, Z(2.3)))
_I = [1, 0, 0, 0, 1, 0, 0, 0, 1]
SAME = {'%s%d' % (k, n): ['%s1' % k, _I, [PITCH * (n - 1), 0, 0]] for k in ('brass', 'red') for n in range(2, N + 1)}
SAME.update({m: [h, HELD_R.T.ravel().tolist(), (np.array([8.6, 0, TZ]) - HELD_R.T @ (HELD_TOP - HELD_D * 7)).tolist()] for m, h in (('mbrass', 'hbrass'), ('mred', 'hred'))})


def dim(part, p):
    """How much of the picture a place is worth."""
    r = np.hypot(p[:, 1], p[:, 2])
    t = np.hypot(p[:, 1], p[:, 2] - TZ)
    if part == 'barrel':
        return np.where(r < 1.2, np.where(p[:, 0] < MUZZLE - 3, .12, .5), .42)
    if part == 'shield':
        return np.where(r < SHR - .12, .30, 1.0)
    if part == 'tube':
        return np.where(t < 1.30, .30, 1.0)
    if part == 'bulb':
        return np.where((r < 1.55) & (p[:, 0] < MUZZLE - .6), .25, 1.0)
    if part == 'receiver':
        return np.where((np.abs(p[:, 1]) < 1.55) & (p[:, 2] < 1.45) & (p[:, 2] > -6.2) & (p[:, 0] > -3.6) & (p[:, 0] < 17.8), .35, 1.0)
    if part == 'stock':
        return np.where((p[:, 0] > X(17.05)) | ((np.abs(p[:, 1]) < .98) & (p[:, 2] > comb(p[:, 0]) - .75) & (p[:, 0] > X(1.1))), .25, 1.0)
    if part in ('lifter', 'spring', 'bars'):
        return np.full(len(p), .5)
    if part in ('pump', 'bell'):
        return np.where((t < 1.62) | (r < SHR + .16), .30, 1.0)
    if part in ('shull', 'follower'):
        return np.full(len(p), .7)
    return np.ones(len(p))


SHELLS = [('brass%d' % k, 'red%d' % k) for k in _K]      # from the receiver out: the last one in is the first

if __name__ == '__main__':
    import time
    ROUGH = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    t = time.time()
    json.dump(dict(parts=MADE, pack='plain', sky='gun', same=SAME), open(os.path.join(HERE, 'weapon.json'), 'w'))
    save(os.path.join(HERE, 'parts.npz'), build())
    print('%.0f s' % (time.time() - t))
