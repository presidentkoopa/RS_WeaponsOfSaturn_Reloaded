"""The ammo counter's place, cut into the metal of a gun before it is baked (his words, 2026-12-24 15:25: "wait isn't there an ammo on gun counter", "that shoiuld be in the skill"; the skill, "Fitting the ammo display").

In a gun's make.py:
  COUNTER = dict(look='Number in the Gun', at=(x, y, z), size=<cm high>, why='...', face=((x0, z0), (x1, z1), wide))      a sloped flat that looks back at the eye: its low end behind, its high end ahead
  COUNTER = dict(look='Side Counter', at=..., size=..., why=..., side=(x, z, wide, high), out=<y of the pad>)               a window in its left side
  COUNTER = dict(look='Number on a Line', at=..., size=..., why=..., port=radius)                                            the socket the line of light comes out of
and in the body: cut(v, COUNTER) on the part it is in, and a part of its own, dial(COUNTER): black glass. Nothing glows in it: the light is the game's (forge2/ammo.py), so there is no lit tile behind a figure.
figures(COUNTER, 'text') is the number on it, for the pictures."""
import math
import os

import numpy as np

from forge2.forged.kit import bin as B
from forge2.forged.kit.solids import Vol, join, turned

HERE = os.path.dirname(os.path.abspath(__file__))
full = lambda v, a: np.broadcast_to(np.asarray(a, np.float32), v.F.shape)


def frame(C):
    """(its middle, along what is read, up the figures, out of the glass, half as wide, half as high)."""
    if 'face' in C:
        (x0, z0), (x1, z1), w = C['face']
        L = math.hypot(x1 - x0, z1 - z0)
        b = np.array((x1 - x0, 0, z1 - z0)) / L
        a = np.array((0, -1.0, 0))
        return np.array(((x0 + x1) / 2, 0, (z0 + z1) / 2)), a, b, np.cross(a, b), w / 2, L / 2
    if 'side' in C:
        x, z, w, h = C['side']
        return np.array((x, C['out'], z)), np.array((-1.0, 0, 0)), np.array((0, 0, 1.0)), np.array((0, 1.0, 0)), w / 2, h / 2
    return np.array(C['at'], float), np.array((-1.0, 0, 0)), np.array((0, 0, 1.0)), np.array((0, 1.0, 0)), C['port'], C['port']


def where(v, C):
    c, a, b, n, hw, hh = frame(C)
    g = lambda q: (v.X - np.float32(c[0])) * np.float32(q[0]) + (v.Y - np.float32(c[1])) * np.float32(q[1]) + (v.Z - np.float32(c[2])) * np.float32(q[2])
    return g(a), g(b), g(n), hw, hh


def pane(p, q, hw, hh, r):
    """How far inside a rectangle with round corners."""
    x, y = np.abs(p) - np.float32(hw - r), np.abs(q) - np.float32(hh - r)
    return np.float32(r) - np.hypot(np.maximum(x, 0), np.maximum(y, 0)) - np.minimum(np.maximum(x, y), 0)


def cut(v, C, rim=.20, up=.13, sunk=.14, deep=.9, solid=True):
    """A raised rim round it, and the glass's bed inside that. solid: fill in under it first, where the metal falls away."""
    p, q, t, hw, hh = where(v, C)
    if 'port' in C:
        r = np.hypot(p, q)
        v.add(v.meet(full(v, np.float32(hw + rim * .7) - r), full(v, np.minimum(t + .3, up * .8 - t)), .05), .04)
        v.cut(v.meet(full(v, np.float32(hw) - r), full(v, t + sunk + .10)), .04)
        for k in range(4):
            a = math.radians(45 + 90 * k)
            v.cut(full(v, np.minimum(.045 - np.hypot(p - np.float32((hw + rim * .36) * math.cos(a)), q - np.float32((hw + rim * .36) * math.sin(a))), t - np.float32(up * .8 - .05))))
        return
    if solid:
        v.add(v.meet(full(v, pane(p, q, hw + rim, hh + rim, .22)), full(v, np.minimum(t + deep, up - t)), .07), .05)
    v.cut(v.meet(full(v, pane(p, q, hw, hh, .12)), full(v, t + sunk)), .045)


