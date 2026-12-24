"""What both pistols of the set can have on them. Everything is in the gun's own space, as it is held, cm: P says where things are on that pistol.

  P = dict(J=(x of the thread's end), BORE=, FACE=(x of the slide's front), TOP=(z of the slide's top), REAR=(x of the back sight's slot), EYE=(z the sights look along), BLOCK=(half as wide, its top, its foot: the compensator goes on where the slide leaves off))"""
import math

import numpy as np

from forge2.forged.kit import bin as B
from forge2.forged.kit.solids import Vol, join, spline, turned
from joints import PISTOL as J_

both = (1, -1)
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
ROUGH = [1.0]


def in_cm(v, K, do, *a):
    """The passed pistols are made at life size and grown by K at the end: this grows a volume, does one thing to it that is said in the gun's own cm, and puts it back."""
    keep = v.x, v.y, v.z, v.X, v.Y, v.Z, v.F, v.vox
    v.x, v.y, v.z, v.X, v.Y, v.Z, v.F, v.vox = (q * np.float32(K) if i != 7 else q * K for i, q in enumerate(keep))
    do(v, *a)
    f = v.F / np.float32(K)
    v.x, v.y, v.z, v.X, v.Y, v.Z, _, v.vox = keep
    v.F = f.astype(np.float32)


def vol(x, y, z, v=.018):
    return Vol(x, y, z, v * ROUGH[0])


def full(v, a):
    return np.broadcast_to(np.asarray(a, np.float32), v.F.shape)


def thread(v, J):
    """Done to the pistol's own barrel: cut off at J, and its end threaded."""
    r = np.hypot(v.Y, v.Z)
    v.F = v.meet(v.F, full(v, np.float32(J) - v.X), .04).astype(np.float32)
    v.cut(full(v, np.minimum(r - np.float32(J_['THREAD']), v.X - np.float32(J - J_['THREAD_L']))), .02)
    for k in np.arange(.12, J_['THREAD_L'] - .06, .15):
        v.cut(full(v, np.minimum(.035 - np.abs(v.X - np.float32(J - k)), r - np.float32(J_['THREAD'] - .05))))


def slot(v, P):
    """Done to the slide: the slot the back sight stands in, let in a little deeper at its edges."""
    x, z = P['REAR'], P['TOP']
    v.cut(v.box((x - J_['SLOT'], x + J_['SLOT']), (-9, 9), (z - J_['DEEP'], 9)), .02)
    v.cut(v.box((x - J_['SLOT'] - .07, x + J_['SLOT'] + .07), (-9, 9), (z - J_['DEEP'], z - J_['DEEP'] + .08)))


def tail(v, P, half=.84):
    """And the foot that slides into it."""
    x, z = P['REAR'], P['TOP']
    v.add(v.box((x - J_['SLOT'] + .012, x + J_['SLOT'] - .012), (-half, half), (z - J_['DEEP'] + .01, z + .06)))
    v.add(v.box((x - J_['SLOT'] - .055, x + J_['SLOT'] + .055), (-half, half), (z - J_['DEEP'] + .012, z - J_['DEEP'] + .068)))


def nosepiece(v, P, end, crown=True):
    """The start of anything that screws on: outside the barrel's own width, inside the thread's; and the bore, open to `end`."""
    J, b = P['J'], P['BORE']
    v.add(v.rodx(0, 0, J_['OD'], J - J_['THREAD_L'] + .02, end, .06))
    v.cut(v.rodx(0, 0, J_['THREAD'] + .012, -99, J + .01), .03)
    v.cut(v.rodx(0, 0, b, J - .1, 99))
    if crown:
        v.cut(v.rodx(0, 0, lambda x: b + .12 * ss(end - .16, end, x), end - .2, 99), .03)
    for k in range(6):
        a = 2 * math.pi * k / 6
        q = [(end - 1.6 + 1.55 * t, b * math.cos(a - .45 * t), b * math.sin(a - .45 * t)) for t in np.linspace(0, 1, 4)]
        for a_, b_ in zip(q, q[1:]):
            v.cut(v.capsule(a_, b_, .05))


def tip(P, end):
    v = vol((P['J'] - 1.0, end + .1), (-.95, .95), (-.95, .95))
    nosepiece(v, P, end)
    return dict(tip=v.mesh())


