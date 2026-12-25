"""Weapons of Saturn's Chain Saw, forged, in sections.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

Its drawings: SLCEC0 (from behind: a silver tube of a handle right over it, bent down at the right into a black joint; a grey panel with slots at the left; a wide black bar with bright teeth both sides of it), SAWNA0 (a black engine,
square-shouldered, a bright rod), CSAWZ0 (from the side: round behind, a red button on top, four slots, the hoop, a long black bar). Sizes: a felling saw with a 45 cm bar, 84 cm over all.
x = 0 at the trigger, z = 0 along the middle of the bar, y to its left, cm. The chain is Vanilla's, link for link (examples/vanilla/chainsaw_forged/weapon.py, link()): sixty-three of them, on this saw's own way round.

Its pieces: `barrel` is the bar, `front` the handle over it, `stock` its exhaust.
What is its own and why:
  engine     red hot behind its slots and holes: black outside, and what is in there wants out.
  fuel       a slip of glass in the tank, and red in the glass.
  spanner    the cover is cracked across, and the spanner that was lying nearest is welded over the crack.
No words on it. It eats nothing, so it has no counter."""
import importlib.util
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import hangs  # noqa: E402
import sections  # noqa: E402
from forge2.forged.kit import bin as B  # noqa: E402
from forge2.forged.kit.solids import join, spline, turned  # noqa: E402
from shapes import ROUGH, both, facets, fat, fil, full, hole, holes, knurl, lathe, line_round, octagon, rounded, ss, vol  # noqa: E402

_s = importlib.util.spec_from_file_location('vanilla_saw', os.path.join(HERE, '..', '..', 'vanilla', 'chainsaw_forged', 'weapon.py'))
V_ = importlib.util.module_from_spec(_s)
_s.loader.exec_module(V_)

COUNTER = None                                                                     # it eats nothing
R, X1, X2 = 4.6, 17.0, 64.0
V_.R = R
HW = 4.5
J = 23.4                                         # where the bar goes in
HX = 14.2                                        # the hoop
AT = dict(barrel=(J, 0, 0), front=(HX, 0, 0), stock=(18.2, -HW, 4.6))
_nose = [(X2 + R * math.cos(a), R * math.sin(a)) for a in np.radians(np.linspace(90, -90, 25))]
_back = [(X1 + R * math.cos(a), R * math.sin(a)) for a in np.radians(np.linspace(-90, -270, 25))]
LOOP = [(X1, R)] + _nose + _back[:-1]
CORD = (3.7, 2.95, 1.2)                          # the middle of the T: on its back, left of his hand
KNOB = CORD


def along(s_):
    p = np.array(LOOP)
    d = np.roll(p, -1, 0) - p
    l = np.linalg.norm(d, axis=1)
    c = np.r_[0, np.cumsum(l)]
    s_ = s_ % c[-1]
    j = min(len(p) - 1, np.searchsorted(c, s_, 'right') - 1)
    at = p[j] + d[j] * ((s_ - c[j]) / l[j])
    if at[0] > X2 + 1e-6 or at[0] < X1 - 1e-6:
        o = at - ((X2 if at[0] > X2 else X1), 0)
        w = np.array([o[1], -o[0]]) / np.hypot(*o)
    else:
        w = np.array([1.0 if at[1] > 0 else -1.0, 0])
    return at, w, c[-1]


TOTAL = along(0)[2]
LINKS = 63
PITCH = TOTAL / LINKS


def placed(i):
    at, w, _ = along(i * PITCH)
    c, s = w
    return np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]]), np.array([at[0], 0, at[1]])


# ================================================================ the body
CASE = [(4.0, -3.6), (3.9, 3.2), (5.2, 7.4), (8.6, 9.7), (17.6, 9.7), (21.4, 7.6), (22.4, 4.4), (22.4, -5.6), (19.6, -7.4), (6.4, -7.4)]


def tunnel(v, top=1.25, back=1.0):
    """Where the bar and its chain go: cut out of whatever is round them."""
    d = v.map(lambda x, z: np.where(x < X1, R + top - np.hypot(X1 - x, z), R + top - np.abs(z)))
    v.cut(full(v, np.minimum(d[:, None, :], .80 - np.abs(v.Y))), .06)


PANEL = [(6.6, 6.6), (15.2, 6.6), (15.2, .8), (13.6, -.9), (6.6, -.9)]


