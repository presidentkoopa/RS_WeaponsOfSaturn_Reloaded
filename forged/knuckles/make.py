"""Weapons of Saturn's Knuckles, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Their drawing: PKFSC0 / PKFSE0 (a heavy band of dark steel over the knuckles, bright along its edge, something brown let into it, one thorn). Made on the very hand the kit closes, as Vanilla's iron was (examples/vanilla/fist_forged/weapon.py:
its measuring of the fist is used as it is): a ring's bore is the finger, and nothing floats. x ahead, y toward the palm, z up; cm; that file's frame. The knuckles do not stand square to the blow, they run back toward the little finger,
so the band runs with them: `out` is out of the band, `up` is along it.

Its pieces: `front` is the face, two screws and a flat behind it: a thorn, a butcher's hammer, a cleaver, a bull.
What is its own and why:
  band       turned and polished, not hammered: the one thing of the set he looks after. Walnut let into its back, where his eye is.
  staples    it has cracked over the third finger all the same: two iron staples.
No words on it. It eats nothing, so it has no counter."""
import importlib.util
import math
import os
import sys

import numpy as np
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import hangs  # noqa: E402
import sections  # noqa: E402
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import Vol, join, spline, turned  # noqa: E402
from shapes import ROUGH, both, full, ss, vol  # noqa: E402

