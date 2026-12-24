"""Weapons of Saturn's Beretta, forged. A real gun, so it is that gun: the 92FS, 217 mm long, a 125 mm barrel, 38 mm wide.

The measured bones (frame, slide, lock work) are those of ../../vanilla/pistol_forged/weapon.py, which was taken from the same real pistol; what a man sees and holds is made here, and grown by K.
Held to BRLDC0..M0 (black, long bright lines down it, a red dot, pebbled grips with two bands at the foot, a pale barrel tip) and BRTTA0, D0 (from behind: green in the black).

    python weapon.py [coarse]        parts.npz, weapon.json.   coarse=2.5: rough, for a look

    ports        three round holes in the top of the barrel, where the slide is open: it spits fire past the sights. The holes of the set, on this one
    flutes       two long ones down each side of the slide, as the drawing has them
    grips        pebbled like a road, not chequered; two bands round the foot
    magazine     five round holes a side, brass behind them, ten rounds: Saturn's ten and one in the barrel
    mended       the trigger guard was snapped in front, prising something open, and welded by somebody who was not a welder"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import Vol, join, save  # noqa: E402

_s = importlib.util.spec_from_file_location('bones92', os.path.join(HERE, '..', '..', 'vanilla', 'pistol_forged', 'weapon.py'))
V = importlib.util.module_from_spec(_s)
_s.loader.exec_module(V)

ROUGH, K, N = 1.0, 1.04, 10
ROUNDS = V.ROUNDS[:N]
MX, full, fil = V.MX, V.full, V.fil


class Cutting(Vol):
    """The bones' own volume, with a last word of ours before it becomes a surface."""
    last = None

    def mesh(self, feel=.07):
        f, Cutting.last = Cutting.last, None
        if f:
            f(self)
        return super().mesh(feel)


V.vol = lambda x, y, z, vox: Cutting(x, y, z, vox * ROUGH)


def with_last(make, last):
    Cutting.last = last
    return make()


def flutes(v):
    for sg in (1, -1):
        for z, x0, x1 in ((-.12, .9, 9.75), (-.56, .9, 9.75)):
            v.cut(v.capsule((x0, sg * (V.HW + .075), z), (x1, sg * (V.HW + .075), z), .205), r=.03)
    for a, b, q in (((8.3, 1.55, .15), (9.0, 1.5, .28), .07), ((-3.1, .70, 1.24), (-2.6, .78, 1.22), .07)):      # knocks of its own
        v.cut(v.capsule(a, b, q), r=.03)


def ports(v):
    for x in (7.15, 8.10, 9.05):
        v.cut(full(v, np.minimum(.235 + .10 * np.clip(v.Z - .68, 0, .2) / .2 - np.hypot(v.X - x, v.Y), v.Z - .1)), r=.03)


PEBBLES = None


def pebble(x, z, p=.205):
    """How high the pebbling stands: round lumps thrown down close, no two the same size."""
    r = np.random.RandomState(92)
    out = np.zeros_like(x)
    for i in range(int(math.floor(x.min() / p)) - 1, int(math.ceil(x.max() / p)) + 2):
        for k in range(int(math.floor(z.min() / p)) - 1, int(math.ceil(z.max() / p)) + 2):
            cx, cz, s = (i + .5 * (k % 2)) * p + r.uniform(-.05, .05), k * p * .87 + r.uniform(-.05, .05), r.uniform(.085, .125)
            a = (np.abs(x[:, 0] - cx) < .14).nonzero()[0]
            b = (np.abs(z[0] - cz) < .14).nonzero()[0]
            if len(a) and len(b):
                q = np.ix_(a, b)
                out[q] = np.maximum(out[q], np.sqrt(np.clip(1 - ((x[q] - cx) ** 2 + (z[q] - cz) ** 2) / s ** 2, 0, 1)) * s / .125)
    return out