def casing():
    """Black, square-shouldered, round behind."""
    v = vol((3.6, 22.8), (-HW - .7, HW + .7), (-7.8, 10.3), .044)
    d = v.side(fil(CASE, (1.2, 1.6, 2.2, 2.2, 1.6, 1.6, .5, .5, 1.6, 1.2)))
    v.add(v.plate(d, (HW - 1.0 + 1.0 * np.sqrt(np.clip(1 - (1 - np.clip(d / 1.8, 0, 1)) ** 2.4, 0, 1))).astype(np.float32), r=.25))
    v.cut(full(v, np.minimum(.10 - np.abs(d + .0)[:, None, :], .06 - np.abs(v.Y))), .03)
    for s in both:
        e = v.side(fil(PANEL, .5))
        v.cut(full(v, np.minimum(e[:, None, :] + .10, s * v.Y - (HW - .16))), .05)
    e = v.side(fil(PANEL, .5))
    v.cut(full(v, np.minimum(e[:, None, :] - .55, np.minimum(HW - .1 - np.abs(v.Y), np.abs(v.Y) - 1.5))), .1)      # hollow behind the slots: the engine
    v.cut(full(v, np.minimum(np.minimum(np.minimum(v.X - 7.2, 16.4 - v.X), 3.6 - np.abs(v.Y)), np.minimum(8.9 - v.Z, v.Z - .2)) - 0) if False else full(v, np.minimum(np.minimum(np.minimum(v.X - 7.4, 14.6 - v.X), 3.3 - np.abs(v.Y)), np.minimum(8.75 - v.Z, v.Z - 5.2))), .1)
    for i in range(3):                                                                             # the set's holes, along its top
        for s in both:
            v.cut(v.capsule((8.6 + i * 2.35, s * 1.55, 6), (8.6 + i * 2.35, s * 1.55, 20), .74), .11)
    for i in range(5):                                                                             # ribs down its front shoulder
        x = 16.4 + i * .92
        for s in both:
            v.cut(full(v, np.minimum(np.minimum(.22 - np.abs(v.X - np.float32(x)), s * v.Y - (HW - .22)), np.minimum(v.Z - 1.6, 6.2 - v.Z))), .05)
    for s in both:
        v.add(v.rody(19.0, -2.6, 2.35, *sorted((s * 3.6, s * (HW + .22))), .16), .12)                 # what the bar is bolted by
        v.cut(full(v, np.minimum(.07 - np.abs(np.hypot(v.X - 19.0, v.Z + 2.6) - np.float32(1.98)), s * v.Y - (HW + .12))), .02)
    tunnel(v)
    v.cut(v.box((20.0, 30), (-1.9, 1.9), (-9, -4.6), .3), .12)                                          # where it throws the dust
    v.cut(v.rodx(CORD[1], CORD[2], 1.62, -9, 4.35), .08), v.cut(v.rodx(CORD[1], CORD[2], .36, -9, 9), .03)
    P = [(8.2, -6.9), (9.6, -5.2), (9.0, -3.9), (10.8, -2.8), (10.3, -1.6)]                             # cracked, under the spanner
    for a, b in zip(P, P[1:]):
        v.cut(v.capsule((a[0], HW, a[1]), (b[0], HW, b[1]), .10))
    return v.mesh()


def panels():
    """Grey, one a side, four slots in each: CSAWZ0's."""
    v = vol((6.2, 15.6), (HW - .5, HW + .5), (-1.3, 7.0), .030)
    d = v.side(fil(PANEL, .45))
    v.add(v.plate(d, (.10 + .26 * np.clip(d / .4, 0, 1)).astype(np.float32), r=.05, y=HW))
    for i in range(4):
        v.cut(v.box((7.7 + i * 1.75, 8.75 + i * 1.75), (-9, 9), (.55, 5.4), .32), .07)
    v.cut(full(v, np.minimum(.05 - np.abs(d - .42)[:, None, :], v.Y - HW - .26)), .02)
    m = v.mesh()
    b = [B.at(B.at(B.screw(.26, 'slot', a), (x, -HW - .33, z)), mirror=q) for x, z, a in ((7.15, 6.1, 20), (14.65, 6.1, 70), (14.6, .95, 45), (7.15, -.4, 0)) for q in (True, False)]
    return join([m, B.at(m, mirror=True)]), join(b)


def engine():
    """Its cylinder, finned, red with heat."""
    v = vol((7.2, 15.0), (-3.5, 3.5), (-1.2, 8.6), .050)
    v.add(v.box((8.6, 13.6), (-2.3, 2.3), (-1.0, 8.5), .8))
    for i in range(8):
        z = -.5 + i * 1.18
        v.add(v.box((7.7, 14.4), (-3.25, 3.25), (z - .22, z + .22), .16), .05)
    v.cut(full(v, .82 - np.maximum(np.abs(v.Y), -9)) if False else full(v, np.minimum(.82 - np.abs(v.Y), 6.2 - v.Z)))
    return v.mesh()


def guide():
    """The end of the way in, that the bar pushes up against."""
    v = vol((X1 - 1.6, J - .8), (-.45, .45), (-R, R), .036)
    d = v.map(lambda x, z: np.minimum(R - .42 - np.abs(z), np.minimum(x - X1 + 1.4, J - .95 - x)))
    v.add(v.plate(np.asarray(d, np.float32), .24, r=.05))
    return v.mesh()


def dogs():
    """Teeth that hold the work while the chain eats it."""
    v = vol((21.9, 25.2), (-2.6, 2.6), (-5.6, 4.9), .032)
    L = [(22.0, 4.5)]
    for z in (3.4, .4, -2.6):
        L += [(22.7, z + 1.1), (23.5, z + .55), (24.9, z + .2), (23.7, z - .6), (22.7, z - 1.1)]
    d = v.side(L + [(22.0, -4.9)])
    for y in (1.65, -1.65):
        v.add(v.plate(d, .24, r=.07, y=y))
    return v.mesh()


HANDLE = [(6.0, 8.8), (3.4, 9.0), (-8.6, 6.2), (-11.6, 4.0), (-12.4, .4), (-11.0, -3.6), (-7.0, -5.6), (6.6, -6.4), (6.6, -3.6), (-5.8, -2.6), (-8.0, -1.6), (-8.8, .6), (-8.0, 2.5), (-6.0, 3.5), (3.4, 5.6), (6.0, 5.4)]


