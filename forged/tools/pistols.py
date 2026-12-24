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


# ================================================================ the front end and the stock of a pistol
# F = dict(x0=, x1=, z=, w=): the strip under the frame's nose, from where to where, the height it parts at, half its width.   H = dict(x=, z=, w=, low=, back=): the heel of the grip: behind x and under z it is a piece of its own
def _strip(v, F, gap):
    return full(v, np.minimum(np.minimum(v.X - np.float32(F['x0'] + gap), np.float32(F['x1'] - gap) - v.X), np.float32(F['z'] - gap) - v.Z))


def _heel(v, H, gap):
    return full(v, np.minimum(np.float32(H['x'] - gap) - v.X, np.float32(H['z'] - gap) - v.Z))


def part(v, F, H):
    """Done to the frame of the body: both taken out of it, and what is behind them finished."""
    v.cut(_strip(v, F, 0), .03)
    v.cut(_heel(v, H, 0), .03)
    for x in (F['x0'] + .55, F['x1'] - .55):                                                      # two blind holes and a groove, where the strip was
        v.cut(full(v, np.minimum(.16 - np.hypot(v.X - np.float32(x), v.Y), np.float32(F['z'] + .10) - v.Z)), .02)
    v.cut(full(v, np.minimum(np.minimum(.05 - np.abs(np.abs(v.Y) - .42), np.float32(F['z'] + .06) - v.Z), np.minimum(v.X - np.float32(F['x0']), np.float32(F['x1']) - v.X))), .012)
    c = (H['z'] + H['low']) / 2
    v.cut(full(v, np.minimum(np.minimum(.05 - np.abs(np.abs(v.Y) - .42), v.X * -1 + np.float32(H['x'] + .05)), np.float32(H['z']) - v.Z)), .012)
    v.cut(full(v, np.minimum(.17 - np.hypot(v.Y, v.X - np.float32((H['x'] + H['back']) / 2)), np.float32(H['z'] + .30) - v.Z)), .02)


def split_front(v, F):
    """Only the strip, out of the passed frame."""
    v.F = np.minimum(v.F, _strip(v, F, .012)).astype(np.float32)


def split_heel(v, H):
    v.F = np.minimum(v.F, _heel(v, H, .012)).astype(np.float32)


def carrier(F, extra=(0, 0), v_=None, low=.55, r=.10):
    """The strip as a block of its own, for what hangs from it."""
    x0, x1, z, w = F['x0'], F['x1'], F['z'], F['w']
    v = vol((x0 - .2 + min(0, extra[0]), x1 + .2 + extra[1]), (-w - .5, w + .5), (z - (v_ or low) - .3, z + .15), .022)
    v.add(v.box((x0 + .012, x1 - .012), (-w, w), (z - low, z - .012), r))
    for x in (x0 + .55, x1 - .55):
        v.add(v.meet(full(v, .145 - np.hypot(v.X - np.float32(x), v.Y)), full(v, np.minimum(v.Z - np.float32(z - .2), np.float32(z + .08) - v.Z)), .02))
    return v


def foregrip(F, down=6.2):
    """A steel leg that hangs from the front end, for the other hand's fingers, the thumb through the guard: as the burst pistols had."""
    x0, x1, z, w = F['x0'], F['x1'], F['z'], F['w']
    c = carrier(F, low=.62)
    px, pz = x1 - 1.05, z - .95
    k = vol((x1 - 2.2, x1 + .1), (-w - .1, w + .1), (z - 1.75, z - .3), .022)
    k.add(k.box((x1 - 1.95, x1 - .15), (-w * .62, w * .62), (z - 1.35, z - .4), .14)), k.add(k.rody(px, pz, .52, -w * .92, w * .92, .08), .06)
    g = vol((px - 1.6, px + 2.6), (-1.15, 1.15), (pz - down - .4, pz + .75), .028)
    a = math.radians(13)
    s, t = (g.X - np.float32(px)) * np.float32(math.cos(a)) - (g.Z - np.float32(pz)) * np.float32(-math.sin(a)), -((g.X - np.float32(px)) * np.float32(-math.sin(a)) + (g.Z - np.float32(pz)) * np.float32(math.cos(a)))
    wide = .74 + .20 * ss(.6, 2.0, t) - .10 * ss(3.6, down, t)                                       # thick for a palm
    fr = .14 * np.clip(np.cos((t - 1.35) / 1.32 * 2 * math.pi), -1, 1) * ss(.9, 1.5, t)             # places for the fingers in front
    body_ = np.minimum(np.minimum(s + wide, wide * 1.05 + .10 - fr - s), .82 - np.abs(g.Y))
    g.add(g.meet(full(g, body_), full(g, np.minimum(t + .55, down - t)), .34))
    for i in range(3):                                                                          # this set's holes
        q = 1.9 + i * 1.45
        g.cut(full(g, .42 - np.hypot(s - np.float32(.05), t - np.float32(q))), .07)
    for y in (-.56, -.28, 0, .28, .56):                                                          # lines down its back
        g.cut(full(g, np.minimum(np.minimum(.045 - np.abs(g.Y - np.float32(y)), .05 - (s + wide)), np.minimum(t - 1.1, down - .5 - t))), .012)
    return dict(strip=c.mesh(), knuckle=k.mesh(), leg=g.mesh(), frontscrews=join([B.both(B.screw(.36, 'slot', 30), (px, -w * .92, pz)), B.both(B.screw(.17, 'hex', 10), (x0 + .55, -w + .01, z - .30))]))