def long_(P, more=5.2):
    """A long barrel, bare, with a knurled nut over its thread."""
    end = P['FACE'] + more
    v = vol((P['J'] - 1.0, end + .1), (-1.15, 1.15), (-1.15, 1.15))
    nosepiece(v, P, end)
    n0, n1 = end - 1.75, end - .35
    v.add(v.rodx(0, 0, 1.02, n0, n1, .10), .03)
    a = np.arctan2(v.Y, v.Z)
    r = np.hypot(v.Y, v.Z)
    for sg in both:                                                                             # crossed knurling
        t = (a * 15 + sg * v.X * 7.5) / (2 * math.pi)
        v.cut(full(v, np.minimum(np.minimum(r - (1.02 - .075 * np.clip(1 - np.abs((t % 1) - .5) * 5, 0, 1)), v.X - np.float32(n0 + .14)), np.float32(n1 - .14) - v.X)), .012)
    v.cut(full(v, np.minimum(.035 - np.abs(v.X - np.float32(P['FACE'] + 1.0)), r - (J_['OD'] - .05))), .012)
    return dict(tip=v.mesh())


def comp(P, long=3.7):
    """A block as big as the slide's nose, shaped as it is, with this set's holes through it. It spits up and to both sides."""
    a, b = P['FACE'] + .10, P['FACE'] + .10 + long
    w, top, foot = P['BLOCK']
    v = vol((P['J'] - 1.0, b + .1), (-w - .1, w + .1), (foot - .1, top + .5))
    nosepiece(v, P, b, False)
    r = np.where(v.Z > 0, top - np.hypot(v.Y * top / w, v.Z), w - np.abs(v.Y))
    side = np.minimum(full(v, r), full(v, np.minimum(v.Z - np.float32(foot), 9)))
    v.add(v.meet(side, full(v, np.minimum(v.X - np.float32(a), np.float32(b) - v.X)), .12), .02)
    v.add(v.box((a + .15, b - .15), (-.36, .36), (0, top + .14), .06), .05)                        # a flat along its top, lined
    for i in range(int((long - .5) / .16)):
        x = a + .32 + i * .16
        v.cut(v.box((x, x + .06), (-9, 9), (top + .10, 9)))
    v.cut(v.rodx(0, 0, P['BORE'], -99, 99))
    v.cut(v.rodx(0, 0, J_['THREAD'] + .012, -99, P['J'] + .01), .03)
    v.cut(v.rodx(0, 0, w - .32, a + .45, b - .42), .05)                                            # hollow: the gas has somewhere to go
    n = 3
    for i in range(n):
        x = a + .95 + i * (long - 1.85) / (n - 1)
        v.cut(v.rody(x, 0, .40, -9, 9), .07)
        v.cut(full(v, np.minimum(.30 - np.hypot(v.X - np.float32(x), v.Y), v.Z)), .05)
    for sg in both:                                                                             # a step along each side, as on the slide
        v.cut(full(v, np.minimum(np.minimum(np.abs(v.Y) - (w - .11), -.62 - v.Z), 9)), .03)
        v.cut(full(v, np.minimum(.055 - np.abs(v.X - np.float32(a + .34)), side * -1 + .10)), .02) if sg > 0 else None
    v.cut(v.rodx(0, 0, lambda x: P['BORE'] + .20 * ss(b - .20, b, x), b - .25, 99), .04)
    s = [B.both(B.screw(.17, 'hex', 20), (x, -w + .02, foot + .42)) for x in (a + .55, b - .55)] if foot < -1.2 else [B.both(B.screw(.17, 'hex', 20), (a + .62, -w + .02 if foot < -.9 else -w + .05, foot + .34))]
    return dict(comp=v.mesh(), compscrews=join(s))


def ghost(P):
    """A ring to look through."""
    x, z, E = P['REAR'], P['TOP'], P['EYE']
    v = vol((x - .95, x + 1.0), (-1.0, 1.0), (z - .25, E + .95), .014)
    v.add(v.plate([(x - .72, z - .01), (x + .72, z - .01), (x + .40, z + .24), (x - .72, z + .24)], .80, r=.05))
    r = np.hypot(v.Y, v.Z - np.float32(E))
    v.add(v.meet(full(v, np.minimum(.62 - r, r - .385)), full(v, np.minimum(v.X - np.float32(x - .66), np.float32(x - .18) - v.X)), .08), .06)
    v.cut(v.rodx(0, E, .385, -99, 99), .03)
    v.F = np.minimum(v.F, full(v, v.Z - np.float32(z - .01))).astype(np.float32)
    tail(v, P, .78)
    dots = join([turned([(x - .73, 0), (x - .73, .075), (x - .68, .09), (x - .64, 0)], (0, s * .56, z + .13), 'x', 20) for s in both])
    return dict(sight=v.mesh(), sightdots=dots)