def handle():
    """The loop behind: rubber where he holds it, ringed."""
    v = vol((-12.8, 6.4), (-2.1, 2.1), (-6.8, 9.4), .040)
    H = fil(HANDLE, (.1, 1.2, 1.5, 2.4, 2.4, 2.4, 1.5, .1, .1, 1.5, 1.2, 1.4, 1.4, 1.4, 1.0, .1), 10)
    d = v.side(H)
    t = 1 - np.clip(d / 1.5, 0, 1)
    h = (1.62 * (.35 + .65 * np.sqrt(np.clip(1 - t ** 2.2, 0, 1)))).astype(np.float32)
    v.add(v.plate(d, h, r=.12))
    u = (v.x[:, None] * .974 + v.z[None, :] * .227)                                                      # along the bar he holds
    f = np.abs((u / .82 + .5) % 1 - .5) * .82
    m = np.minimum(np.minimum(.17 - f, np.minimum(u + 6.2, 2.4 - u)), (v.z[None, :] - 2.6) + 0 * u).astype(np.float32)
    e = (-d).astype(np.float32)[:, None, :]
    v.cut(full(v, np.minimum(m[:, None, :], np.maximum(np.abs(v.Y) - h[:, None, :], e) + .17)), .07)
    v.cut(full(v, np.minimum(np.minimum(.6 - np.abs(v.Y), np.minimum(v.X + .9, 1.9 - v.X)), np.minimum(7.4 - v.Z, v.Z - 4.0))), .06)      # the trigger's slot
    v.cut(full(v, np.minimum(.05 - np.abs(d)[:, None, :], .05 - np.abs(v.Y))), .02)
    holes(v, [(-6.2 + i * 2.6, -4.15 - i * .16) for i in range(4)], .62, lip=.11)
    return v.mesh()


def trigger():
    v = vol((-1.8, 2.2), (-.6, .6), (2.6, 7.3), .018)
    p = spline([(.3, 7.1), (.0, 6.0), (.05, 5.0), (.45, 4.0), (1.05, 3.3)], 12)
    v.add(v.plate(p, .48, r=.14, width=np.interp(np.linspace(0, 1, len(p)), [0, .35, 1], [1.0, .74, .44])))
    for y in (-.2, 0, .2):
        v.cut(v.plate(p - (.36, 0), .034, r=0, y=y, width=.12), .015)
    return v.mesh()


def button():
    """The red one."""
    b = B.at(B.at(turned([(0, 0), (0, 1.25), (.22, 1.25), (.30, 1.15), (.30, .95), (0.3, 0)], (0, 0, 0), 'x', 32), (0, 0, 0), (0, -90, 0)), (6.1, 0, 8.62))
    r = B.at(B.at(turned([(.2, 0), (.2, .82), (.72, .80), (.86, .62), (.92, .3), (.93, 0)], (0, 0, 0), 'x', 32), (0, 0, 0), (0, -90, 0)), (6.1, 0, 8.62))
    q = lambda p: ((p[0] - (6.1, 0, 8.62)) @ np.array([(.86, 0, .51), (0, 1, 0), (-.51, 0, .86)]) + (6.05, 0, 8.55), p[1], p[2])
    return tuple([q(b)[0].astype(np.float32), b[1], b[2]]), tuple([q(r)[0].astype(np.float32), r[1], r[2]])


def starter():
    x, y, z = CORD
    v = vol((3.2, 5.2), (y - 1.75, y + 1.75), (z - 1.75, z + 1.75), .026)
    v.add(v.rodx(y, z, 1.55, 3.95, 5.0, .08)), v.add(v.rodx(y, z, 1.05, 3.72, 5.0, .1), .1)
    v.cut(v.rodx(y, z, .34, -9, 9), .05), v.cut(v.rodx(y, z, .72, -9, 3.86), .08)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        v.cut(v.rodx(y + 1.28 * math.sin(a), z + 1.28 * math.cos(a), .15, -9, 4.1), .02)
    return v.mesh()


def pull():
    """The T his other hand yanks."""
    x, y, z = CORD
    v = vol((x - 1.5, x + .3), (y - 2.1, y + 2.1), (z - .8, z + .8), .024)
    w = v.Z - np.float32(z)
    q = v.Y - np.float32(y)
    r = .50 + .10 * np.cos(np.clip(q / 1.8, -1, 1) * math.pi)
    v.add(v.meet(full(v, r - np.hypot(v.X - np.float32(x - .62), w)), full(v, 1.95 - np.abs(q)), .28))
    v.add(v.rodx(y, z, .46, x - .7, x + .1, .06), .16)
    for i in range(-3, 4):
        if i:
            v.cut(full(v, np.minimum(.07 - np.abs(q - np.float32(i * .46)), np.hypot(v.X - np.float32(x - .62), w) - (r - .07))), .03)
    v.cut(v.rodx(y, z, .26, -9, x - .95), .05)
    return v.mesh()


def cord():
    """Three strands, oily; as long as the yank."""
    x, y, z = CORD
    t = np.linspace(0, 1, 230)
    out = []
    for k in range(3):
        a = 2 * math.pi * (16 * t + k / 3)
        out.append(B.tube(np.c_[x - .4 + 17.2 * t, y + .092 * np.sin(a), z + .092 * np.cos(a)], .088, 7))
    return join(out)


