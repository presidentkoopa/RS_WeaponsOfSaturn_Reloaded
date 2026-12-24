"""Shapes every new gun of this set is cut with (taken out of mp40/make.py as they are). ROUGH[0]: how coarse, one switch for the gun and for these."""
import math

import numpy as np

from forge2.forged.kit.solids import Vol

ROUGH = [1.0]
both = (1, -1)
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))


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


def plug(v, J, J_):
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


def holes(v, P, r, y0=-9, y1=9, lip=.05):
    """Round holes from side to side: P, (x, z) each."""
    for x, z in P:
        v.cut(v.rody(x, z, r, y0, y1), lip)


def rounded(v, hw, z0, z1, r, y=0.0):
    """A long box's cross-section with round corners, as a field: how far inside."""
    q0, q1 = np.abs(v.Y - np.float32(y)) - np.float32(1) * hw + r, np.abs(v.Z - np.float32((z0 + z1) / 2)) - np.float32((z1 - z0) / 2) + r
    return full(v, r - np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) - np.minimum(np.maximum(q0, q1), 0))


def facets(v, D, k=12.0):
    """How far inside a body cut from flat faces, its edges just broken. D: (how far out, ny, nz) each, a number or one for every x."""
    s = 0
    for d, ny, nz in D:
        d = np.asarray(d, np.float32)
        d = d[:, None, None] if d.ndim else np.float32(d)
        s = s + np.exp(np.clip(-k * (d - v.Y * np.float32(ny) - v.Z * np.float32(nz)), -60, 25))
    return full(v, -np.log(s) / k)


def octagon(hw, z0, z1, c, c1=None):
    """The faces of a box with its corners taken off by c (c1: the lower ones)."""
    q, c1 = math.sqrt(.5), c if c1 is None else c1
    return [(hw, 1, 0), (hw, -1, 0), (z1, 0, 1), (-z0, 0, -1)] + [((hw + z1 - c) * q, s * q, q) for s in both] + [((hw - z0 - c1) * q, s * q, -q) for s in both]
