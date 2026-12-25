"""The Coach Gun in sections (his word, 2026-12-24 14:01). The gun is the one he passed ("ALL OF THIS IS GREAT", 11:45): its shapes are ../coach_forged/weapon.py's as they are, parted where a part comes off and closed there.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

  barrel  the pair is screwed into the breech block just ahead of the chambers. The block, with its peepholes, stays on the hinge. They ride on what breaks open. Others: the long pair, before anybody had a saw; the bells: cut shorter still and beaten out over an anvil.
  front   the wood, out of its iron cup. Others: iron with this set's holes; the same wood bound in cord.
  stock   what is on the sawn end of the grip: the iron cap and its ring. Others: the cap with four studs in it; a steel shoulder stock.
There is no sight to change: it is aimed down the valley between the barrels."""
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
from forge2.forged.kit.solids import Vol, join, spline, turned  # noqa: E402

ROUGH = [1.0]
W, with_last = sections.bones(HERE, 'coach_forged', ROUGH)
X, Z, P, ss, BORE = W.X, W.Z, W.P, W.ss, W.BORE
both = (1, -1)
# the block's left flank carries a pad with a round-cornered window: it stays when the barrels drop
COUNTER = dict(look='Side Counter', at=(-.62, 2.70, -2.62), size=1.05, says='2', side=(-.62, -2.62, 1.75, 1.35), out=2.70, why='two shells: one figure is enough, where the left hand comes past it with the next pair')
# all six looks of the menu, measured on this gun: forge2/ammo_looks.py's PLACE, in the gun's own cm (arc: how far ahead, its size, how many marks). Looked at: ../tools/six.py
SIX = dict(one=1, k=.95, d=2, left=(-1.9, 1.5), metal=((-8.7, -1.02), (-6.5, .02), 1.6), plate=(-3.6, 5.0, 2.6), side=(-.62, -2.62, 1.75, 1.35), tube=(3.8, 10.6, .30, .34), tuberide=1, arc=(6.0, 1.0, 2))
JB, PLUG, PLUG_L = 10.95, 1.42, .55
C0, C1 = np.array(P((.6, 10.05))[0]), np.array(P((4.2, 10.7))[0])                                # the saw's cut across the grip
CN = np.array([C1[1] - C0[1], -(C1[0] - C0[0])]) / np.linalg.norm(C1 - C0)                         # out of it, down
CM, CU = (C0 + C1) / 2, (C1 - C0) / np.linalg.norm(C1 - C0)
AT = dict(barrel=(JB, 0, 0), front=(W.CUP1, 0, Z(3.6)), stock=(float(CM[0]), 0, float(CM[1])))


def vol(x, y, z, v=.03):
    return Vol(x, y, z, v * ROUGH[0])


def full(v, a):
    return np.broadcast_to(np.asarray(a, np.float32), v.F.shape)


def ahead(v, on, soft=.05):
    """Only what is ahead of the joint (on=1), or behind it."""
    v.F = v.meet(v.F, full(v, (v.X - np.float32(JB)) * on - (.01 if on < 0 else 0)), soft).astype(np.float32)


def across(v):
    """How far below the cut, and how far along it."""
    return (v.X - np.float32(C0[0])) * np.float32(CN[0]) + (v.Z - np.float32(C0[1])) * np.float32(CN[1]), (v.X - np.float32(CM[0])) * np.float32(CU[0]) + (v.Z - np.float32(CM[1])) * np.float32(CU[1])


# ================================================================ the body
def block(sg):
    """The back of one barrel: chamber, peepholes, and a socket with a ring round it."""
    def cut(v):
        r = np.hypot(v.Y - np.float32(sg * BORE), v.Z)
        half = full(v, sg * v.Y - .008)
        v.add(np.minimum(full(v, np.minimum(np.minimum(W.tube_r(JB) + .11 - r, r - 1.6), .55 - np.abs(v.X - np.float32(JB - .55)))), half), .05)
        ahead(v, -1)
        v.cut(v.rodx(sg * BORE, 0, PLUG + .05, JB - PLUG_L - .06, 99), .05)
        v.cut(full(v, np.minimum(.05 - np.abs(r - np.float32(1.70)), v.X - np.float32(JB - .09))), .02)
    return with_last(W.barrel, cut, sg)


def grip():
    return W.stock()