def tank():
    """The slip of glass low on its left, and red in it; two caps on top of the shoulders, screwed."""
    v = vol((11.6, 18.4), (HW - .4, HW + .5), (-6.5, -4.2), .028)
    v.add(v.box((12.0, 18.0), (HW - .3, HW + .30), (-6.15, -4.55), .22))
    v.cut(v.box((12.55, 17.45), (HW + .10, 9), (-5.72, -4.98), .30), .06)
    g = vol((12.4, 17.6), (HW - .2, HW + .3), (-5.9, -4.8), .026)
    g.add(g.box((12.5, 17.5), (HW - .1, HW + .18), (-5.76, -4.94), .30))
    c = vol((-1.9, 1.9), (-1.9, 1.9), (-.3, 1.2), .030)
    a = np.arctan2(c.X, c.Y)
    r = np.hypot(c.X, c.Y)
    c.add(c.meet(full(c, 1.45 - .10 * (np.cos(12 * a) > .2) - r), full(c, np.minimum(c.Z + .2, .85 - c.Z)), .14))
    c.add(full(c, np.minimum(np.minimum(.24 - np.abs(c.X), 1.2 - np.abs(c.Y)), np.minimum(1.08 - c.Z, c.Z))), .10)
    m = c.mesh()
    R_ = B.at(m, (0, 0, 0), (-90, 0, 0))
    return v.mesh(), g.mesh(), join([B.at(R_, (6.9, HW - .10, -4.7))])


def spanner():
    """The nearest thing to hand, welded on across the crack."""
    v = vol((5.0, 16.8), (HW - .2, HW + 1.0), (-6.2, .4), .030)
    a = math.radians(-13)
    c, s = math.cos(a), math.sin(a)
    u = (v.X - 10.6) * np.float32(c) + (v.Z + 3.1) * np.float32(s)
    w = -(v.X - 10.6) * np.float32(s) + (v.Z + 3.1) * np.float32(c)
    y = v.Y
    sh = np.minimum(np.minimum(.62 - np.abs(w), 4.2 - np.abs(u)), .24 - np.abs(y - (HW + .30)))
    v.add(full(v, sh))
    v.add(full(v, np.minimum(1.32 - np.hypot(u + 4.2, w), .30 - np.abs(y - (HW + .30)))), .2)
    k = np.maximum(np.maximum(np.abs(u + 4.2), np.abs((u + 4.2) * .5 + w * .866)), np.abs((u + 4.2) * .5 - w * .866))
    v.cut(full(v, .74 - k), .05)
    v.add(full(v, np.minimum(1.42 - np.hypot(u - 4.5, w), .30 - np.abs(y - (HW + .30)))), .2)
    t = math.radians(15)
    p, q = (u - 4.5) * np.float32(math.cos(t)) + w * np.float32(math.sin(t)), -(u - 4.5) * np.float32(math.sin(t)) + w * np.float32(math.cos(t))
    v.cut(full(v, np.minimum(.66 - np.abs(q), p + .45)), .06)
    v.cut(full(v, np.minimum(np.minimum(.30 - np.abs(w), 2.7 - np.abs(u)), y - (HW + .45))), .05)
    b = []                                                                                          # the bead: a row of little puddles
    rng = np.random.default_rng(3)
    for e in (-1, 1):
        for i in range(9):
            uu = -2.6 + i * .60 + rng.uniform(-.05, .05)
            ww = e * .70
            X_, Z_ = 10.6 + uu * c - ww * s, -3.1 + uu * s + ww * c
            v.add(full(v, .30 - np.sqrt((v.X - np.float32(X_)) ** 2 + (v.Z - np.float32(Z_)) ** 2 + ((y - (HW + .06)) * 1.25) ** 2)), .10)
    return v.mesh()


def nuts():
    out = []
    for x, z in ((18.0, -2.6), (20.0, -2.6)):
        for q in (False, True):
            n = turned([(0, 0), (0, .78), (.50, .78), (.62, .62), (.62, .36), (1.0, .34), (1.06, .26), (1.06, 0)], (0, 0, 0), 'x', 6)
            P = np.c_[n[0][:, 1] + x, -(HW + .20 + n[0][:, 0]), n[0][:, 2] + z].astype(np.float32)
            m = (P, n[1], n[2])
            out.append(B.at(m, mirror=True) if q else m)
    out += [B.both(B.screw(.36, 'hex', 20 * x), (x, -HW + .02, z)) for x, z in ((5.6, 2.2), (6.8, -5.6), (20.9, 6.0))]
    return join(out)


def body():
    p, ps = panels()
    b, r = button()
    tk, fuel, cap = tank()
    out = dict(casing=casing(), panel=p, pscrews=ps, engine=engine(), guide=guide(), dogs=dogs(), handle=handle(), trigger=trigger(), collar=b, button=r, starter=starter(), pull=pull(), cord=cord(), tank=tk, fuel=fuel, cap=cap, spanner=spanner(), nuts=nuts())
    V_.ROUGH = ROUGH[0]
    two = [V_.link(1), V_.link(-1)]
    for i in range(LINKS):
        M, t = placed(i)
        v, f, c = two[i % 2]
        out['link%d' % i] = ((v @ M.T + t).astype(np.float32), f, c)
    return out


# ================================================================ bars
def bar_(cutting=None, thick=.27):
    v = vol((J - 1.0, X2 + R), (-.40, .40), (-R, R), .030)
    r = R - .42
    d = v.map(lambda x, z: np.where(x > X2, r - np.hypot(x - X2, z), r - np.abs(z)) + .02 * np.sin(x * .9) * np.sin(x * .37 + 1) * (np.abs(z) > 2))
    d = np.minimum(d, v.map(lambda x, z: x - (J - .85)))
    v.add(v.plate(np.asarray(d, np.float32), thick, r=.05))
    v.cut(full(v, np.minimum((.95 - d)[:, None, :], .095 - np.abs(v.Y))))                                 # the groove the chain runs in
    v.cut(full(v, np.minimum(np.minimum(.05 - np.abs(d - 1.15)[:, None, :], np.abs(v.Y) - np.float32(thick - .06)), v.X - J - 1)), .02)
    hub = np.hypot(v.X - np.float32(X2 + .6), v.Z)
    v.cut(full(v, np.minimum(np.abs(v.Y) - np.float32(thick - .06), np.minimum(1.62 - hub, hub - 1.42))), .03)
    if cutting:
        cutting(v)
    return v


