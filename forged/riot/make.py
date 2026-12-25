"""The Riot Gun in sections (his word, 2026-12-24 14:01: "I am sorry to make you restart ... modularity rules"). The gun is the one he passed ("ALL OF THIS IS GREAT", 11:45): its shapes are taken from ../riot_forged/weapon.py as they are,
cut apart where a part comes off, and closed there. What is new is only what stands at the joints, and the other parts.

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together

  barrel  the barrel with its holed shield, both bands and the ram at the muzzle: a plug on its end goes into a socket in the receiver.
          Others: the long one, its shield half as long again; the duckbill, bare and flat-mouthed: it throws the shot in a line across a room.
  front   the pump, its rubber bell and its nut, pushed on to a steel carrier that stays on the action bars. It rides on the pump's stroke. Others: fat black rubber rings; the short pump.
  stock   the butt parts from the wrist under the back edge of the steel strap that was always there: the strap is its socket now. The hand's part of the wood stays on the gun. Others: a leather cuff with five shells in it; none, a steel cap and a ring.
  top     the sight with the two bright bars. Others: a brass-dotted ghost ring; the dot of the MP40 (../mp40/sight_dot) fits too."""
import importlib.util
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

_s = importlib.util.spec_from_file_location('riot_bones', os.path.join(HERE, '..', 'riot_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
X, Z, P, ss = W.X, W.Z, W.P, W.ss
TZ, TOP, both = W.TZ, W.TOP, (1, -1)
ROUGH = [1.0]


class Cutting(Vol):
    """A finished shape, with one more thing done to it just before it is made a mesh."""
    last = None

    def mesh(self, *a, **k):
        if Cutting.last:
            Cutting.last(self)
        return Vol.mesh(self, *a, **k)


W.Vol = Cutting
W.vol = lambda x, y, z, vox: Cutting(x, y, z, vox * ROUGH[0])


def with_last(make, last, *a):
    Cutting.last = last
    try:
        return make(*a)
    finally:
        Cutting.last = None


def vol(x, y, z, v=.03):
    return Vol(x, y, z, v * ROUGH[0])


def full(v, a):
    return np.broadcast_to(np.asarray(a, np.float32), v.F.shape)


XJ = W.STRAP[0] + .06                           # where the butt parts from the wrist
JB, JP = W.REC1, W.PUMP0                        # the barrel's face, the pump's
AT = dict(barrel=(JB, 0, 0), front=(JP, 0, TZ), stock=(XJ, 0, Z(5.4)), top=(X(22.1), 0, TOP))
# the receiver slopes down behind already: the glass lies in that slope
COUNTER = dict(look='Number in the Gun', at=(-2.62, 0, 1.08), size=2.1, says='9', face=((-4.25, .60), (-1.00, 1.56), 2.5), why='black enamel and a window let into the back of the receiver, where he looks over it at every shot')
# all six looks of the menu, measured on this gun: forge2/ammo_looks.py's PLACE, in the gun's own cm (arc: how far ahead, its size, how many marks). Looked at: ../tools/six.py
SIX = dict(one=1, k=1.0, d=2, left=(-1.2, 1.0), metal=((-4.25, .60), (-1.00, 1.56), 2.5), plate=(-3.6, 4.3, 2.5), side=(8.6, -2.3, 3.2, 1.6), tube=(3.0, 16.4, 1.10, .36), arc=(9.0, 1.0, 9))
PLUG, PLUG_L = 1.46, 1.15                       # the barrel's end in the receiver
TANG = (1.45, .62, 2.3)                         # the butt's tenon: how long, half as wide, half as high; its middle is the joint's


# ================================================================ the body
def at_joint(v):
    """The cut across the stock, a hair's room each side of it."""
    return v.X - np.float32(XJ)


def wrist():
    """The wood the hand holds: the front of the stock, cut off square under the strap and hollowed for the butt's tenon."""
    def cut(v):
        L, w, h = TANG
        v.F = v.meet(v.F, full(v, at_joint(v) - .30), .03).astype(np.float32)
        v.cut(full(v, np.minimum(np.minimum(w + .28 - np.abs(v.Y), h + .28 - np.abs(v.Z - np.float32(AT['stock'][2]))), np.float32(XJ + 1.86) - v.X)))
    return with_last(W.stock, cut)


def heel():
    """What he sees when the butt is off: a steel plate let into the end of the wood, a socket in it, two studs."""
    L, w, h = TANG
    def cut(v):
        v.F = v.meet(np.minimum(v.F + .02, full(v, at_joint(v))), full(v, XJ + 1.9 - v.X), .04).astype(np.float32)
        zc = np.float32(AT['stock'][2])
        front = full(v, v.X - np.float32(XJ + .34))                                                  # only the plate is as big as the wood; behind it there is a box
        box = np.minimum(np.minimum(w + .30 - np.abs(v.Y), h + .30 - np.abs(v.Z - zc)), 9)
        v.F = np.minimum(v.F, np.maximum(-front, full(v, box))).astype(np.float32)
        v.cut(np.minimum(full(v, np.minimum(w + .04 - np.abs(v.Y), h + .04 - np.abs(v.Z - zc))), full(v, XJ + L + .08 - v.X)), .06)
        for z in (-3.35, 3.35):
            v.cut(full(v, np.minimum(.30 - np.hypot(v.Y, v.Z - zc - np.float32(z)), np.float32(XJ + .22) - v.X)), .05)
        d = np.abs(v.F + 0)
        v.cut(full(v, np.minimum(.05 - np.abs(np.maximum(np.abs(v.Y) - w - .30, np.abs(v.Z - zc) - h - .30)), np.float32(XJ + .09) - v.X)), .02)
    return with_last(W.stock, cut)


def split(make, front):
    """The front or the back of something that lies along the stock."""
    def cut(v):
        s = at_joint(v)
        v.F = v.meet(v.F, full(v, s if front else -.02 - s), .05).astype(np.float32)
    return with_last(make, cut)


def some(xs):
    out = []
    for i, (x, y) in enumerate((x, y) for x in xs for y in (.62, -.62)):
        out.append(B.at(B.screw(.205, 'hex', 17 * x + 40 * i), (x, y, float(W.comb(x)) + .09), (-90, 0, 0)))
    return join(out)


def receiver():
    def cut(v):
        counters.cut(v, COUNTER, deep=.35)
        v.cut(v.rodx(0, 0, PLUG + .05, JB - PLUG_L - .06, 99), .07)
        r = np.hypot(v.Y, v.Z)
        v.cut(full(v, np.minimum(.055 - np.abs(r - np.float32(1.78)), v.X - np.float32(JB - .09))), .02)
    return with_last(W.receiver, cut)


def carrier():
    """The action bars, and the ring round the tube that the pump is pushed on to."""
    v = vol((X(29.6), JP + 2.75), (-2.1, 2.1), (TZ - 2.0, TZ + 2.0), .028)
    for sg in both:
        v.add(v.box((X(29.8), JP + 2.4), (min(sg * 1.56, sg * 1.80), max(sg * 1.56, sg * 1.80)), (TZ + .50, TZ + 1.02), r=.05))
    v.add(v.rodx(0, TZ, 1.86, JP + 1.75, JP + 2.65, .08))
    for x in (JP + 2.05, JP + 2.35):
        v.cut(full(v, np.minimum(.05 - np.abs(v.X - np.float32(x)), np.hypot(v.Y, v.Z - TZ) - 1.79)), .02)
    v.cut(v.rodx(0, TZ, W.TR + .05, -99, 99)), v.cut(v.rodx(0, 0, W.SHR + .10, -99, 99))
    return v.mesh()


def body():
    out = dict(wrist=wrist(), heel=heel(), spinef=split(W.spine, True), spinebolts=some([X(15.0)]), strap=W.strap(), strapbolts=W.strapbolts(), bars=carrier(), receiver=receiver(), guard=W.guard(), trigger=W.trigger(),
               tube=W.tube(), bolt=W.bolt(), lifter=W.lifter(), screws=screws(), dial=counters.dial(COUNTER, ROUGH[0]), rivets=counters.rivets(COUNTER), follower=W.follower())
    out['spring'] = B.at(B.spring(.98, .085, 26, 1.0, 18, 8), (0, 0, TZ))
    for k in range(W.N):
        out['brass%d' % (k + 1)], out['red%d' % (k + 1)] = W.shell_at(W.FIRST + W.PITCH * k, TZ, W.PITCH - .06)
    out['sbrass'], out['shull'] = W.shell_at(W.BOLT_FACE - .06, 0, 6.9 if False else 5.9, True)
    out['mbrass'], out['mred'] = W.shell_at(8.6, TZ, 7.0)
    for n, (v, f, c) in zip(('hbrass', 'hred'), W.shell_at(0, 0, 7.0)):
        out[n] = ((v @ W.HELD_R.T + W.HELD_TOP - W.HELD_D * 7).astype(np.float32), f, c)
    return out


def screws():
    F = W.HW + .15
    out = [B.both(B.screw(.40, 'hex', a), (X(p), -F, Z(q))) for p, q, a in ((18.55, 4.95, 25), (29.75, 2.55, -10), (29.75, 4.9, 33))]
    out += [B.both(B.screw(.24, 'pin'), (X(p), -F, Z(q))) for p, q in ((22.4, 4.9), (24.2, 4.9))]
    return join(out)


# ================================================================ barrels
def pipe(end, prof=None, flare=0.0):
    """The barrel itself, from its plug to `end`."""
    v = vol((JB - PLUG_L - .1, end + .1), (-1.75, 1.75), (-1.75, 1.75), .031)
    v.add(v.rodx(0, 0, PLUG, JB - PLUG_L, end, .10))
    if prof:
        v.add(v.rodx(0, 0, lambda x: np.interp(x, *np.array(prof, float).T), prof[0][0], end, .10))
    v.cut(full(v, np.minimum(.08 - np.abs(v.X - np.float32(JB - .55)), np.hypot(v.Y, v.Z) - np.float32(PLUG - .10))), .03)
    v.cut(v.rodx(0, 0, 1.12, -99, JB - .55), .07)                                                   # its chamber's mouth, shut a little way in
    v.cut(v.rodx(0, 0, 1.06, JB + .3, 99), .06)
    return v.mesh()


def yokebolts():
    return join([B.both(B.screw(.48, 'hex', 8), (51.8, -1.76, TZ / 2 - .02))])


def barrel():
    return dict(barrel=pipe(W.MUZZLE - .25), shield=W.shield(), bands=W.bands(), bulb=W.bulb(), bead=W.bead(), yokebolts=yokebolts())


def barrel_long(more=10.6):
    """The same family, half as long again: two more rounds of holes in every row."""
    keep = {k: getattr(W, k) for k in ('SH1', 'BULB0', 'MUZZLE', 'VENTS', 'ventat')}

    def ventat(k, i):
        n = 10 if k % 2 == 0 else 9
        if i >= n:
            return None
        p = (W.BULB0 - .7 - W.SH0 - 2.4) / 9.0
        return W.SH0 + 2.2 + p * (i + (.5 if k % 2 else 0)), math.radians(39 * k)
    try:
        W.SH1, W.BULB0, W.MUZZLE, W.ventat, W.VENTS = W.SH1 + more, W.BULB0 + more, W.MUZZLE + more, ventat, [(k, i) for k in range(-2, 3) for i in range(10)]
        return dict(barrel=pipe(W.MUZZLE - .25), shield=W.shield(), bands=W.bands(), bulb=W.bulb(), bead=W.bead(), yokebolts=yokebolts())
    finally:
        for k, v in keep.items():
            setattr(W, k, v)


DUCK = W.MUZZLE - 3.4


def barrel_duck():
    """Bare, thick, ringed where it gets hot; and a mouth hammered flat, so that the shot goes out in a line."""
    M = DUCK
    fins = [(JB - .02, 1.98), (JB + 1.2, 1.98), (JB + 1.45, 1.58), (52.9, 1.52), (M - 3.6, 1.52)]
    v = vol((JB - PLUG_L - .1, M - 3.5), (-2.15, 2.15), (-2.15, 2.15), .031)
    v.add(v.rodx(0, 0, PLUG, JB - PLUG_L, JB + 1, .10))
    v.add(v.rodx(0, 0, lambda x: np.interp(x, *np.array(fins, float).T), JB, M - 3.6, .09))
    for i in range(9):
        v.add(v.rodx(0, 0, 1.98, JB + 2.4 + i * .92, JB + 2.4 + i * .92 + .40, .10), .05)
    v.cut(full(v, np.minimum(.08 - np.abs(v.X - np.float32(JB - .55)), np.hypot(v.Y, v.Z) - np.float32(PLUG - .10))), .03)
    v.cut(v.rodx(0, 0, 1.12, -99, JB - .55), .07), v.cut(v.rodx(0, 0, 1.06, JB + .3, 99), .06)
    d = vol((M - 5.6, M + .1), (-3.5, 3.5), (-2.05, 2.05), .030)
    t = ss(M - 4.4, M - .6, d.x)[:, None, None].astype(np.float32)
    hy, hz = 1.86 + 1.42 * t, 1.86 - .62 * t                                                          # half as wide, half as high: round behind, a slot in front
    out = 1 - (np.abs(d.Y / hy) ** (2 + 1.6 * t) + np.abs(d.Z / hz) ** (2 + 1.6 * t)) ** (1 / (2 + 1.6 * t))
    d.add(d.meet(full(d, out * np.minimum(hy, hz)), np.minimum(d.X - np.float32(M - 5.3), np.float32(M) - d.X), .16))
    iy, iz = hy - .46, hz - .44
    q = 1 - (np.abs(d.Y / iy) ** (2 + 1.6 * t) + np.abs(d.Z / iz) ** (2 + 1.6 * t)) ** (1 / (2 + 1.6 * t))
    d.cut(np.minimum(full(d, q * np.minimum(iy, iz)), full(d, d.X - np.float32(M - 4.6))), .08)
    d.cut(d.rodx(0, 0, 1.10, -99, 99), .03)
    for x in (M - 4.95, M - 4.55):
        d.cut(full(d, np.minimum(.07 - np.abs(d.X - np.float32(x)), np.hypot(d.Y, d.Z) - 1.76)), .03)
    for i in range(3):                                                                              # this set's holes, over and under
        for s in both:
            d.cut(np.minimum(full(d, (.40 - .03 * i) - np.hypot(d.X - np.float32(M - 3.25 + i * 1.05), d.Y)), full(d, s * d.Z)), .07)
    y0, y1 = 50.9, 52.7                                                                             # and the yoke, drawn in to the bare barrel
    y = vol((y0 - .2, y1 + .2), (-2.4, 2.4), (TZ - 2.1, 2.1), .028)
    o = np.maximum(1.92 - np.hypot(y.Y, y.Z), W.TR + .30 - np.hypot(y.Y, y.Z - TZ))
    o = np.maximum(o, np.minimum(1.35 - np.abs(y.Y), np.minimum(y.Z - TZ, -y.Z)))
    y.add(y.meet(full(y, o), full(y, np.minimum(y.X - y0, y1 - y.X)), .12))
    y.add(y.rody((y0 + y1) / 2, TZ / 2 - .02, .62, -1.72, 1.72, .07), r=.10)
    y.cut(y.rodx(0, 0, 1.53, -99, 99)), y.cut(y.rodx(0, TZ, W.TR + .01, -99, 99))
    x = M - 4.75
    bead = turned([(1.80, 0), (1.80, .34), (2.02, .32), (2.10, .20), (2.24, .21), (2.36, .18), (2.44, .09), (2.46, 0)], (x, 0, 0), 'z', 40)
    return dict(barrel=v.mesh(), bulb=d.mesh(), bands=y.mesh(), bead=bead, yokebolts=yokebolts())


# ================================================================ pumps
def nut(x, r=2.32):
    v = vol((x - .1, x + .75), (-2.7, 2.7), (TZ - 2.7, TZ + 2.7), .028)
    v.add(v.rodx(0, TZ, r, x, x + .62, .12))
    for k in range(12):
        a = 2 * math.pi * k / 12
        v.cut(v.capsule((x - 1, (r + .10) * math.sin(a), TZ + (r + .10) * math.cos(a)), (x + 1, (r + .10) * math.sin(a), TZ + (r + .10) * math.cos(a)), .20), r=.03)
    v.cut(v.rodx(0, TZ, W.TR + .04, -99, 99)), v.cut(v.rodx(0, 0, W.SHR + .08, -99, 99))
    return v.mesh()


def seat(v):
    """Room for the carrier it is pushed on to, and for the bars."""
    v.cut(v.rodx(0, TZ, 1.90, -99, JP + 2.70), .04)
    for sg in both:
        v.cut(v.box((-99, JP + 2.5), (min(sg * 1.40, sg * 1.86), max(sg * 1.40, sg * 1.86)), (TZ + .44, TZ + 1.10)))


def pump_brick(L=None):
    keep = W.PUMPL
    try:
        W.PUMPL = L or keep
        return dict(pump=with_last(W.pump, seat), bell=with_last(W.bell, seat), nut=nut(JP + W.PUMPL - .1))
    finally:
        W.PUMPL = keep


def pump_ringed():
    """Black rubber, seven fat rings: it cannot be let go of by accident."""
    L, x0 = W.PUMPL, JP + 1.9
    v = vol((x0 - .3, JP + L + .3), (-3.3, 3.3), (TZ - 3.3, TZ + 3.3), .032)
    n, a0 = 7, x0 + .55
    step = (JP + L - .55 - a0) / n
    v.add(v.rodx(0, TZ, 2.52, x0, JP + L, .20))
    for i in range(n):
        c = a0 + step * (i + .5)
        r = np.hypot(v.Y, v.Z - TZ)
        t = np.clip(np.abs(v.X - np.float32(c)) / (step * .40), 0, 1)
        v.add(full(v, np.minimum(2.52 + .52 * np.sqrt(1 - t ** 2.4) - r, step * .42 - np.abs(v.X - np.float32(c)))), .10)
    v.F = v.meet(v.F, full(v, 2.78 - np.abs(v.Y)), .6).astype(np.float32)
    v.cut(v.rodx(0, 0, W.SHR + .10, -99, 99), r=.08), v.cut(v.rodx(0, TZ, W.TR + .05, -99, 99))
    for sg in both:
        c = np.clip(v.X, x0 + 2.0, JP + L - 2.6)
        v.cut(full(v, np.minimum(.52 + .25 * np.clip(sg * v.Y - 1.8, 0, 1) - np.hypot(v.X - c, v.Z - TZ), sg * v.Y - .8)), r=.10)
    seat(v)
    return dict(ringed=v.mesh(), bell=with_last(W.bell, seat), nut=nut(JP + L - .1))


# ================================================================ stocks
def tenon():
    """Steel, pinned into the end of the butt: it goes up into the wrist."""
    L, w, h = TANG
    zc = AT['stock'][2]
    v = vol((XJ - .5, XJ + L + .1), (-1.0, 1.0), (zc - 3.8, zc + 3.8), .024)
    v.add(v.box((XJ - .4, XJ + L), (-w, w), (zc - h, zc + h), .10))
    for z in (-1.1, 1.1):
        v.cut(v.rody(XJ + .80, zc + z, .34, -9, 9), .06)
    for z in (-3.35, 3.35):
        v.add(v.rodx(0, zc + z, .24, XJ - .4, XJ + .18, .08))
    return v.mesh()


def endplate():
    """The end of the butt is shut with steel, as big as the wood."""
    def cut(v):
        v.F = v.meet(np.minimum(v.F - .03, full(v, at_joint(v) + .32)), full(v, -.03 - at_joint(v)), .05).astype(np.float32)
    return with_last(W.stock, cut)


def butt():
    def cut(v):
        v.F = v.meet(v.F, full(v, -.30 - at_joint(v)), .03).astype(np.float32)
    return with_last(W.stock, cut)


def stock():
    return dict(stock=butt(), endplate=endplate(), tenon=tenon(), spine=split(W.spine, False), spinebolts=some([X(4.2), X(8.0)]), pad=W.pad())


CUFF = (X(2.9), X(10.9))


def cuff():
    """Saddle leather, laced on the right, five loops on the left where the free hand finds them."""
    a, b = CUFF
    v = vol((a - .3, b + .3), (-2.4, 4.15), (Z(12.2), Z(1.7)), .036)
    d = v.side(spline(W.STOCK, 8, closed=True))
    h = W.oval(d, v.map(lambda x, z: W.halfwood(x)), 2.0, .12)
    solid = np.minimum(full(v, h[:, None, :] - np.abs(v.Y)), full(v, d[:, None, :]))
    c = W.comb(v.x)[:, None, None].astype(np.float32)
    solid = np.maximum(solid, np.minimum(np.minimum(1.0 - np.abs(v.Y), c + .20 - v.Z), v.Z - (c - 1.2)))             # over the steel spine as well
    edge = np.minimum(v.X - np.float32(a) - .25 * (v.Z - np.float32(Z(6))) * .28, np.float32(b) - v.X)
    v.add(v.meet(np.minimum(solid + .30, .10 - solid), full(v, edge), .10))
    e = full(v, np.abs(edge - .38))
    v.cut(np.minimum(.045 - e, solid + .30 - .0 - .22 + .0) if False else np.minimum(.05 - e, -(solid + .22)), .03)          # a line of stitching's own groove
    for x in SHELLX:                                                                             # the loops
        r = np.hypot(v.X - np.float32(x), v.Y - np.float32(LOOPY))
        for z in (LOOPZ - 1.35, LOOPZ + 1.35) if False else (LOOPZ,):
            v.add(v.meet(full(v, np.minimum(1.36 - r, r - 1.09)), full(v, 1.75 - np.abs(v.Z - np.float32(z))), .09), .12)
    for x in SHELLX:
        v.cut(full(v, np.minimum(1.09 - np.hypot(v.X - np.float32(x), v.Y - np.float32(LOOPY)), 3.75 - np.abs(v.Z - np.float32(LOOPZ + .1)))), .05)
    return v.mesh()


LOOPY, LOOPZ = 2.84, Z(5.75)
SHELLX = [X(4.15) + i * 2.38 for i in range(5)]


def cuffshells():
    """Head down, so that they come out into the fingers."""
    out = []
    for i, x in enumerate(SHELLX):
        z = LOOPZ - 3.35 - (.22, 0, .30, .08, .16)[i]
        out.append([B.at(q, (x, LOOPY, z), (0, -90, 0)) for q in W.shell_at(0, 0, 6.6, r=1.04)])
    return join([q[0] for q in out]), join([q[1] for q in out])


def lace():
    a, b = CUFF
    out = []
    v = vol((a, b), (-2.6, 0), (Z(11), Z(2.5)), .06)
    d = v.side(spline(W.STOCK, 8, closed=True))
    h = W.oval(d, v.map(lambda x, z: W.halfwood(x)), 2.0, .12)
    at = lambda x, z: -float(h[int(np.argmin(abs(v.x - x))), int(np.argmin(abs(v.z - z)))]) - .38
    xs = np.linspace(a + 1.5, b - 1.3, 7)
    for i, (p, q) in enumerate(zip(xs, xs[1:])):
        for z0, z1 in ((Z(5.1), Z(6.4)), (Z(6.4), Z(5.1))):
            L = [(p + (q - p) * t, at(p + (q - p) * t, z0 + (z1 - z0) * t) - .10 * math.sin(math.pi * t) - (.08 if z0 > z1 else 0), z0 + (z1 - z0) * t) for t in np.linspace(0, 1, 9)]
            out.append(B.tube(L, .12, 8))
    for x in xs:
        for z in (Z(5.1), Z(6.4)):
            out.append(B.at(B.ring(.24, .07), (x, at(x, z) + .02, z), (90, 0, 0)))
    return join(out)


def stock_cuff():
    b, r = cuffshells()
    return dict(stock(), cuff=cuff(), cbrass=b, cred=r, lace=lace())


def stock_none():
    """Nothing behind the hand but a steel cap, and a ring to sling it by."""
    def cut(v):
        s = np.minimum(v.F + .10, 9)
        back = full(v, v.X - np.float32(XJ - 1.55) - .9 * np.clip(1 - np.clip(v.F, 0, 1.6) / 1.6, 0, 1) ** 2.2)
        v.F = v.meet(np.minimum(s, back), full(v, -.03 - at_joint(v)), .08).astype(np.float32)
        v.cut(full(v, np.minimum(.06 - np.abs(v.X - np.float32(XJ - .45)), 9)) - 0 if False else np.minimum(full(v, .06 - np.abs(v.X - np.float32(XJ - .42))), .10 - v.F), .03)
    c = with_last(W.stock, cut)
    zc = AT['stock'][2]
    e = vol((XJ - 3.0, XJ - .9), (-.8, .8), (zc - 1.1, zc + 1.1), .024)
    e.add(e.box((XJ - 1.8, XJ - 1.0), (-.62, .62), (zc - .8, zc + .8), .16)), e.add(e.rody(XJ - 1.95, zc, .55, -.52, .52, .10), .10)
    e.cut(e.rody(XJ - 2.0, zc, .27, -9, 9), .05)
    a = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    r = B.tube(np.c_[np.full(60, XJ - 2.0) - .25 * (1 - np.cos(a)) * .5, 1.30 * np.sin(a), zc - 1.15 + 1.30 * np.cos(a)], .19, 12, close=True)
    k = join([B.at(B.screw(.40, 'slot', t), (XJ - 1.52, 0, zc + z), (0, 0, -90)) for z, t in ((2.55, 20), (-2.55, 65))])
    return dict(cap=c, tenon=tenon(), eye=e.mesh(), loop=r, capscrews=k)


# ================================================================ sights
def sight():
    low = lambda v: v.cut(full(v, np.float32(TOP + .005) - v.Z))
    return dict(sight=with_last(W.sight, low), sightbars=W.sightbars())


GX = X(22.1)


def sight_ghost():
    """A ring on the same foot, with a brass dot each side of it."""
    x0, x1, E = X(20.6), X(23.6), TOP + 1.62
    v = vol((x0 - .1, x1 + .1), (-1.9, 1.9), (TOP - .05, E + 1.25), .022)
    v.add(v.plate([(x0, TOP), (x0 + .05, TOP + .40), (x1 - .5, TOP + .40), (x1, TOP)], 1.62, r=.07))
    v.add(v.plate(W.spline([(x0 + .25, TOP + .3), (x0 + .35, TOP + .9), (x0 + 1.5, TOP + .85), (x1 - .7, TOP + .3)], 6), .80, r=.10, width=.3) if False else v.box((x0 + .3, x0 + 1.75), (-.95, .95), (TOP + .2, E - .75), .12), .14)
    r = np.hypot(v.Y, v.Z - np.float32(E))
    v.add(v.meet(full(v, np.minimum(1.08 - r, r - .70)), full(v, np.minimum(v.X - np.float32(x0 + .55), np.float32(x0 + 1.35) - v.X)), .13), .08)
    v.cut(v.rodx(0, E, .70, -99, 99), .05)
    for i in range(4):
        v.cut(v.box((x0 + 2.2 + i * .42, x0 + 2.4 + i * .42), (-9, 9), (TOP + .30, 9), .02), .03)
    dots = [turned([(x0 + .24, 0), (x0 + .24, .13), (x0 + .32, .15), (x0 + .36, .15), (x0 + .36, 0)], (0, y, TOP + .62), 'x', 24) for y in (.62, -.62)]
    return dict(sight=v.mesh(), sightbars=join(dots))


# ================================================================
_K = range(1, W.N + 1)
M_ = W.MADE
HUNG = hangs.riot()                                        # what swings, and where it is tied: HUNG.sways is for the set file
BODY = dict(dial=('steel', 600), rivets=('steel', 700), wrist=('walnut', 12000), heel=('steel', 5000), spinef=('blued', 3600), spinebolts=('steel', 900), strap=M_['strap'], strapbolts=M_['strapbolts'], bars=('steel', 6000),
            **{k: M_[k] for k in ('receiver', 'guard', 'trigger', 'tube', 'bolt', 'lifter', 'follower', 'spring', 'sbrass', 'shull', 'hbrass', 'hred', 'mbrass', 'mred')}, screws=('steel', 5600), **{k + str(i): M_[k + str(i)] for k in ('brass', 'red') for i in _K})
BAR = dict(barrel=('steel', 5000), shield=M_['shield'], bands=M_['bands'], bulb=M_['bulb'], bead=('brass', 700), yokebolts=('steel', 1000))
STK = dict(stock=('walnut', 14000), endplate=('steel', 1500), tenon=('steel', 1800), spine=('blued', 6500), spinebolts=('steel', 1800), pad=M_['pad'])
ALL = dict(
    body=(body, None, BODY, {}, W.SAME),
    barrel=(barrel, 'barrel', BAR, {}),
    barrel_long=(barrel_long, 'barrel', dict(BAR, shield=('blued', 46000)), {}),
    barrel_duck=(barrel_duck, 'barrel', dict(barrel=('steel', 13000), bulb=('blued', 13000), bands=('blued', 6000), bead=('brass', 700), yokebolts=('steel', 1000)), {}),
    front=(pump_brick, 'front', dict(pump=M_['pump'], bell=M_['bell'], nut=('steel', 4500)), {}),
    front_short=(lambda: pump_brick(13.6), 'front', dict(pump=('walnut', 30000), bell=M_['bell'], nut=('steel', 4500)), {}),
    front_ringed=(pump_ringed, 'front', dict(ringed=('ebonite', 22000), bell=M_['bell'], nut=('steel', 4500)), {}),
    stock=(stock, 'stock', STK, {}),
    stock_cuff=(stock_cuff, 'stock', dict(STK, cuff=('walnut', 16000), cbrass=('brass', 4500), cred=('red_hull', 5500), lace=('walnut', 5000)), {}),
    stock_none=(stock_none, 'stock', dict(cap=('blued', 7000), tenon=('steel', 1800), eye=('steel', 1400), loop=('steel', 1000), capscrews=('steel', 1200)), {}),
    sight=(sight, 'top', dict(sight=M_['sight'], sightbars=M_['sightbars']), {}),
    sight_ghost=(sight_ghost, 'top', dict(sight=('blued', 7000), sightbars=('brass', 500)), {}))
# how much of the picture a place is worth is what it was on the gun he passed: in the gun's own space
_D = """import importlib.util, os
import numpy as np
_s = importlib.util.spec_from_file_location('bones', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'riot_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
AT, AS = %r, %r


def dim(part, p):
    q = np.asarray(p, float) + AT
    return np.asarray(W.dim(AS.get(part, part), q), float)
"""
DIMS = {n: _D % (tuple(float(v) for v in AT[ALL[n][1]]) if ALL[n][1] else (0.0, 0.0, 0.0), dict(wrist='wood', spinef='spine', ringed='pump', cbrass='brass', cred='red')) for n in ALL}
HID = ('hbrass', 'hred', 'mbrass', 'mred', 'spring')
_c = (14.5, 0, -3.6)
CAMS = dict(all=((.26, 1, .26), (19, 0, -3.6), 108, 0, .36), right=((-.22, -1, .26), _c, 88, 0, .36), hero=((-.22, -1, .26), _c, 88, 0, .36), left=((.26, 1, .26), _c, 88, 0, .36), long=((-.22, -1, .26), (19, 0, -3.6), 102, 0, .36), longl=((.26, 1, .26), (19, 0, -3.6), 102, 0, .36), eye=((-.96, .16, .34), (8, 0, 0), 84, 0, .80), butt=((-.36, 1, .42), (-14, 0, -6), 56, 0, .62),
            muzzle=((.80, -1, .34), (52, 0, -1.0), 40, 0, .70))
STAGE = 'dict(fstop=9,wall=95,exp=1.0)'
WHOLE = dict(whole_own=('barrel', 'front', 'stock', 'sight'), whole_duck=('barrel_duck', 'front_ringed', 'stock_none', 'sight_ghost'), whole_long=('barrel_long', 'front', 'stock_cuff', 'sight'), whole_apart=())

if __name__ == '__main__':
    sections.run(globals())