def shoe():
    """Let into the sawn end: a steel plate with a threaded boss. Whatever goes on there screws on to it."""
    v = vol((C0[0] - 1.0, C1[0] + 1.4), (-2.1, 2.1), (min(C0[1], C1[1]) - 1.4, max(C0[1], C1[1]) + 1.2), .026)
    d = W.grip_side(v)
    h = W.grip_half(v, d)
    s, t = across(v)
    v.add(v.meet(np.minimum(full(v, h[:, None, :] - np.abs(v.Y) - .10), full(v, d[:, None, :] - .10)), full(v, np.minimum(s + .20, .10 - s)), .04))
    r = np.hypot(t, v.Y)
    v.add(v.meet(full(v, .78 - r), full(v, np.minimum(s + .1, .62 - s)), .06), .05)
    for k in (.26, .42, .58):
        v.cut(full(v, np.minimum(.035 - np.abs(s - np.float32(k)), r - .70)), .02)
    v.cut(full(v, np.minimum(.36 - r, s - .1)), .05)
    for e in both:
        v.cut(full(v, np.minimum(.20 - np.hypot(t - np.float32(1.85 * e), v.Y), s - .0)), .04)
    return v.mesh()


def cupped():
    """The iron the wood sits in, its floor finished: a square hole for the wood's tenon and two pins."""
    def cut(v):
        z0 = np.float32(Z(3.75))
        v.cut(full(v, np.minimum(np.minimum(.95 - np.abs(v.Y), .52 - np.abs(v.Z - z0)), v.X - np.float32(W.CUP1 - 1.0))), .05)
        for s in both:
            v.cut(full(v, np.minimum(.22 - np.hypot(v.Y - np.float32(s * 1.9), v.Z - z0), v.X - np.float32(W.CUP1 - .30))), .04)
    return with_last(W.cup, cut)


def bodyscrews():
    out = [B.both(B.screw(.32, 'slot', a), (X(p), -y, Z(q))) for p, q, a, y in ((10.35, 2.6, 30, 2.02), (12.45, 3.9, -35, 2.75))]
    out += [B.both(B.screw(.24, 'pin'), (X(10.85), -2.22, Z(4.1)))]
    for (x, z), lean in zip(P((6.0, 2.02), (8.4, 1.06)), (26, 17)):
        a = B.at(B.at(B.screw(.27, 'slot', 0), (0, 0, 0), (-90, 0, 0)), (0, 0, 0), (0, -lean, 0))
        out.append(B.at(a, (x, 0, z + .15)))
    return join(out)


def lumpscrews():
    return join([B.both(B.screw(.30, 'slot', a), (X(p), -2.88, Z(q))) for p, q, a in ((15.0, 3.05, 20), (17.2, 3.05, -50))])


def body():
    full_ = {}
    for n, r in (('1', 0),):
        full_['hbrass1'], full_['hred1'] = B.shell(W.SHELL_R, W.SHELL_L, 1.6, (W.HELD[0], W.HELD[1], 0))
    T = np.array(W.SPIN)
    for n in ('brass', 'red'):
        v, f, c = full_['h%s1' % n]
        o = v - np.array((0, W.HELD[1], 0))
        full_['h%s2' % n] = ((o @ T.T + (0, -W.HELD[1], 0)).astype(np.float32), f, c)
        for k, y in ((1, BORE), (2, -BORE)):
            full_['m%s%d' % (n, k)] = (((o if k == 1 else o @ T.T) + (W.BREECH + .03 - W.HELD[0], y, 0)).astype(np.float32), f, c)
    return dict(stock=grip(), shoe=shoe(), tang=W.tang(), action=with_last(W.action, lambda v: counters.cut(v, COUNTER, rim=.17)), dial=counters.dial(COUNTER, ROUGH[0]), rivets=counters.rivets(COUNTER, .17), eyes=W.eyes(), face=W.face(), firing=W.firing(), guard=W.guard(), trigger=W.trigger(), blockl=block(1), blockr=block(-1), lump=W.lump(), cup=cupped(),
                rib=with_last(W.rib, lambda v: ahead(v, -1)), screws=bodyscrews(), pivot=W.pivot(), lumpscrews=lumpscrews(), **full_)


# ================================================================ the barrels
def tubes(sg, last=None):
    def cut(v):
        if last:
            last(v, sg)
        half = full(v, sg * v.Y - .008)
        ahead(v, 1)
        v.add(np.minimum(v.rodx(sg * BORE, 0, PLUG, JB - PLUG_L, JB + .6, .07), half))
        v.cut(v.rodx(sg * BORE, 0, 1.13, 0, JB + 1), .05)
        r = np.hypot(v.Y - np.float32(sg * BORE), v.Z)
        for k in (.16, .32):
            v.cut(full(v, np.minimum(.035 - np.abs(v.X - np.float32(JB - k)), r - (PLUG - .07))), .02)
    return with_last(W.barrel, cut, sg)