def noserivets(y=.27):
    out = [B.both(B.screw(.40, 'pin'), (X2 + .6, -y, 0))]
    for i in range(6):
        a = math.radians(60 * i + 8)
        out.append(B.both(B.screw(.22, 'rivet'), (X2 + .6 + .95 * math.cos(a), -y, .95 * math.sin(a))))
    return join(out)


def barrel():
    """Its own: wide, black, three small holes toward the end of it."""
    def c(v):
        holes(v, [(48.5, 0), (52.0, 0), (55.5, 0)], .58, lip=.06)
        v.cut(v.box((27.0, 43.0), (.20, 9), (-1.1, 1.1), .9) if False else full(v, np.minimum(np.abs(v.Y) - .20, 1.05 - np.hypot(np.maximum(np.abs(v.X - 35.0) - 7.6, 0), v.Z))), .04)
    return dict(bar=bar_(c).mesh(), rivets=noserivets())


def barrel_holes():
    """More hole than bar: a row of great round ones with small ones between, and the light comes through."""
    def c(v):
        holes(v, [(28.4 + i * 5.1, 0) for i in range(7)], 1.95, lip=.08)
        holes(v, [(30.95 + i * 5.1, s * 2.15) for i in range(6) for s in both], .52, lip=.05)
    return dict(bar=bar_(c).mesh(), rivets=noserivets())


def barrel_tusk():
    """Six steel tusks bolted across its two faces, raked back: what the chain opens, they keep open."""
    b = bar_(None)
    t = []
    for i in range(6):
        x = 30.0 + i * 5.2
        v = vol((-2.6, 2.6), (.1, 2.7), (-1.3, 1.3), .034)
        f = lambda y: (y - .2) / 2.3
        q = np.clip(f(v.Y), 0, 1)
        cx = -1.3 + 0 * v.Y - 0.9 * q ** 1.4
        w = 1.15 * (1 - q) ** .8 + .04
        h = 1.05 * (1 - q) ** .8 + .04
        v.add(full(v, np.minimum(np.minimum((1 - np.hypot((v.X - cx - .9) / w, v.Z / h)) * np.minimum(w, h), v.Y - .24), 2.45 - v.Y)))
        v.add(v.box((-1.9, 1.3), (.22, .52), (-1.15, 1.15), .12), .15)
        m = B.at(v.mesh(), (x, 0, 0))
        t += [m, B.at(m, mirror=True)]
    bl = join([B.both(B.screw(.30, 'hex', 25 * i), (31.05 + i * 5.2 - .25, -.55, s * .0)) for i in range(6) for s in (1,)])
    return dict(bar=b.mesh(), rivets=noserivets(), tusks=join(t), tbolts=bl)


# ================================================================ the handle over it
def shoe(v, s):
    """A foot on the casing's flank, two bolts."""
    v.add(v.box((HX - 1.9, HX + 1.9), sorted((s * (HW + .02), s * (HW + .85))), (-5.9, -2.0), .30), .1)


def shoebolts():
    return join([B.both(B.screw(.44, 'hex', 30 * x), (HX + x, -HW - .90, z)) for x, z in ((-1.05, -5.1), (1.05, -2.8))])


def tube_path(P, r, n=12, m=20):
    return B.tube(spline(P, n), r, m)


def front():
    """The drawing's: silver tube, up one side, over, and down into a black rubber joint at the right."""
    P = [(HX, HW + 1.0, -3.6), (HX + .1, HW + 1.7, 1.0), (HX + .3, HW + 1.9, 7.2), (HX + .5, HW + .2, 12.4), (HX + .5, 1.8, 14.6), (HX + .5, -2.4, 14.6), (HX + .5, -HW - .6, 12.6), (HX + .3, -HW - 2.0, 8.2), (HX + .1, -HW - 1.9, 3.4)]
    t = tube_path(P, 1.12)
    v = vol((HX - 2.4, HX + 2.4), (-HW - 4.0, HW + 3.0), (-6.4, 5.8), .044)
    shoe(v, 1), shoe(v, -1)
    v.add(full(v, 1.5 - np.hypot(v.X - np.float32(HX), v.Y - np.float32(HW + 1.05)) - 9 * np.maximum(np.abs(v.Z + 3.6) - 1.2, 0)), .25)
    v.add(v.capsule((HX, -HW - .9, -3.7), (HX, -HW - 1.7, -.4), 1.05), .25)
    j = vol((HX - 2.0, HX + 2.2), (-HW - 3.9, -HW + .2), (-1.4, 4.6), .034)                               # the joint: rubber, ringed
    c = np.array([(HX, -HW - 1.55, -.9), (HX + .1, -HW - 1.95, 3.9)])
    d = (c[1] - c[0]) / np.linalg.norm(c[1] - c[0])
    a = (j.X - np.float32(c[0][0])) * np.float32(d[0]) + (j.Y - np.float32(c[0][1])) * np.float32(d[1]) + (j.Z - np.float32(c[0][2])) * np.float32(d[2])
    r = np.sqrt(np.maximum((j.X - np.float32(c[0][0])) ** 2 + (j.Y - np.float32(c[0][1])) ** 2 + (j.Z - np.float32(c[0][2])) ** 2 - a ** 2, 0))
    j.add(j.meet(full(j, 1.55 + .18 * np.cos(a * 5.6) - r), full(j, np.minimum(a, 4.8 - a)), .2))
    b = join([turned([(q, 1.10), (q, 1.24), (q + .5, 1.24), (q + .5, 1.10)], (0, 0, 0), 'x', 24) for q in ()]) if False else None
    k = []
    for y0, y1 in ((-2.9, 3.1),):                                                                    # knurled where the hand goes
        w = vol((HX - 1.0, HX + 2.0), (y0 - .1, y1 + .1), (13.0, 16.2), .030)
        rr = np.hypot(w.X - np.float32(HX + .5), w.Z - 14.62 + .020 * (w.Y - .1) ** 2)
        an = np.arctan2(w.X - np.float32(HX + .5), w.Z - 14.62)
        w.add(w.meet(full(w, 1.24 - rr), full(w, np.minimum(w.Y - np.float32(y0), np.float32(y1) - w.Y)), .08))
        w.cut(full(w, np.minimum(np.minimum(.075 - np.abs(((an / (2 * math.pi) * 20 + w.Y * .8) % 1) - .5) * .39, rr - 1.15), 2.85 - np.abs(w.Y - .1))), .03)
        w.cut(full(w, np.minimum(np.minimum(.075 - np.abs(((an / (2 * math.pi) * 20 - w.Y * .8) % 1) - .5) * .39, rr - 1.15), 2.85 - np.abs(w.Y - .1))), .03)
        k.append(w.mesh())
    return dict(shoes=v.mesh(), tube=t, joint=j.mesh(), knurl=join(k), shoebolts=shoebolts())