def grip(sg):
    v = V.vol((-8.6, -1.95), (1.05, 1.85) if sg > 0 else (-1.85, -1.05), (-11.75, -.95), .021)
    d, c = v.side(fil(V.PANEL[sg], .22)), v.side(fil(V.CHEQ, .25))
    x, z = np.meshgrid(v.x, v.z, indexing='ij')
    ss = V.ss
    h = 1.24 + .39 * np.sqrt(np.clip(1 - (1 - np.clip(d / 1.05, 0, 1)) ** 2.2, 0, 1))
    h = h - .10 * ss(-2.55, -1.5, z)
    foot = z - (-10.62 + .11 * (x + 6.4))                                                    # the bands lie square to the grip
    keep = np.minimum(np.minimum(c - .03, foot - .10), np.min([np.hypot(x - a, z - b) - .44 for a, b in V.SCREWS], 0))
    palm = (-6.5, -7.6)
    rub = np.exp(-(((x - palm[0]) / 1.0) ** 2 + ((z - palm[1]) / 1.7) ** 2) ** 1.4)
    h = h + ss(-.01, .04, keep) * (-.060 + .085 * pebble(x, z) * (1 - .50 * rub))
    h = h - .045 * np.exp(-(keep / .035) ** 2)
    for q in (0, -.36):                                                                      # two bands round the foot
        h = h - .075 * np.clip(1 - np.abs(foot - q - .02) / .06, 0, 1) ** .5 * (d > .10)
    v.add(v.meet(full(v, np.minimum(h[:, None, :].astype(np.float32) - sg * v.Y, sg * v.Y - 1.15)), full(v, d[:, None, :]), .05))
    for a, b in V.SCREWS:
        v.cut(v.rody(a, b, .37, *sorted((sg * 1.525, sg * 3))), r=.03)
    return v.mesh()


def screws():
    out = []
    for (x, z), t, u in zip(V.SCREWS, (28, -52), (-14, 71)):
        out += [B.at(B.screw(.33, 'hex', t), (x, -1.575, z)), B.at(B.screw(.33, 'hex', u), (x, 1.575, z), (0, 0, 180))]
    return join(out + [B.both(B.screw(.17, 'pin'), (-.35, -1.45, -2.36))])


def weld():
    """The bead, laid in one go, and what it spat."""
    t = np.linspace(0, 2 * math.pi, 150, endpoint=False)
    e = lambda q: np.sign(q) * np.abs(q) ** .62
    P = np.c_[3.24 + .64 * e(np.cos(t)), .565 * e(np.sin(t)), -3.62 - .16 * np.cos(t) + .05 * np.sin(3 * t + 1)]
    r = .105 + .030 * np.abs(np.sin(t * 13)) + .018 * np.sin(5 * t)
    out = [B.tube(P, r, 12, close=True)]
    q = np.random.RandomState(7)
    for _ in range(9):
        a = q.uniform(0, 2 * math.pi)
        z = -3.62 + q.choice((-1, 1)) * q.uniform(.28, .75)
        c = np.array((3.20 - .10 * (z + 3.62) + .60 * e(np.array(math.cos(a))), .53 * e(np.array(math.sin(a))), z), float)
        s = q.uniform(.030, .055)
        out.append(B.at(B.turned([(-s, 0), (-s * .7, s * .7), (0, s), (s * .7, s * .7), (s, 0)], (0, 0, 0), 'x', 12), tuple(c)))
    return join(out)


def magazine():
    v = V.vol((-7.9, -3.2), (-1.05, 1.05), (-12.15, -1.0), .025)
    ln = lambda x0, x1, a, b: [(MX(a) + x0, a), (MX(a) + x1, a), (MX(b) + x1, b), (MX(b) + x0, b)]
    v.add(v.plate(fil(ln(-1.44, 1.44, -1.14, -12.1), (.10, .40, .1, .1)), .90, r=.17))
    v.cut(v.plate(ln(-1.32, 1.32, -1.36, -11.6), .81, r=.32))
    v.cut(v.box((-9, 9), (-.385, .385), (-1.9, 0)), r=.03)
    v.cut(v.box((-3.72, 0), (-3, 3), (-1.82, 0)), r=.05)
    for y, z in ROUNDS[1:]:
        v.cut(full(v, np.minimum(.385 - np.hypot(v.X - (MX(z) - .05), v.Z - z), np.sign(y) * v.Y - .5)), r=.03)
    for sg in (1, -1):                              # three ribs pressed in below, where there is only spring
        for z in (-8.9, -9.7, -10.5):
            v.cut(v.capsule((MX(z) - .80, sg * .985, z), (MX(z) + .80, sg * .985, z), .15), r=.04)
    return v.mesh()