def bandscrew(x):
    return B.both(B.screw(.34, 'slot', 12), (x, -.65, -2.1))


def pair(mouth=None, last=None, r=None):
    keep = W.MOUTH, W.tube_r
    try:
        W.MOUTH = mouth or W.MOUTH
        W.tube_r = r or W.tube_r
        out = dict(barrell=tubes(1, last), barrelr=tubes(-1, last), rib=with_last(W.rib, lambda v: ahead(v, 1)), bead=W.bead(), underrib=W.under_rib(), band=W.band(), bandscrew=bandscrew(W.MOUTH - 3.02))
        return out
    finally:
        W.MOUTH, W.tube_r = keep


def barrel():
    return pair()


def barrel_long():
    return pair(W.MOUTH + 15.0)


BELL = X(38.0) - 5.0


def barrel_bells():
    """Two mouths like trumpets, hammered. The rib stops short of them."""
    M, old = BELL, W.tube_r

    def r(x):
        return old(x) + 1.02 * ss(M - 6.6, M + .8, x) ** 1.5

    def last(v, sg):
        t = lambda x: 1.40 + .98 * ss(M - 6.6, M + .8, x) ** 1.5
        v.cut(v.rodx(sg * BORE, 0, t, M - 6.4, 99), .05)
        a = np.arctan2(v.Y - np.float32(sg * BORE), v.Z)
        rad = np.hypot(v.Y - np.float32(sg * BORE), v.Z)
        prof = np.asarray(r(v.x), np.float32)[:, None, None] + .13
        for i in range(3):                                                                   # the hammer went round three times
            x = M - 4.3 + i * 1.0
            k = np.abs(((a / (2 * math.pi) * 14 + .5 * (i % 2)) % 1) - .5) * (2 * math.pi / 14) * rad
            v.cut(full(v, .080 - np.sqrt((v.X - np.float32(x)) ** 2 * .040 + k ** 2 * .040 + (rad - prof - .025) ** 2)), .05)
    keep = W.MOUTH, W.tube_r
    try:
        W.MOUTH = M
        W.tube_r = r
        room = W.vol
        W.vol = lambda x, y, z, vox=.03: room(x, (y[0] - 1.1, y[1] + 1.1), (z[0] - 1.1, z[1] + 1.1), vox)      # (they are wider than the ones he passed)
        try:
            out = dict(barrell=tubes(1, last), barrelr=tubes(-1, last))
        finally:
            W.vol = room
        W.tube_r = old
        W.MOUTH = M - 2.4
        out.update(rib=with_last(W.rib, lambda v: ahead(v, 1)), underrib=None, band=W.band(), bandscrew=bandscrew(W.MOUTH - 3.02))
        W.MOUTH = M - 2.6
        out['bead'] = W.bead()
        del out['underrib']
        return out
    finally:
        W.MOUTH, W.tube_r = keep


# ================================================================ what the other hand holds
def tenon(v, solid=None):
    z0 = np.float32(Z(3.75))
    v.add(v.meet(full(v, np.minimum(.90 - np.abs(v.Y), .47 - np.abs(v.Z - z0))), full(v, np.minimum(v.X - np.float32(W.CUP1 - .94), np.float32(W.CUP1 + .5) - v.X)), .07))
    for s in both:
        v.add(v.rodx(s * 1.9, z0, .18, W.CUP1 - .26, W.CUP1 + .3, .05))


def foreend():
    return B.at(B.screw(.50, 'slot', 24), (X(25.0), 0, Z(5.12)), (90, 0, 0))


def wide(make, last):
    """W.forend's box of space begins too near its joint for a tenon: it is made in a longer one."""
    old = W.vol
    W.vol = lambda x, y, z, vox=.03: old((min(x[0], W.CUP1 - 1.1), x[1]), y, z, vox)
    try:
        return with_last(make, last)
    finally:
        W.vol = old


def front():
    return dict(forend=wide(W.forend, tenon), forescrew=foreend())