def front_guard():
    """A square hoop with a plate of steel before the knuckles, holed; red leather on the bar."""
    P = [(HX, HW + 1.0, -3.8), (HX, HW + 1.9, 2.0), (HX, HW + 1.9, 12.2), (HX, HW - .4, 14.4), (HX, -HW + .4, 14.4), (HX, -HW - 1.9, 12.2), (HX, -HW - 1.9, 2.0), (HX, -HW - 1.0, -3.8)]
    t = B.tube(fil3(P, 1.7), 1.02, 20)
    v = vol((HX - 2.4, HX + 2.4), (-HW - 3.2, HW + 3.2), (-6.4, -.4), .044)
    for s in both:
        shoe(v, s), v.add(full(v, 1.42 - np.hypot(v.X - np.float32(HX), v.Y - np.float32(s * (HW + 1.05))) - 9 * np.maximum(np.abs(v.Z + 3.4) - 1.6, 0)), .25)
    g = vol((HX + 1.6, HX + 7.4), (-HW - 2.6, HW + 2.6), (8.0, 17.4), .046)
    sx = np.interp(g.z, [8, 11, 14, 17.4], [HX + 2.6, HX + 4.0, HX + 4.6, HX + 6.4]).astype(np.float32)[None, None, :]
    sec = np.minimum(np.minimum(HW + 2.0 - np.abs(g.Y), g.Z - 9.0), np.minimum(17.0 - g.Z, (HW + 2.0 + 17.0 - 2.2 - np.abs(g.Y) - g.Z) * .7071))
    g.add(g.meet(full(g, .30 - np.abs(g.X - sx)), full(g, sec), .12))
    for i in range(4):
        for j in range(2):
            y, z = -4.35 + i * 2.9, 11.0 + j * 3.4
            g.cut(full(g, 1.02 - np.hypot(g.Y - np.float32(y), g.Z - np.float32(z))), .12)
    for s in both:
        g.add(full(g, np.minimum(np.minimum(.42 - np.abs(g.Y - np.float32(s * (HW + 1.6))), sx - g.X + .2), np.minimum(g.X - np.float32(HX + 1.6), .9 - np.abs(g.Z - 10.2)))), .15)
    w = []
    for y in np.linspace(-3.0, 3.0, 13):
        a = np.linspace(0, 2 * math.pi, 28, endpoint=False)
        w.append(B.tube(np.c_[HX + 1.12 * np.cos(a), y + .12 * np.cos(a), 14.4 + 1.12 * np.sin(a)], .29, 8, close=True))
    return dict(shoes=v.mesh(), tube=t, guard=g.mesh(), wrap=join(w), shoebolts=shoebolts())


def fil3(P, r, n=8):
    """A line in space with its corners rounded."""
    P = [np.array(p, float) for p in P]
    out = [P[0]]
    for a, p, b in zip(P, P[1:], P[2:]):
        u, w = a - p, b - p
        k = min(r, np.linalg.norm(u) * .48, np.linalg.norm(w) * .48)
        s, e = p + u / np.linalg.norm(u) * k, p + w / np.linalg.norm(w) * k
        out += [(1 - t) ** 2 * s + 2 * t * (1 - t) * p + t * t * e for t in np.linspace(0, 1, n)]
    return np.array(out + [P[-1]])