def weight(F):
    """A lump of steel hung from the nose: it holds the muzzle down, and its front is cut in teeth."""
    x0, x1, z, w = F['x0'], F['x1'], F['z'], F['w']
    h, x2 = 1.75, x1 + .55
    v = carrier(F, (0, .8), h)
    q = np.array([(x0 + .9, z - .05), (x2, z - .05), (x2, z - h + .30), (x2 - .30, z - h), (x0 + 1.7, z - h), (x0 + .9, z - .62)])
    v.F = np.maximum(v.F, np.minimum(v.plate(q, w + .10, r=.12), full(v, np.where(v.X < F['x1'], np.float32(z - .012) - v.Z, np.float32(z - .02) - v.Z)))).astype(np.float32)
    n = 3
    for i in range(n):
        x = x0 + 2.0 + i * (x2 - x0 - 2.9) / (n - 1)
        v.cut(v.rody(x, z - .98, .40, -9, 9), .07)
    for i in range(4):                                                                          # the teeth
        y = -w + .10 + (2 * w - .2) * (i + .5) / 4
        v.cut(full(v, np.minimum((v.X - np.float32(x2 - .34)) - np.abs(np.abs(v.Y - np.float32(y)) - w / 4) * 1.4 + .0, np.float32(z - .25) - v.Z)), .03)
    return dict(strip=v.mesh(), frontscrews=B.both(B.screw(.17, 'hex', 10), (x0 + .45, -w + .01, z - .30)))


def heel_block(H, back=1.0):
    """What every stock starts with: the heel's own shape as a steel shoe, a tongue up into the frame."""
    x, z, w, low, b = H['x'], H['z'], H['w'], H['low'], H['back']
    v = vol((b - back - .1, x + .1), (-w - .15, w + .15), (low - .75, z + .4), .022)
    v.add(v.plate(np.array([(x - .012, z - .012), (b - .05, z - .012), (b - back, z - .55), (b - back, low - .30), (b - back + .3, low - .60), (x - .012, low - .45)]), w - .02, r=.10))
    v.add(v.meet(full(v, .155 - np.hypot(v.Y, v.X - np.float32((x + b) / 2))), full(v, np.minimum(v.Z - np.float32(z - .2), np.float32(z + .27) - v.Z)), .03))
    return v


def wire(H, long=22.0):
    """A shoulder stock of bent rod, out from under the grip: one loop, a crossbar, a pad of holed plate."""
    x, z, b, low = H['x'], H['z'], H['back'], H['low']
    v = heel_block(H)
    m = (z + low) / 2 - .1
    E = np.array((b - long, m + 4.4))
    out = []
    for s in both:
        L = spline([(b - .5, s * .62, m), (b - 2.6, s * .95, m - .1), (b - long * .55, s * 1.35, m + 1.6), (b - long + 2.2, s * 1.45, m + 3.6), (E[0], s * 1.35, E[1])], 12)
        out.append(B.tube(L, .33, 14))
    u = b - long * .55
    out.append(B.tube([(u, y, m + 1.6) for y in (-1.35, 0, 1.35)], .26, 12))
    p = vol((E[0] - 1.2, E[0] + 1.3), (-1.9, 1.9), (E[1] - 5.2, E[1] + 4.0), .028)
    p.add(p.plate(spline([(E[0] + .45, E[1] + 3.5), (E[0], E[1] + 2.9), (E[0] - .30, E[1] - .4), (E[0] + .12, E[1] - 3.9), (E[0] + .65, E[1] - 4.7)], 12), 1.38, r=.14, width=.42))
    p.add(p.rody(E[0] + .25, E[1], .52, -1.72, 1.72, .10), .10)
    for q in (-3.1, -1.55, 1.55, 2.75):
        p.cut(full(p, .44 - np.hypot(p.Z - np.float32(E[1] + q), p.Y)), .06)
    return dict(shoe=v.mesh(), rods=join(out), plate=p.mesh(), stockscrews=B.both(B.screw(.24, 'slot', 40), (b - .55, -H['w'] + .02, m)))