def front_cord():
    """Bound from the cup to where the fingers end, tight, and tarred."""
    a, b = W.CUP1 + 1.5, X(28.6)
    v = vol((a - .2, b + .2), (-3.9, 3.9), (Z(5.95), Z(1.4)), .030)
    h = W.fore_h(v, .0)
    p = .52
    f = ((v.X + .10 * v.Y - .10 * v.Z) / p) % 1 - .5
    bump = .27 * np.sqrt(np.clip(1 - (f / .5) ** 2, 0, 1)) - .05
    d = v.side(P((8, -4), (32.6, -4), (32.6, 2.7), (31.6, 3.7), (29.0, 4.55), (24.0, 5.25), (17.8, 5.5), (8, 5.5)))
    a_, b_ = .9 - np.minimum(h[:, None, :] - np.abs(v.Y), .9), .9 - np.minimum(d, .9)[:, None, :]
    body_ = .9 - np.hypot(a_, b_)                                                                # how far inside the wood, round its bottom too
    v.add(v.meet(np.minimum(full(v, body_ + bump), full(v, bump + .10 - body_)), full(v, np.minimum(np.minimum(v.X - a, b - v.X), Z(1.98) - v.Z)), .10))
    for s in both:
        v.cut(v.rodx(s * BORE, 0, lambda x: W.tube_r(x) + .03, 0, 99))
    z = Z(3.1)
    q = [(b - .5, z), (b + .4, z - .3), (b + 1.2, z - .15), (b + 1.8, z - .7)]
    i, k = lambda x: int(np.argmin(abs(v.x - min(x, b)))), lambda w: int(np.argmin(abs(v.z - w)))
    on = lambda x, w: float(np.minimum(h, 9)[i(x), k(w)]) - (W.forehalf(b) - W.forehalf(max(x, b))) * 1.25 + .10
    end = B.tube(spline([(x, on(x, w), w) for x, w in q], 8), .17, 10)
    return dict(forend=front()['forend'], cord=join([v.mesh(), end]))


def front_iron():
    """Sheet iron, bent round nothing: three rows of holes, and a rolled edge."""
    a, b = W.CUP1 - .02, W.WOOD1
    v = vol((a - 1.1, b + .3), (-3.7, 3.7), (Z(5.9), Z(1.6)), .032)
    q = v.side(P((20, 1.95), (32.6, 1.95), (32.6, 2.7), (31.6, 3.7), (29.0, 4.55), (24.0, 5.25), (20, 5.45)))
    h = W.fore_h(v)
    sh = v.meet(v.plate(q, h, r=.12), full(v, v.X - np.float32(a)), .04)
    v.add(sh)
    inner = v.plate(q - .24, h - .24, r=.05)
    v.cut(np.minimum(inner, full(v, np.minimum(v.X - np.float32(a + .9), np.float32(b - .8) - v.X))))
    for s in both:
        v.cut(v.rodx(s * BORE, 0, lambda x: W.tube_r(x) + .02, X(10), X(40)))
    for i in range(7):
        for k in range(3):
            x, z = W.CUP1 + 2.5 + i * 2.28 + (1.14 if k == 1 else 0), Z(2.95 + .68 * k)
            if x > b - (2.4 + 1.6 * k):
                continue
            v.cut(full(v, np.minimum(.56 - np.hypot(v.X - np.float32(x), v.Z - np.float32(z)), np.abs(v.Y) - .9)), .08)
    tenon(v)
    return dict(iron=v.mesh(), forescrew=foreend())


# ================================================================ what is on the end of the grip
def seat(v):
    """Room for the threaded boss."""
    s, t = across(v)
    v.cut(full(v, np.minimum(.84 - np.hypot(t, v.Y), .70 - s)), .04)
    d = W.grip_side(v)
    v.cut(np.minimum(np.minimum(full(v, .11 - s), full(v, s + .6)), np.minimum(full(v, W.grip_half(v, d)[:, None, :] - np.abs(v.Y) - .02), full(v, d[:, None, :] - .02))))      # and for the plate it is on


def capscrews():
    return join([B.both(B.screw(.30, 'cross', 20 * p), (X(p), -y, Z(q))) for p, q, y in ((1.35, 9.85, 1.93), (3.75, 10.25, 1.90))])


def stock():
    return dict(cap=with_last(W.cap, seat), ring=W.ring(), capscrews=capscrews())


def stock_studs():
    """For the back of a head, and no two ways about it."""
    old = W.vol
    W.vol = lambda x, y, z, vox=.03: old(x, y, (z[0] - 1.2, z[1]), vox)

    def last(v):
        seat(v)
        s, t = across(v)
        for a in (-2.05, -.68, .68, 2.05):
            r = np.maximum(np.abs(t - np.float32(a)), np.abs(v.Y))
            v.add(full(v, np.minimum((2.30 - s) * .44 + .03 - r, s - .5)), .04)
    try:
        return dict(cap=with_last(W.cap, last), capscrews=capscrews())
    finally:
        W.vol = old