def front_horns():
    """A motorcycle's: a stem out of the shoulders and two horns with black grips, swept back."""
    v = vol((HX - 2.6, HX + 2.6), (-HW - 1.2, HW + 1.2), (-6.4, 13.6), .046)
    for s in both:
        shoe(v, s)
        q = fil3([(HX, s * (HW + .45), -4.0), (HX, s * (HW + .55), 8.8), (HX, s * 1.6, 11.6)], 2.0)
        for a, b in zip(q, q[1:]):
            v.add(v.capsule(a, b, .74), .1)
    v.add(v.box((HX - 1.5, HX + 1.5), (-2.4, 2.4), (10.9, 13.2), .45), .3)
    v.cut(full(v, np.minimum(.08 - np.abs(v.Z - 12.2), 9)), .03)
    P = [(HX - 4.6, 11.4, 13.4), (HX - 1.6, 7.2, 14.2), (HX, 3.4, 12.6), (HX, 0, 12.2), (HX, -3.4, 12.6), (HX - 1.6, -7.2, 14.2), (HX - 4.6, -11.4, 13.4)]
    t = tube_path(P, .86)
    g = []
    for s in both:
        a, b = np.array((HX - 1.9, s * 7.5, 14.18)), np.array((HX - 5.0, s * 11.9, 13.3))
        d = (b - a) / np.linalg.norm(b - a)
        n = 9
        q = np.linspace(0, 1, 60)
        g.append(B.tube(a + (b - a) * q[:, None], 1.28 + .13 * np.cos(q * n * 2 * math.pi), 20))
    bl = [B.at(B.at(B.screw(.36, 'hex', 20), (0, 0, 0), (-90, 0, 0)), (HX + x, y, 13.22)) for x in (-.95, .95) for y in (-1.8, 1.8)]
    return dict(shoes=v.mesh(), tube=t, grips=join(g), shoebolts=join([shoebolts()] + bl))


# ================================================================ its exhaust, on the right
EX = AT['stock']


def flange(v):
    x, y, z = EX
    v.add(v.box((x - 2.0, x + 2.0), (y - .55, y - .01), (z - 1.8, z + 1.8), .22))


def exbolts():
    x, y, z = EX
    return join([B.at(B.screw(.34, 'hex', 25 * k), (x + a, y - .60, z + b)) for k, (a, b) in enumerate(((-1.45, -1.25), (1.45, 1.25), (-1.45, 1.25), (1.45, -1.25)))])


def stock():
    """A grey box, dented, louvred at the front."""
    x, y, z = EX
    v = vol((x - 3.4, x + 5.0), (y - 4.0, y + .1), (z - 3.2, z + 3.2), .040)
    flange(v)
    v.add(v.box((x - 3.0, x + 4.6), (y - 3.5, y - .5), (z - 2.7, z + 2.6), .55), .15)
    for i in range(4):
        v.add(v.box((x - 2.3 + i * 1.65, x - 1.8 + i * 1.65), (y - 3.68, y - 1.0), (z - 2.85, z + 2.75), .25), .12)
    v.cut(v.box((x - 2.6, x + 4.2), (y - 3.1, y - .9), (z - 2.3, z + 2.2), .4))
    for i in range(3):
        v.cut(v.box((x + 4, x + 9), (y - 3.0, y - 1.0), (z - 1.85 + i * 1.35, z - 1.05 + i * 1.35), .2), .07)
    v.cut(full(v, 2.6 - np.sqrt((v.X - np.float32(x - .4)) ** 2 + (v.Y - np.float32(y - 5.75)) ** 2 + (v.Z - np.float32(z + .5)) ** 2)), .25)
    return dict(box=v.mesh(), exbolts=exbolts())


def stock_pipes():
    """Two pipes, swept up and back, cut on the slant."""
    x, y, z = EX
    v = vol((x - 2.6, x + 2.6), (y - 2.6, y + .1), (z - 2.4, z + 2.4), .038)
    flange(v)
    for s in both:
        v.add(v.rody(x + s * .95, z, .98, y - 2.2, y - .3, .1), .15)
        v.cut(v.rody(x + s * .95, z, .66, -99, y - .7), .05)
    out = []
    for s in both:
        P = fil3([(x + s * .95, y - 1.7, z), (x + s * .95, y - 3.3, z + .1), (x + s * .95 + 2.0, y - 4.0 - s * .2, z + 4.6), (x - 6.5 + s * 1.4, y - 4.0 - s * .3, z + 8.4 + s * 1.15), (x - 13.0 + s * 1.4, y - 4.2 - s * .3, z + 8.0 + s * 1.15)], 2.6, 10)
        q = vol((P[:, 0].min() - 1.2, P[:, 0].max() + 1.2), (P[:, 1].min() - 1.2, P[:, 1].max() + 1.2), (P[:, 2].min() - 1.2, P[:, 2].max() + 1.2), .052)
        for a, b in zip(P, P[1:]):
            q.add(q.capsule(a, b, .92))
        e = P[-1]
        q.cut(full(q, (np.float32(e[0] + .5) - q.X) + (q.Z - np.float32(e[2])) * .8), .04)
        for a, b in zip(P[-6:], P[-5:]):
            q.cut(q.capsule(a + (2.5, 0, 0) if False else a, b, .70))
        out.append(q.mesh())
    return dict(box=v.mesh(), pipes=join(out), exbolts=exbolts())