def follower():
    """Red, under the last round."""
    z = ROUNDS[-1][1] - .62
    v = V.vol((-7.6, -4.0), (-.9, .9), (z - 1.2, z + .4), .03)
    v.add(v.box((MX(z) - 1.22, MX(z) + 1.22), (-.74, .74), (z - .95, z + .10), r=.12))
    return v.mesh()


def build():
    V.ROUGH = 1.0                                   # (its roughness is in V.vol, above)
    out = dict(slide=with_last(V.slide, flutes), reddots=V.reddots(), extractor=V.extractor(), loaded=V.loaded(), sights=V.sights(), dots=V.dots(), barrel=with_last(V.barrel, ports), rod=V.rod(), spring=V.spring(), frame=V.frame(),
               trigger=V.trigger(), bar=V.bar(), takedown=V.takedown(), hammer=V.hammer(), stop=V.stop(), button=V.button(), safety=V.safety(), gripl=grip(1), gripr=grip(-1), screws=screws(), weld=weld(), magazine=magazine(), follower=follower(), base=V.base())
    out['cbrass'], out['clead'] = V.round_at(V.BREECH + .02, 0, 0)
    for k, (y, z) in enumerate(ROUNDS, 1):
        out['brass%d' % k], out['lead%d' % k] = V.round_at(MX(z) - 1.26, y, z)
    return {n: ((v * K).astype(np.float32), f, c) for n, (v, f, c) in out.items()}


MADE = dict(slide=('blued', 60000), reddots=('red_paint', 700), extractor=('blued', 1500), loaded=('red_paint', 260), sights=('blued', 4500), dots=('white_paint', 420), barrel=('steel', 25000), rod=('steel', 1600), spring=('steel', 3600),
            frame=('blued', 56000), trigger=('blued', 4500), bar=('steel', 4000), takedown=('blued', 2600), hammer=('blued', 7000), stop=('blued', 7000), button=('steel', 4000), safety=('blued', 9000),
            gripl=('ebonite', 40000), gripr=('ebonite', 40000), screws=('steel', 5000), weld=('steel', 6000), magazine=('blued', 18000), follower=('red_paint', 900), base=('blued', 3500),
            cbrass=('brass', 1100), clead=('copper', 700), **{'brass%d' % k: ('brass', 700) for k in range(1, N + 1)}, **{'lead%d' % k: ('copper', 420) for k in range(1, N + 1)})

# ---- in the game: grown by K, as the parts are
G = lambda p: tuple(float(q) * K for q in p)
MUZZLE, HAMMER, FALL, STOP, LIFT, BUTTON, PUSH, SAFE, TURN = V.MUZZLE * K, G(V.HAMMER), V.FALL, G(V.STOP), V.LIFT, G(V.BUTTON), G(V.PUSH), G(V.SAFE), V.TURN
MOUNTS = {k: (G(at), on) for k, (at, on) in V.MOUNTS.items() if k != 'stock'}
_I = [1, 0, 0, 0, 1, 0, 0, 0, 1]
_at = lambda k: np.array([MX(ROUNDS[k][1]) - 1.26, *ROUNDS[k]])
SAME = {'%s%d' % (n, k + 1): ['%s1' % n, _I, ((_at(k) - _at(0)) * K).tolist()] for n in ('brass', 'lead') for k in range(1, N)}


def dim(part, p):
    if part == 'follower':
        return np.full(len(p), .4)
    return V.dim(part, p / K)


if __name__ == '__main__':
    import time
    ROUGH = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    t = time.time()
    json.dump(dict(parts=MADE, pack='plain', sky='gun', same=SAME), open(os.path.join(HERE, 'weapon.json'), 'w'))
    save(os.path.join(HERE, 'parts.npz'), build())
    print('%.0f s' % (time.time() - t))