def stock_steel():
    """Two rods and a plate: it folds up under nothing, it just screws on."""
    a0 = CM + CN * .62
    E = np.array((-37.5, -8.6))
    out = []
    for s in both:
        L = spline([(a0[0] + .4, s * 1.35, a0[1] + .15), (a0[0] - 2.4, s * 1.55, a0[1] - .05), (-26.0, s * 1.62, -12.6), (-33.0, s * 1.62, -9.9), (E[0] + .4, s * 1.5, E[1])], 12)
        out.append(B.tube(L, .42, 16))
    out.append(B.tube([(-27.6, y, -12.02) for y in (-1.6, 0, 1.6)], .32, 14))
    v = vol((E[0] - 1.4, E[0] + 1.3), (-2.2, 2.2), (E[1] - 6.2, E[1] + 5.2), .030)
    L = spline([(E[0] + .55, E[1] + 4.6), (E[0] + .05, E[1] + 3.9), (E[0] - .32, E[1]), (E[0] + .10, E[1] - 4.6), (E[0] + .75, E[1] - 5.6)], 12)
    v.add(v.plate(L, 1.55, r=.15, width=.46))
    v.add(v.rody(E[0] + .30, E[1], .62, -1.95, 1.95, .12), .12)
    for z in (-3.6, -1.75, 1.75, 3.4):
        v.cut(full(v, .52 - np.hypot(v.Z - np.float32(E[1] + z), v.Y)), .07)
    return dict(cap=with_last(W.cap, seat), capscrews=capscrews(), rods=join(out), plate=v.mesh())


# ================================================================
M_ = W.MADE
HUNG = hangs.coach()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = {k: M_[k] for k in ('stock', 'tang', 'action', 'eyes', 'face', 'firing', 'guard', 'trigger', 'lump', 'cup', 'pivot', 'hbrass1', 'hred1', 'hbrass2', 'hred2', 'mbrass1', 'mred1', 'mbrass2', 'mred2')}
BODY.update(dial=('steel', 600), rivets=('steel', 700), shoe=('steel', 3600), blockl=('blued', 14000), blockr=('blued', 14000), rib=('blued', 9000), screws=('steel', 6500), lumpscrews=('steel', 2600))
PAIR = dict(barrell=('blued', 24000), barrelr=('blued', 24000), rib=('blued', 11000), bead=M_['bead'], underrib=M_['underrib'], band=M_['band'], bandscrew=('steel', 1300))
ALL = dict(
    body=(body, None, BODY, {}, W.SAME),
    barrel=(barrel, 'barrel', PAIR, {}),
    barrel_long=(barrel_long, 'barrel', dict(PAIR, rib=('blued', 15000)), {}),
    barrel_bells=(barrel_bells, 'barrel', {k: v for k, v in PAIR.items() if k != 'underrib'}, {}),
    front=(front, 'front', dict(forend=M_['forend'], forescrew=('steel', 1200)), {}),
    front_cord=(front_cord, 'front', dict(forend=M_['forend'], cord=('walnut', 26000)), {}),
    front_iron=(front_iron, 'front', dict(iron=('blued', 20000), forescrew=('steel', 1200)), {}),
    stock=(stock, 'stock', dict(cap=M_['cap'], ring=M_['ring'], capscrews=('steel', 3600)), {}),
    stock_studs=(stock_studs, 'stock', dict(cap=('blued', 16000), capscrews=('steel', 3600)), {}),
    stock_steel=(stock_steel, 'stock', dict(cap=M_['cap'], capscrews=('steel', 3600), rods=('steel', 3200), plate=('steel', 6000)), {}))
DIMS = {n: sections.DIM % ('coach_forged', tuple(float(v) for v in AT[ALL[n][1]]) if ALL[n][1] else (0.0, 0.0, 0.0), dict(blockl='barrell', blockr='barrelr', iron='forend', cord='forend')) for n in ALL}
HID = ('hbrass1', 'hred1', 'hbrass2', 'hred2')
_c = (11.5, 0, -3.4)
CAMS = dict(all=((.26, 1, .28), (8.0, 0, -4.4), 108, 0, .42), right=((-.24, -1, .30), _c, 74, 0, .42), hero=((-.24, -1, .30), _c, 74, 0, .42), left=((.26, 1, .28), _c, 74, 0, .42), long=((-.24, -1, .30), (17.5, 0, -3.4), 92, 0, .42), longl=((.26, 1, .28), (8.0, 0, -4.4), 108, 0, .42), eye=((-.96, .16, .40), (8, 0, 0), 70, 0, .80))
STAGE = 'dict(fstop=9,wall=95,exp=.98)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock'), whole_bells=('barrel_bells', 'front_cord', 'stock_studs'), whole_long=('barrel_long', 'front_iron', 'stock_steel'), whole_apart=())

if __name__ == '__main__':
    sections.run(globals())