def stock_horn():
    """One, straight up, with a flap on it like a tractor's."""
    x, y, z = EX
    v = vol((x - 3.0, x + 3.0), (y - 4.0, y + .1), (z - 2.4, z + 16.8), .050)
    flange(v)
    v.add(v.rody(x, z, 1.25, y - 2.2, y - .3, .1), .2)
    v.add(full(v, 1.45 - np.sqrt((v.X - np.float32(x)) ** 2 + (v.Y - np.float32(y - 2.2)) ** 2 + (v.Z - np.float32(z)) ** 2)), .2)
    r = np.hypot(v.X - np.float32(x), v.Y - np.float32(y - 2.2))
    prof = np.interp(v.z, [z, z + 1.8, z + 2.4, z + 9.6, z + 10.2, z + 14.0], [1.15, 1.15, 1.62, 1.62, 1.12, 1.12]).astype(np.float32)[None, None, :]
    v.add(v.meet(full(v, prof - r), full(v, np.minimum(v.Z - np.float32(z), np.float32(z + 14.0) - v.Z)), .06), .1)
    v.cut(full(v, np.minimum(.80 - r, v.Z - np.float32(z + 9.9))), .05)
    for i in range(5):                                                                             # a holed jacket on it
        for k in range(7):
            a = 2 * math.pi * (k + .5 * (i % 2)) / 7
            c = np.array((x, y - 2.2, z + 3.3 + i * 1.35))
            v.cut(v.capsule(c + np.array((1.45 * math.sin(a), 1.45 * math.cos(a), 0)), c + np.array((4 * math.sin(a), 4 * math.cos(a), 0)), .46), .06)
    f = vol((x - 2.4, x + 2.2), (y - 3.9, y - .5), (z + 13.4, z + 17.2), .032)                             # the flap, half open
    t = math.radians(38)
    X_, Z_ = f.X - np.float32(x - 1.45), f.Z - np.float32(z + 14.15)
    u, w = X_ * np.float32(math.cos(t)) + Z_ * np.float32(math.sin(t)), -X_ * np.float32(math.sin(t)) + Z_ * np.float32(math.cos(t))
    f.add(f.meet(full(f, 1.40 - np.hypot(u - 1.55, f.Y - np.float32(y - 2.2))), full(f, .13 - np.abs(w)), .05))
    f.add(full(f, np.minimum(.32 - np.hypot(X_, Z_), .75 - np.abs(f.Y - np.float32(y - 2.2)))), .08)
    f.add(full(f, np.minimum(np.minimum(.42 - np.hypot(u + .85, w), .5 - np.abs(f.Y - np.float32(y - 2.2))), 9)), .08), f.add(full(f, np.minimum(np.minimum(.2 - np.abs(w), .3 - np.abs(f.Y - np.float32(y - 2.2))), .45 - np.abs(u + .45))), .05)
    return dict(box=v.mesh(), flap=f.mesh(), exbolts=exbolts())


# ================================================================
def _same(i):
    A, a = placed(i % 2)
    M, t = placed(i)
    Q = M @ A.T
    return ['link%d' % (i % 2), [round(float(q), 8) for q in Q.ravel()], [round(float(q), 7) for q in t - Q @ a]]


SAME = {'link%d' % i: _same(i) for i in range(2, LINKS)}
HUNG = hangs.saw()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(casing=30000, panel=6500, pscrews=1800, engine=6000, guide=700, dogs=2600, handle=17000, trigger=1600, collar=500, button=500, starter=3000, pull=4500, cord=4600, tank=1800, fuel=400, cap=2600, spanner=6500, nuts=2400, **{'link%d' % i: 820 for i in range(LINKS)})
ALL = dict(
    body=(body, None, BODY, dict(engine=.55, cord=.8, guide=.5, link0=1.3, link1=1.3), SAME),
    barrel=(barrel, 'barrel', dict(bar=7000, rivets=1600), {}),
    barrel_holes=(barrel_holes, 'barrel', dict(bar=13000, rivets=1600), {}),
    barrel_tusk=(barrel_tusk, 'barrel', dict(bar=6000, rivets=1600, tusks=9000, tbolts=1400), {}),
    front=(front, 'front', dict(shoes=4500, tube=2400, joint=2600, knurl=6500, shoebolts=700), {}),
    front_guard=(front_guard, 'front', dict(shoes=4000, tube=2200, guard=5500, wrap=4200, shoebolts=700), {}),
    front_horns=(front_horns, 'front', dict(shoes=6000, tube=1800, grips=2600, shoebolts=1400), {}),
    stock=(stock, 'stock', dict(box=9000, exbolts=600), {}),
    stock_pipes=(stock_pipes, 'stock', dict(box=2500, pipes=6500, exbolts=600), {}),
    stock_horn=(stock_horn, 'stock', dict(box=10000, flap=1500, exbolts=600), {}))
INSIDE = dict(body=dict(casing='(abs(y) < 1.45) | ((x > 7) & (x < 15) & (abs(y) < 4.2) & (z > -.6) & (z < 8.4))', cord='x > 4.4', engine='abs(y) < 1.3'), stock=dict(box='(y > -3.15) & (y < -.85) & (x > -2.65) & (x < 4.1) & (abs(z) < 2.3)'))
HID = ()
_c = (27.0, 0, 1.6)
CAMS = dict(all=((.34, 1, .30), (28.0, 0, 1.0), 118, 0, .46), hero=((.34, 1, .34), (28.5, 0, 2.0), 92, 0, .46), right=((-.36, -1, .34), (28.0, 0, 1.0), 106, 0, .46), eye=((-1, .30, .62), (18.0, 0, 1.0), 66, 0, .60), close=((-.45, 1, .45), (9.0, 0, 1.5), 48, 0, .56), port=((-.40, -1, .40), (13, 0, 2.0), 50, 0, .56))
STAGE = 'dict(fstop=16,wall=95,exp=1.15)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock'), whole_short=('barrel_holes', 'front_guard', 'stock_pipes'), whole_long=('barrel_tusk', 'front_horns', 'stock_horn'))

if __name__ == '__main__':
    sections.run(globals())