os.environ.setdefault('F2_FAST', '1')
_s = importlib.util.spec_from_file_location('vanilla_fist', os.path.join(HERE, '..', '..', 'vanilla', 'fist_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
W.THORNS = []

COUNTER = None                                                    # it eats nothing
LEAN = math.atan(.40)
UP, OUT = np.array((math.sin(LEAN), 0, math.cos(LEAN))), np.array((math.cos(LEAN), 0, -math.sin(LEAN)))
O = np.array((.74, 1.86, -1.05))                                 # the middle of the knuckles' line
DEEP, HALF, LONG = 1.02, .80, 3.35                                 # the band: how far its flat stands off that line, half as high, half as long
AT = dict(front=tuple(float(q) for q in O + OUT * DEEP))


def frame(v):
    """(along the band, toward the palm, out of it) for every point."""
    x, y, z = v.X - np.float32(O[0]), v.Y - np.float32(O[1]), v.Z - np.float32(O[2])
    return x * np.float32(UP[0]) + z * np.float32(UP[2]), y, x * np.float32(OUT[0]) + z * np.float32(OUT[2])


def at(u, y, w):
    return O + UP * u + (0, y, 0) + OUT * w


def capped(a, b, L, H, r):
    """A flat shape L long and H high each way from its middle, its corners round."""
    p, q = np.abs(a) - np.float32(L - r), np.abs(b) - np.float32(H - r)
    return np.float32(r) - np.hypot(np.maximum(p, 0), np.maximum(q, 0)) - np.minimum(np.maximum(p, q), 0)


# ================================================================ the body
def steel():
    F = W.fields()
    vox = .023 * ROUGH[0]
    v = Vol(*W.BOX, vox)
    on = lambda g: F.on(g, v)
    f = {k: on(q) for k, q in F.f.items()}
    ax = {k: W.axis(k) for k in W.FINGERS}
    u, y, w = frame(v)
    bulge = .10 * np.cos(np.clip(u / LONG, -1, 1) * math.pi / 2)
    out = capped(u, y, LONG, HALF, .62)
    v.add(v.meet(full(v, out), full(v, np.minimum(np.float32(DEEP) - w, w + 1.1)), .14))
    v.cut(full(v, np.minimum(.07 - np.abs(out - .20), w - np.float32(DEEP - .07))), .02)                  # a line round its flat
    for s in both:                                                                                    # its two edges are hollowed: they catch the light twice
        v.cut(full(v, .34 - np.hypot(s * y - np.float32(HALF + .22), (w - .52) * .9)), .06)
    v.cut(full(v, np.minimum(capped(u, w - .40, 2.55, .24, .22), -y - np.float32(HALF - .10))), .05)       # the bed of the walnut
    # ---- the bar in the palm, close behind the rings
    bz = np.array([ax[k][0][2] for k in W.FINGERS])[::-1]
    back = []
    for k in W.FINGERS[::-1]:
        c = ax[k][0]
        x = np.linspace(c[0] - 2, c[0], 300)
        d = F.at(F.f[k], np.c_[x, np.full(300, 2.15), np.full(300, c[2])])
        back.append(x[np.nonzero(d > 0)[0][-1]])
    slope = nd.gaussian_filter1d(np.gradient(np.interp(v.z, bz, back), vox), .5 / vox, mode='nearest')
    bx = nd.gaussian_filter1d(np.interp(v.z, bz, back), .35 / vox, mode='nearest').astype(np.float32) - .36
    c_ = (1 / np.sqrt(1 + slope ** 2)).astype(np.float32)
    a, b = np.abs(v.X - bx[None, None]) * c_[None, None] / .46, np.abs(v.Y - 2.17) / .84
    bar = ((1 - (a ** 2.4 + b ** 2.4) ** (1 / 2.4)) * .47).astype(np.float32)
    v.add(v.meet(full(v, bar), full(v, np.minimum(1.95 - v.Z, v.Z + 4.12)), .30), .14)
    bands = {}
    for k in W.FINGERS:                                                                               # the rings: round-backed, each a hair wider than the kit's
        c, d = ax[k]
        s = ((v.X - c[0]) * d[0] + (v.Y - W.RING_Y[k]) * d[1] + (v.Z - c[2]) * d[2]).astype(np.float32)
        bands[k] = full(v, .50 - np.abs(s))
        v.add(v.meet((W.RING_T[k] + .05) - f[k] - .22 * s * s, bands[k], .16), .16)
    cr = .055 - np.abs(u + 1.02 + .07 * np.sin(y * 6.0) + .03 * np.sin(w * 15))                             # the crack over the third finger
    v.cut(full(v, np.minimum(cr, w - .18)), .015)
    H = on(F.hand)
    v.F = np.minimum(v.F, H + W.PRESS)
    for p, q in zip(W.FINGERS, W.FINGERS[1:]):
        g = np.minimum(np.minimum(.05 - np.abs(f[p] - f[q]) / 2, .16 - np.maximum(f[p], f[q])), .15 + np.minimum(f[p], f[q]))
        v.add(np.minimum(g, np.minimum(bands[p], bands[q]) - .05))
    return W.whole(*v.mesh()), F


def walnut():
    v = vol((-1.9, 2.6), (.7, 1.6), (-4.2, 2.2), .022)
    u, y, w = frame(v)
    v.add(v.meet(full(v, capped(u, w - .40, 2.53, .22, .21)), full(v, np.minimum(-y - np.float32(HALF - .14), np.float32(HALF + .055) + y - .03 * 0)), .05))
    return v.mesh()


def pins():
    """Three brass pins through the walnut."""
    out = []
    for q in (-1.9, 0.05, 1.95):
        p = at(q, -HALF - .045, .40)
        out.append(B.at(B.screw(.15, 'rivet'), tuple(p)))
    return join(out)


def staples():
    out = []
    for w, L in ((.42, .56), (.80, .50)):
        P = [at(-1.02 - L, HALF - .16, w), at(-1.02 - L, HALF + .06, w), at(-1.02 - L + .12, HALF + .15, w), at(-1.02 + L - .12, HALF + .15, w), at(-1.02 + L, HALF + .06, w), at(-1.02 + L, HALF - .16, w)]
        out.append(B.tube(np.array(P), .085, 10))
    return join(out)


def lies(iron, F):
    """What a blow leaves on it, three pictures, and the same dry; and the light of Berserk along its edges."""
    v, f, c = iron
    n = W.normals(v, f)
    r = np.random.default_rng(3)
    ax = [np.arange(a, b, .07) for a, b in W.BOX]
    sh = tuple(len(a) for a in ax)
    soft = lambda *s: (lambda g: g / g.std())(nd.gaussian_filter(r.standard_normal(sh), [q / .07 for q in s]))
    where = lambda g: nd.map_coordinates(g, [(v[:, k] - ax[k][0]) / .07 for k in range(3)], order=1, mode='nearest')
    blot, runs, speck = where(soft(.24, .24, .30)), where(soft(.13, .10, .55)), where(soft(.075, .075, .075))
    q = v - O
    w, u = q @ OUT, q @ UP
    low = np.clip((w + .2) / 1.1, 0, 1.2)
    P = 1.05 * low + .75 * np.exp(-((u - .7) / 1.9) ** 2) + .34 * blot + .30 * runs + .17 * speck + .22 * np.clip(-c, 0, 1)
    seen = (W.tree().query(v, workers=-1)[0] > .12) & (low > .08) & (w < DEEP - .03)                     # not on the flat: a face stands there
    P = np.where(seen, P, -9)
    area = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) / 2
    val, can = P[f].mean(1), seen[f].all(1)
    o = np.argsort(-val[can])
    cum = np.cumsum(area[can][o]) / area[can].sum()
    out = {}
    for k, share in enumerate((.13, .33, .62)):
        T = val[can][o][np.searchsorted(cum, share)]
        thick = .80 + .20 * np.clip(blot, -1, 1.5) + .25 * np.clip(speck - 1, 0, 1)
        fm = W.film(iron, ss(T - .02, T + .16, P) * np.clip(thick, .6, 1.35), .012)
        out['blood%d' % (k + 1)], out['dry%d' % (k + 1)] = fm, tuple(q_.copy() for q_ in fm)
    out['hot'] = W.film(iron, np.where(seen, ss(.62, .95, low + .05 * speck), 0), .008)
    return out


def body():
    iron, F = steel()
    return dict(iron=iron, walnut=walnut(), pins=pins(), staples=staples(), **lies(iron, F))


# ================================================================ its faces: each a plate on that flat, and what is on the plate
def plate(v, thick=.46):
    u, y, w = frame(v)
    out = capped(u, y, LONG - .02, HALF - .02, .60)
    v.add(v.meet(full(v, out), full(v, np.minimum(np.float32(DEEP + thick) - w, w - np.float32(DEEP + .008))), .12))
    return u, y, w - np.float32(DEEP + thick)


def seats(v, u, y, w, r=.36, top=9.0):
    for s in both:
        v.cut(full(v, np.minimum(np.float32(r) - np.hypot(u - np.float32(s * 2.72), y), np.minimum(w + .16, np.float32(top) - w))), .04)


def bolt(p, r, kind, turn, k=1.0):
    """A screw whose head looks out of the band."""
    q = B.at(B.screw(r, kind, turn), (0, 0, 0), (0, 0, 90))                                               # it looks ahead
    V = q[0].astype(float)
    return (V[:, :1] * OUT + V[:, 1:2] * (0, 1, 0) + V[:, 2:3] * UP + p).astype(np.float32), q[1], q[2]


def fscrews(thick=.46):
    return join([bolt(at(s * 2.72, 0, DEEP + thick - .12), .33, 'slot', 25 + 50 * (s > 0)) for s in both])


def spike(v, u, y, w, c, L, r, flats=4, turn=.6, bow=0.0, tip=.05):
    """A thorn: ground to flats, its collar turned."""
    t = np.clip(w / L, -.2, 1)
    p, q = u - np.float32(c) - np.float32(bow) * t * t, y
    rho, th = np.hypot(p, q), np.arctan2(q, p) - turn
    flat = np.max([rho * np.cos(th - 2 * math.pi * k / flats) for k in range(flats)], 0)
    rr = tip + (r - tip) * np.clip(1 - t, 0, 1.1) ** 1.05
    s = .80 * flat + .20 * rho
    v.add(full(v, np.minimum(np.minimum((rr - s) * .95, L - w), w + .2)), .10)
    v.add(v.meet(full(v, np.float32(r + .16) - np.hypot(u - np.float32(c), y)), full(v, np.minimum(.24 - w, w + .2)), .08), .05)


BOX_ = ((-1.2, 6.0), (.2, 3.5), (-5.4, 3.4))


def front():
    """Its own: one thorn, as long as a joint, and a stud either side of it."""
    v = vol(*BOX_, .024)
    u, y, w = plate(v)
    spike(v, u, y, w, .30, 2.75, .74)
    for c in (-1.42, 1.72):
        spike(v, u, y, w, c, .92, .46, 6, .2, tip=.12)
    seats(v, u, y, w)
    return dict(face=v.mesh(), fscrews=fscrews())


def front_hammer():
    """A butcher's: two rows of steel pyramids."""
    v = vol(*BOX_, .024)
    u, y, w = plate(v, .62)
    v.add(v.meet(full(v, capped(u, y, 2.25, HALF - .06, .10)), full(v, np.minimum(.30 - w, w + .3)), .05), .08)
    p = .74
    a, b = np.abs(((u / p) % 1) - .5) * p, np.abs(((y / p) % 1) - .5) * p
    h = .30 + 1.62 * np.clip(p / 2 - np.maximum(a, b), 0, 9) - 0
    v.add(full(v, np.minimum(np.minimum((h - w) * .55, np.minimum(np.float32(p * 3) - np.abs(u), np.float32(p) - np.abs(y))), w)))
    seats(v, u, y, w)
    return dict(face=v.mesh(), fscrews=fscrews(.62))


def front_cleaver():
    """A blade the length of the hand, its belly round, two holes in it."""
    v = vol((-1.2, 6.4), (.2, 3.5), (-6.4, 4.6), .024)
    u, y, w = plate(v)
    top = np.float32(2.95) - .085 * (u - .3) ** 2
    e = np.minimum(np.minimum(top - w, w + .3), np.float32(3.95) - np.abs(u - .15) - .10 * np.clip(1.2 - w, 0, 2) ** 2)
    thick = np.minimum(.27, .012 + .36 * np.clip(top - w, 0, 2))
    v.add(full(v, np.minimum(thick - np.abs(y), e)), .06)
    v.add(v.meet(full(v, np.float32(.46) - np.abs(y)), full(v, np.minimum(np.minimum(.55 - w, w + .3), np.float32(2.35) - np.abs(u))), .12), .10)
    for c, r in ((-1.15, .44), (1.55, .44), (.2, .62)):
        v.cut(full(v, np.minimum(np.float32(r) - np.hypot(u - np.float32(c), w - np.float32(1.35 if r < .5 else 1.55)), 2 - np.abs(y))), .05)
    seats(v, u, y, w, .42, .72)
    return dict(face=v.mesh(), fscrews=fscrews())


def front_bull():
    """Two horns at the ends, turned out and forward, and a brass ring between them."""
    v = vol((-2.4, 7.4), (.2, 3.5), (-7.2, 5.2), .027)
    u, y, w = plate(v)
    for s in both:
        q = spline([(s * 1.75, 0, -.1), (s * 2.65, 0, 1.05), (s * 3.75, 0, 1.75), (s * 4.35, 0, 2.85), (s * 4.15, 0, 4.1)], 14)
        r = np.interp(np.linspace(0, 1, len(q)), [0, .15, .6, 1], [.72, .62, .38, .05])
        for a, b, k in zip(q, q[1:], r):
            d = b - a
            t = np.clip(((u - np.float32(a[0])) * d[0] + (y - np.float32(a[1])) * d[1] + (w - np.float32(a[2])) * d[2]) / float(d @ d), 0, 1)
            v.add(full(v, np.float32(k) - np.sqrt((u - a[0] - t * d[0]) ** 2 + (y - a[1] - t * d[1]) ** 2 + (w - a[2] - t * d[2]) ** 2)), .03)
        for i in range(3):
            p = q[8 + i * 4]
            d = q[9 + i * 4] - q[8 + i * 4]
            d = d / np.linalg.norm(d)
            t = (u - np.float32(p[0])) * np.float32(d[0]) + (w - np.float32(p[2])) * np.float32(d[2])
            v.cut(full(v, np.minimum(np.minimum(.05 - np.abs(t), 1.0 - np.hypot(u - np.float32(p[0]), w - np.float32(p[2]))), np.hypot(np.hypot(u - np.float32(p[0]), w - np.float32(p[2])), y) - np.float32(r[8 + i * 4] - .06))), .03)
    v.add(full(v, np.minimum(.62 - np.sqrt(u ** 2 + (w - .1) ** 2 + (y * .9) ** 2), 9)), .15)
    v.cut(full(v, .22 - np.hypot(u, w - .38)), .04)
    a = np.linspace(0, 2 * math.pi, 50, endpoint=False)
    ring = B.tube(np.array([at(0 + .0 * t, .82 * math.sin(t), DEEP + .46 + .38 + .10 - .75 * math.cos(t) + .55) if False else at(.0, .80 * math.sin(t), DEEP + .46 + .92 - .74 * math.cos(t)) for t in a]), .13, 12, close=True)
    s_ = []
    for s in both:                                                                                    # its screws sit nearer the middle: the horns stand where the others' are
        v.cut(full(v, np.minimum(.30 - np.hypot(u - np.float32(s * 1.02), y), w + .14)), .04)
        s_.append(bolt(at(s * 1.02, 0, DEEP + .46 - .11), .27, 'slot', 40))
    return dict(face=v.mesh(), ring=ring, fscrews=join(s_))


# ================================================================
SAME = {}
HUNG = hangs.knuckles((.37, 1.90, -4.42))                     # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(iron=60000, walnut=1200, pins=600, staples=600, blood1=6000, blood2=11000, blood3=17000, dry1=6000, dry2=11000, dry3=17000, hot=9000)
ALL = dict(
    body=(body, None, BODY, dict(blood1=.85, blood2=.85, blood3=.85, dry1=.75, dry2=.75, dry3=.75, hot=.7)),
    front=(front, 'front', dict(face=11000, fscrews=700), {}),
    front_hammer=(front_hammer, 'front', dict(face=9000, fscrews=700), {}),
    front_cleaver=(front_cleaver, 'front', dict(face=11000, fscrews=700), {}),
    front_bull=(front_bull, 'front', dict(face=13000, ring=700, fscrews=700), {}))
DIMS = dict(body="""import importlib.util, os
import numpy as np
_s = importlib.util.spec_from_file_location('vanilla_fist', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'vanilla', 'fist_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
D = %r


def dim(part, p):                                # the insides of the rings are only seen on nobody's hand
    if part != 'iron':
        return np.full(len(p), D.get(part, 1.0))
    return np.where(W.tree().query(p, workers=-1)[0] < .07, .40, 1.0)
""" % ALL['body'][3])
HID = ('blood1', 'blood2', 'blood3', 'dry1', 'dry2', 'dry3', 'hot')
_c = (1.2, 1.9, -1.0)
CAMS = dict(all=((.9, -1, .45), (1.6, 1.9, -2.2), 24.0, 0, .5), hero=((.75, -1, .50), (1.6, 1.9, -1.9), 23.0, 0, .5), right=((1, .35, .30), _c, 16.5, 0, .5), eye=((-.55, -1, .55), _c, 16.0, 0, .56), close=((.4, -1, .30), _c, 9.0, 0, .56))
STAGE = 'dict(fstop=16,wall=40,exp=1.15)'
WHOLE = dict(whole_own=('front',), whole_hammer=('front_hammer',), whole_cleaver=('front_cleaver',), whole_bull=('front_bull',))

if __name__ == '__main__':
    sections.run(globals())