def paddle(H, long=24.0):
    """Walnut, hollow once, to carry the pistol in: now it is only a stock. Iron at the neck and at the butt."""
    x, z, b, low, w = H['x'], H['z'], H['back'], H['low'], H['w']
    v = heel_block(H, 1.6)
    m = (z + low) / 2
    Q = spline([(b - 1.2, m + 1.15), (b - 5.0, m + 1.75), (b - 11.0, m + 3.9), (b - long + 2.0, m + 6.1), (b - long, m + 5.8), (b - long - .6, m + 1.0), (b - long + .2, m - 4.4), (b - long + 2.4, m - 5.0), (b - 12.0, m - 3.6), (b - 5.4, m - 2.1), (b - 1.2, m - 1.35)], 8, closed=True)
    s = vol((b - long - 1.2, b - .9), (-2.3, 2.3), (m - 5.6, m + 7.0), .034)
    d = s.side(Q)
    t = 1 - np.clip(d / 1.9, 0, 1)
    h = (s.map(lambda x_, z_: 1.02 + .92 * ss(b - 3.0, b - 14.0, x_)) * (.30 + .70 * np.sqrt(np.clip(1 - t ** 2.2, 0, 1)))).astype(np.float32)
    s.add(s.meet(s.plate(d, h, r=.10), full(s, np.float32(b - 1.40) - s.X), .05))
    for sg in both:                                                                             # a long flute each side, and the line where the lid of it was
        s.cut(s.capsule((b - 7.0, sg * 1.85, m + .55), (b - long + 4.6, sg * 2.30, m + 1.55), .46), .14)
        s.cut(full(s, np.minimum(np.minimum(.035 - np.abs(s.X - np.float32(b - long + 2.9)), sg * s.Y), full(s, h[:, None, :] - np.abs(s.Y)) * -1 + .07)), .012)
    n = vol((b - 3.4, b - .9), (-1.7, 1.7), (m - 2.2, m + 2.4), .024)                             # the ferrule
    dn = n.side(Q)
    n.add(n.meet(np.minimum(full(n, dn[:, None, :] + .12), full(n, 1.14 - np.abs(n.Y))), full(n, np.minimum(n.X - np.float32(b - 3.1), np.float32(b - 1.15) - n.X)), .14))
    for q in (b - 2.75, b - 1.5):
        n.cut(full(n, np.minimum(.05 - np.abs(n.X - np.float32(q)), .05 - np.minimum(full(n, dn[:, None, :] + .12), full(n, 1.14 - np.abs(n.Y))))), .015)
    p = vol((b - long - 1.3, b - long + 1.4), (-2.3, 2.3), (m - 5.8, m + 7.0), .030)              # and the plate on the butt
    dp = p.side(Q)
    tp = 1 - np.clip(dp / 1.9, 0, 1)
    hp = (1.94 * (.30 + .70 * np.sqrt(np.clip(1 - tp ** 2.2, 0, 1)))).astype(np.float32)
    lim = np.array([(b - long + .42 + .06 * abs(q), q) for q in (-6, 0, 7)])
    p.add(p.meet(np.minimum(full(p, hp[:, None, :] + .07 - np.abs(p.Y)), full(p, dp[:, None, :] + .07)), full(p, np.float32(b - long + .30) - p.X), .06))
    for q in range(9):
        p.cut(full(p, np.minimum(.06 - np.abs(p.Z - np.float32(m - 3.2 + q * .95)), .09 - np.minimum(full(p, dp[:, None, :] + .07), full(p, p.X * 0 + 9)))), .02)
    return dict(shoe=v.mesh(), wood=s.mesh(), ferrule=n.mesh(), plate=p.mesh(), stockscrews=join([B.both(B.screw(.24, 'slot', 40), (b - .75, -w + .02, m)), B.both(B.screw(.26, 'slot', -20), (b - 2.12, -1.13, m))]))


def spike(H):
    """A heel for the back of a head: a blunt steel beak, and a ring through it."""
    x, z, b, low = H['x'], H['z'], H['back'], H['low']
    v = heel_block(H, .5)
    m = (z + low) / 2 - .15
    k = vol((b - 2.6, b + .3), (-1.0, 1.0), (m - 1.8, m + 1.2), .020)
    r = np.hypot(k.Y, k.Z - np.float32(m)) if False else np.maximum(np.maximum(np.abs(k.Y), np.abs(k.Z - np.float32(m))), (np.abs(k.Y) + np.abs(k.Z - np.float32(m))) * .74)
    k.add(k.meet(full(k, .82 * np.clip((k.X - np.float32(b - 2.55)) / 1.6, 0, 1) ** .62 + .10 - r), full(k, np.minimum(k.X - np.float32(b - 2.4), np.float32(b - .2) - k.X)), .06))
    k.cut(k.rody(b - .85, m, .24, -9, 9), .05)
    a = np.linspace(0, 2 * math.pi, 50, endpoint=False)
    ring_ = B.tube(np.c_[np.full(50, b - .85) - .12 * (1 - np.cos(a)), .95 * np.sin(a), m - .80 + .88 * np.cos(a)], .13, 12, close=True)
    return dict(shoe=v.mesh(), beak=k.mesh(), loop=ring_)