def dial(C, rough=1.0, sunk=.14):
    """Black glass, a hair below the rim; on the side ones two small feet of brass."""
    c, a, b, n, hw, hh = frame(C)
    vox = max(.014, min(hw, hh) / 44) * rough
    if 'port' in C:
        v = Vol((-hw - .05, hw + .05), (-hw - .05, hw + .05), (-sunk - .30, .06), vox)
        r = np.hypot(v.X, v.Y)
        v.add(v.meet(full(v, np.float32(hw - .008) - r), full(v, np.minimum(v.Z + sunk + .25, -.05 - .55 * r * r - v.Z)), .03))
    else:
        v = Vol((-hw - .05, hw + .05), (-hh - .05, hh + .05), (-sunk - .30, .06), vox)
        v.add(v.meet(full(v, pane(v.X, v.Y, hw - .008, hh - .008, .11)), full(v, np.minimum(v.Z + sunk + .22, -.07 - v.Z)), .03))
    p, f, e = v.mesh()
    P = c + p[:, :1] * a + p[:, 1:2] * b + p[:, 2:3] * n
    return P.astype(np.float32), f, e


def rivets(C, rim=.20, r=.075):
    """Four in the rim's corners."""
    c, a, b, n, hw, hh = frame(C)
    out = []
    for s in (1, -1):
        for t in (1, -1):
            q = turned([(-.05, 0), (-.05, r), (.02, r), (.05, r * .6), (.06, 0)], (0, 0, 0), 'x', 18)
            P = c + a * s * (hw + rim * .48) + b * t * (hh + rim * .48) + n * .12
            v = q[0]
            out.append(((P + v[:, :1] * n + v[:, 1:2] * a + v[:, 2:3] * b).astype(np.float32), q[1], q[2]))
    return join(out)


def figures(C, text, font=0):
    """The number as the game draws it: flat shapes of light, on the glass, or on its line out to the left."""
    D = np.load(os.path.join(HERE, '..', '..', '..', 'forge2', 'kit', 'ammo.npz'))
    c, a, b, n, hw, hh = frame(C)
    h, V, F, o = C['size'], [], [], 0
    step = [float(D['%d_%s_w' % (font, k)]) * h * 1.12 for k in text]
    if 'port' in C:
        a, b = np.array((.042, -.999, 0)), np.array((.295, .012, .955))
        n = np.cross(a, b)
        n = n if n[0] < 0 else -n
        foot = np.array(C['at'], float) + (0, .1, 0)
        c = foot + (0, 1.1 + sum(step) / 2 + .25, 1.05)
        for p0, p1 in ((foot, foot + (.1, .75, .45)), (foot + (.1, .75, .45), c - a * sum(step) * -.62 - b * h * .72), (c + a * sum(step) * .62 - b * h * .72, c - a * sum(step) * .62 - b * h * .72)):
            d = (p1 - p0) / np.linalg.norm(p1 - p0)
            w = np.cross(d, n) / max(np.linalg.norm(np.cross(d, n)), 1e-6) * .022
            V.append(np.array([p0 - w, p1 - w, p1 + w, p0 + w])), F.append(np.array([(0, 1, 2), (0, 2, 3)]) + o)
            o += 4
    x = -sum(step) / 2
    for k, w in zip(text, step):
        g, t = D['%d_%s_v' % (font, k)], D['%d_%s_t' % (font, k)]
        V.append(c + a * ((g[:, :1] - float(D['%d_%s_w' % (font, k)]) / 2) * h + x + w / 2) + b * ((g[:, 1:2] - .5) * h) + n * .03), F.append(t + o)
        x, o = x + w, o + len(g)
    return np.vstack(V).astype(np.float32), np.vstack(F).astype(np.int64)