def dot(P):
    """A window with a red dot in it: low, square-shouldered, thick enough to be dropped."""
    x, z, E = P['REAR'], P['TOP'], P['TOP'] + 1.22
    v = vol((x - 1.6, x + 2.0), (-1.35, 1.35), (z - .25, E + 1.15), .018)
    v.add(v.plate([(x - 1.35, z - .01), (x + 1.75, z - .01), (x + 1.75, z + .34), (x + 1.35, z + .46), (x - 1.0, z + .46), (x - 1.35, z + .30)], 1.06, r=.08))
    c = np.maximum(np.abs(v.Y) - .60, 0)
    d = np.maximum(np.abs(v.Z - np.float32(E)) - .42, 0)
    q = np.hypot(c, d)
    v.add(v.meet(full(v, np.where((np.abs(v.Y) < .60) & (np.abs(v.Z - E) < .42), .58, .58 - q)), full(v, np.minimum(v.X - np.float32(x + .55 - .10), np.float32(x + 1.38) - v.X)), .10), .06)
    i = np.minimum(.78 - np.abs(v.Y), .60 - np.abs(v.Z - np.float32(E)))
    v.cut(np.minimum(full(v, i), full(v, 9)), .10)
    v.F = np.maximum(v.F, np.minimum(full(v, np.float32(z + .44) - v.Z), v.plate([(x - 1.35, z - .01), (x + 1.75, z - .01), (x + 1.75, z + .34), (x + 1.35, z + .46), (x - 1.0, z + .46), (x - 1.35, z + .30)], 1.06, r=.08))).astype(np.float32)
    v.cut(v.rody(x - .35, z + .30, .15, .95, 9), .03)
    for k in range(4):
        v.cut(v.box((x - 1.15 + k * .22, x - 1.05 + k * .22), (-9, 9), (z + .41, 9)))
    v.F = np.minimum(v.F, full(v, v.Z - np.float32(z - .01))).astype(np.float32)
    tail(v, P, .90)
    return dict(sight=v.mesh(), sightdots=join([B.both(B.screw(.13, 'hex'), (x + a, -1.05, z + .20)) for a in (-.95, 1.35)]))


def dotpane(P):
    """Its glass and the dot, for the picture, from its joint."""
    z, x = 1.22, 1.0
    a = np.linspace(0, 2 * math.pi, 33)[:-1]
    q = np.array([(x, -.78, z - .60), (x, .78, z - .60), (x, .78, z + .60), (x, -.78, z + .60)], np.float32), np.array([(0, 1, 2), (0, 2, 3)])
    d = np.vstack([[(x - .02, 0, z)], np.c_[np.full(32, x - .02), .055 * np.cos(a), z + .055 * np.sin(a)]]).astype(np.float32), np.array([(0, i + 1, (i + 1) % 32 + 1) for i in range(32)])
    return dict(glass=q, cross=d)


def longer(P, MX, HALF, W, z0, tall, brass, holes=3):
    """More magazine: a sleeve pushed up round its foot, with this set's holes and what is behind them. MX(z): the magazine's middle; HALF: half as long, W half as wide as its foot; z0: where its foot's underside is; tall: how much longer."""
    a, b = z0 + 1.05, z0 - tall
    x = lambda z: MX(z)
    v = vol((min(x(a), x(b)) - HALF - .5, max(x(a), x(b)) + HALF + .5), (-W - .5, W + .5), (b - .75, a + .1), .024)
    ln = lambda k, p, q: [(x(p) - HALF - k, p), (x(p) + HALF + k, p), (x(q) + HALF + k, q), (x(q) - HALF - k, q)]
    v.add(v.plate(np.array(ln(.18, a, b)), W + .16, r=.14))
    v.add(v.plate(np.array(ln(.30, a, a - .42)), W + .27, r=.10), .06)
    v.cut(v.plate(np.array(ln(.0, a + 1, z0 - .02)), W + .02, r=.0))
    v.cut(v.plate(np.array(ln(-.16, z0 - .02, b + .25)), W - .12, r=.1))
    f = v.plate(np.array([(x(b) - HALF - .32, b + .16), (x(b) + HALF + .40, b + .16), (x(b) + HALF + .40, b - .42), (x(b) - HALF - .32, b - .58)]), W + .30, r=.16)
    v.add(f, .05)
    zs = [z0 - .50 - (tall - 1.5) * i / max(1, holes - 1) for i in range(holes)]
    for z in zs:
        v.cut(v.rody(x(z) + .05, z, .36, -9, 9), .05)
    for i in range(5):
        v.cut(v.box((x(b) - HALF + .30 + i * .62, x(b) - HALF + .48 + i * .62), (-9, 9), (-99, b - .47), .02), .03)
    out = [brass(x(z) - HALF + .25, z) for z in zs]
    return dict(sleeve=v.mesh(), xbrass=join([q[0] for q in out]), xlead=join([q[1] for q in out]))
