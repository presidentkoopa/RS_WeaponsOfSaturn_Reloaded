"""What hangs on this set's guns and rides their momentum (his word, 2026-12-24 19:06 and 19:14: "Straps, cords, hoses, tags and chains are parts of their own"; the skill, "What moves on a gun").

    HUNG = hangs.<gun>(k)         HUNG.parts()   {part: mesh}, for body(): each swinging thing a part of its own, and what it is tied by (an eye, a gland, a knot), which stays on the gun
                                  HUNG.made      {part: triangles}
                                  HUNG.look      {part: its surface in look_hangs.py}
                                  HUNG.sways     for the set file: Gun(sways=[Sway(**q) for q in HUNG.sways])

All of it is tied to the BODY: never to a part that he can take off. Modelled hanging, with the gun held level. x ahead, y to its left, z up, cm."""
import math

import numpy as np

from forge2.forged.kit import bin as B
from forge2.forged.kit.solids import Vol, join, spline, turned

A = lambda *q: np.array(q, float)


class Hung:
    def __init__(self):
        self.q, self.made, self.look, self.sways = {}, {}, {}, []

    def add(self, name, mesh, tris, look):
        self.q[name], self.made[name], self.look[name] = mesh, tris, look
        return self

    def sway(self, parts, at, to=None, stiff=0.0, most=75.0, on='', rides='body'):
        q = dict(parts=list(parts), at=tuple(round(float(v), 3) for v in at), stiff=stiff, most=most)
        q.update({} if to is None else dict(to=tuple(round(float(v), 3) for v in to)), **(dict(on=on) if on else {}), **(dict(rides=rides) if rides != 'body' else {}))
        self.sways.append(q)
        return self

    def parts(self):
        return dict(self.q)


# ---------------------------------------------------------------- the pieces they are made of
def eye(p, s=1, r=.46, wire=.13, out=.62):
    """A staple on a round foot, on the gun's side at p. s: +1 its left, -1 its right. Gives (mesh, where a thing hangs in it)."""
    x, y, z = p
    foot = turned([(-.12, 0), (-.12, r * 1.55), (.07, r * 1.55), (.13, r * 1.40), (.13, 0)], (0, 0, 0), 'y', 28)
    t = np.linspace(-math.pi / 2, math.pi / 2, 16)
    loop = np.vstack([(0, 0, -r), np.c_[0 * t, .10 + (out - .10) * np.cos(t), r * np.sin(t)], (0, 0, r)])
    v = [foot, B.tube(loop, wire, 10)]
    m = join([(np.c_[q[0][:, 0] + x, q[0][:, 1] * s + y, q[0][:, 2] + z].astype(np.float32), q[1] if s > 0 else q[1][:, ::-1], q[2]) for q in v])
    return m, A(x, y + s * (out - wire * .2), z - .12)


def links(p, long, link=.80, wire=.115, lean=(0, 0, 0)):
    """A chain down from p."""
    p = A(*p)
    return B.chain(np.array([p + A(0, 0, wire * 1.2), p + A(*lean) * .5 - A(0, 0, long / 2), p + A(*lean) - A(0, 0, long)]), link=link, wire=wire)


def lace(p, long, wide=.95, thick=.20, bow=(0, 0), across=(1, 0, 0), seed=0):
    """A flat leather lace down from p, its end cut on the slant; not quite straight."""
    p, g = A(*p), np.random.default_rng(seed)
    P = [p + A(bow[0] * t * t + .10 * math.sin(5 * t + seed), bow[1] * t * t + .08 * math.sin(4 * t + 2 * seed), .12 - long * t) for t in np.linspace(0, 1, 6)]
    return B.strap(P, wide, thick, across=across, stitch=False)[0]


def knot(p, r=.42, wire=.20, turn=0.0):
    """Two turns of a lace, pulled tight."""
    t = np.linspace(0, 4 * math.pi, 60)
    P = np.c_[r * np.cos(t + turn), r * .95 * np.sin(t + turn), .20 * np.sin(t / 2 + turn) + .16 * np.cos(1.5 * t)]
    return B.tube(P + A(*p), wire, 10)


def hose(a, b, down, out=0.0, r=.42, ribs=0, n=60, gland=.0, m=18):
    """Between two glands, with a belly: `down` cm lower in the middle, `out` cm further from the gun (+y left). Gives (hose, glands)."""
    a, b = A(*a), A(*b)
    t = np.linspace(0, 1, n)
    k = (4 * t * (1 - t)) ** .85
    P = a + (b - a) * t[:, None] + np.outer(k, A(0, out, -down))
    R = np.full(n, float(r))
    if ribs:
        n = ribs * 6
        t = np.linspace(0, 1, n)
        k = (4 * t * (1 - t)) ** .85
        P = a + (b - a) * t[:, None] + np.outer(k, A(0, out, -down))
        R = r * (1 + .11 * np.cos(np.arange(n) * 2 * math.pi / 6))
    g = []
    w = r * 1.42 + gland
    for e, u in ((a, P[4] - P[0]), (b, P[-5] - P[-1])):
        u = u / np.linalg.norm(u)
        g.append(B.tube(np.array([e - u * .9, e - u * .85, e + u * .10, e + u * .14, e + u * .75, e + u * .80]), np.array([w * .8, w, w, w * .84, w * .84, w * .74]), 6 if not ribs else 20))
    return B.tube(P, R, m), join(g)


def tag(p, k=1, wide=2.35, tall=4.1, thick=.15, vox=.020):
    """A plate with round ends, a rolled rim, a hole, and nothing on it. Hung at p by its hole."""
    v = Vol((-wide / 2 - .2, wide / 2 + .2), (-.25, .25), (-tall - .2, .75), vox)
    r = .75
    d = v.map(lambda x, z: r - np.hypot(np.maximum(np.abs(x) - wide / 2 + r, 0), np.maximum(np.abs(z + tall / 2 - .42) - tall / 2 + r, 0)))
    v.add(v.plate(np.asarray(d, np.float32), thick / 2, r=.03))
    w = np.asarray(d, np.float32)[:, None, :]
    v.add(np.broadcast_to(np.minimum(.085 - np.abs(w - .10), thick / 2 + .045 - np.abs(v.Y)), np.broadcast_shapes(v.X.shape, v.Y.shape, v.Z.shape)).astype(np.float32), .04)
    v.cut(v.rody(0, 0, .20, -9, 9), .02)
    m = v.mesh()
    a = math.radians(9 * k)
    c, s = math.cos(a), math.sin(a)
    q = m[0] @ np.array(((c, s, 0), (-s, c, 0), (0, 0, 1)))
    return (q + A(*p)).astype(np.float32), m[1], m[2]


def cloth(p, long, w0=.8, w1=4.2, seed=1, yaw=0.0, thick=.10):
    """A corner of rag below a knot: narrow and pinched above, wide and folded below, its edge torn."""
    g = np.random.default_rng(seed)
    nu, nv = 64, 60
    u, t = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv), indexing='ij')
    ph = g.uniform(0, 6.28, 4)
    w = (w0 + (w1 - w0) * t ** .75) / 2
    amp = .16 + .52 * t ** .8
    fold = amp * (np.sin(4.6 * u + ph[0]) + .45 * np.sin(8.3 * u + ph[1] + 1.4 * t)) * (1 - .25 * t)
    end = long * (1 + .10 * np.sin(2.1 * u + ph[2]) - .20 * u * u + .035 * np.sin(13 * u + ph[3]))
    x, z = u * w * .86 + .22 * t * t * math.sin(ph[3]), -t * end
    c, s = math.cos(yaw), math.sin(yaw)
    P = np.stack([x * c - fold * s, x * s + fold * c, z], -1)
    du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1)
    N = np.cross(du, dv)
    N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
    V = np.concatenate([(P + N * thick / 2).reshape(-1, 3), (P - N * thick / 2).reshape(-1, 3)])
    i, j = np.arange(nu - 1)[:, None], np.arange(nv - 1)[None]
    a, b, d, e = (i * nv + j).ravel(), ((i + 1) * nv + j).ravel(), ((i + 1) * nv + j + 1).ravel(), (i * nv + j + 1).ravel()
    k = nu * nv
    F = [np.c_[a, b, d], np.c_[a, d, e], np.c_[a, d, b] + k, np.c_[a, e, d] + k]
    rim = np.r_[np.arange(nu) * nv, (nu - 1) * nv + np.arange(1, nv), np.arange(nu - 2, -1, -1) * nv + nv - 1, np.arange(nv - 2, 0, -1)]
    q = np.roll(rim, -1)
    F += [np.c_[rim, rim + k, q + k], np.c_[rim, q + k, q]]
    F = np.vstack(F)
    X = V[F]
    if np.einsum('ij,ij->i', X[:, 0], np.cross(X[:, 1], X[:, 2])).sum() < 0:
        F = F[:, ::-1]
    bend = np.zeros(len(V))
    bend[np.r_[rim, rim + k]] = .5
    return (V + A(*p)).astype(np.float32), np.ascontiguousarray(F.astype(np.int32)), bend.astype(np.float32)


def empty_case(p, long=2.6, r=.62, neck=0.0):
    """A spent case hung by its rim end, mouth down: a hole through its head and the cord's knot in it."""
    x, y, z = p
    n = neck or r * .985
    prof = [(0, .10), (0, r * .97), (-.13, r * 1.0), (-.20, r * .84), (-.36, r * .84), (-.44, r), (-long * .72, r * .985), (-long * .80, n), (-long, n), (-long, n - .06), (-long * .80, n - .06), (-.55, r - .10), (-.50, .10), (0, .10)]
    return turned([(a, b) for a, b in prof], (x, y, z), 'z', 36)


# ================================================================ gun by gun
def riot(k=1):
    """Its sling, cut: it caught on something once. What is left hangs from the steel strap behind the hand: two pieces, a buckle between them."""
    h = Hung()
    e, p = eye((-10.9, 1.42, -8.6), out=.95, r=.62, wire=.16)
    h.add('slingeye', e, 900, 'hg_iron')
    q = p - A(0, 0, .2)
    b1 = q - A(.25, 0, 8.2)
    s1, t1 = B.strap([q + A(0, .16, -.1), q + A(.02, .20, -2.6), q + A(-.10, .10, -5.4), b1 + A(0, 0, -.35)], 1.9, .30, across=(1, 0, 0))
    turn = B.strap([q + A(0, -.16, -1.8), q + A(0, -.26, -.5), q + A(0, 0, .26), q + A(0, .28, -.4), q + A(0, .30, -1.0)], 1.9, .22, across=(1, 0, 0), stitch=False)[0]
    v, f, c = B.buckle(1.9, .15)
    M = np.array(((0, 1, 0), (0, 0, 1), (-1, 0, 0)), float)                                             # along z, wide in x
    buckle = ((v @ M.T + b1).astype(np.float32), f, c)
    x = buckle[0][buckle[1]]
    if np.einsum('ij,ij->i', x[:, 0], np.cross(x[:, 1], x[:, 2])).sum() < 0:
        buckle = (buckle[0], buckle[1][:, ::-1], c)
    h.add('sling1', join([s1, turn]), 900, 'hg_leather').add('sling1st', t1, 1500, 'hg_thread').add('slingbuckle', buckle, 1400, 'hg_iron')
    s2, t2 = B.strap([b1 + A(0, .05, -.5), b1 + A(.10, .25, -2.2), b1 + A(.0, .10, -4.4), b1 + A(.35, -.05, -6.4)], 1.75, .28, across=(1, 0, 0))
    h.add('sling2', s2, 600, 'hg_leather').add('sling2st', t2, 1100, 'hg_thread')
    h.sway(['sling1', 'sling1st', 'slingbuckle'], p, stiff=.15, most=70).sway(['sling2', 'sling2st'], b1 + A(0, 0, -.5), stiff=.10, most=80, on='sling1')
    return h


def coach(k=1):
    """A lace through an eye on its left, knotted, and on the lace the head of a shell he did not want to lose."""
    h = Hung()
    e, p = eye((7.6, 2.52, -5.35), out=.60, r=.40)
    h.add('laceeye', e, 800, 'hg_iron').add('laceknot', knot(p + A(0, .02, -.45), .30, .17), 900, 'hg_leather')
    h.add('lace1', lace(p - A(0, 0, .5), 7.4, bow=(.5, .15), seed=1), 380, 'hg_leather')
    q = p - A(.35, -.25, .5)
    h.add('lace2', lace(q, 4.4, .60, bow=(-.35, .10), seed=2), 300, 'hg_leather')
    w = q + A(-.35, .10, -4.2)
    h.add('laceshell', join([turned([(-.62, 0), (-.62, 1.02), (-.52, 1.10), (-.36, 1.10), (-.30, 1.00), (.62, 1.00), (.62, .90), (-.10, .90), (-.10, 0)], w + A(0, 0, -.45), 'z', 48), knot(w + A(0, 0, -.30), .20, .13)]), 1500, 'hg_brass')
    h.sway(['laceknot', 'lace1'], p, most=75).sway(['lace2', 'laceshell'], p + A(0, .05, -.45), most=75)
    return h


def mp40(k=1):
    """Three empties on a bit of cord behind the magazine: somebody is counting."""
    h = Hung()
    e, p = eye((18.5, 2.02, -5.15), out=.62, r=.36)
    h.add('tallyeye', e, 800, 'hg_iron')
    for i, (long, dx, dy) in enumerate(((2.6, -.45, .10), (4.6, .05, .35), (3.6, .55, -.02)), 1):
        q = p + A(dx * .4, dy * .3, 0)
        P = spline([q + A(0, 0, .12), q + A(dx * .5, dy * .5, -long * .5), q + A(dx, dy, -long)], 12)
        cord = join([B.tube(P, .085, 8), knot(P[-1] + A(0, 0, -.10), .10, .08)] + ([knot(p + A(0, 0, -.16), .17, .09)] if i == 2 else []))
        h.add('tallycord%d' % i, cord, 420, 'hg_thread').add('tally%d' % i, empty_case(P[-1], 2.15, .55), 620, 'hg_brass')
        h.sway(['tally%d' % i, 'tallycord%d' % i], q, most=70)
    return h


def maschine(k=1):
    """Two tags on a short chain, ahead of the magazine. There is nothing on them."""
    h = Hung()
    e, p = eye((29.4, 2.52, -1.7), out=.62, r=.40)
    h.add('tageye', e, 800, 'hg_iron')
    c = p - A(0, 0, 2.5)
    h.add('tagchain', links(p, 2.6, .52, .075), 900, 'hg_iron')
    r = lambda q: B.tube(np.c_[0 * np.linspace(0, 1, 40), .34 * np.cos(np.linspace(0, 2 * math.pi, 40, endpoint=False)), .34 * np.sin(np.linspace(0, 2 * math.pi, 40, endpoint=False))] + q, .055, 8, close=True)
    h.add('tag1', join([tag(c + A(0, .12, -.42), 1, vox=.020 * k), r(c - A(0, 0, .12))]), 1500, 'hg_tag')
    h.add('tag2', join([tag(c + A(.12, .42, -.62), -2, vox=.020 * k), r(c + A(.05, .22, -.28))]), 1500, 'hg_tag')
    h.sway(['tagchain', 'tag1'], p, most=80).sway(['tag2'], c, most=60, on='tagchain')
    return h


def rotary(k=1):
    """The motor's red cord was a part of its own from the start (make.py, cable()): held by both ends in its glands."""
    h = Hung()
    P = spline([(-7.6, 5.25, 1.6), (-8.6, 6.55, .6), (-8.8, 7.0, -2.2), (-7.6, 6.2, -5.0), (-5.6, 4.0, -6.6), (-4.6, 2.3, -7.2)], 16)
    return h.sway(['cable'], P[6], P[-6], stiff=.6, most=22)


def saturnv(k=1):
    """The end of the chain that holds the lid down: what was left over."""
    h = Hung()
    p = A(1.55, 5.36, -1.05)
    h.add('chaintail', links(p, 6.4, .92, .17, lean=(.25, .1, 0)), 2600, 'iron')
    return h.sway(['chaintail'], p, most=65)


def nova(mx=11.6, k=1):
    """An earth lead along its right, held at both ends; and a pull of webbing under the cell, to have it out by."""
    h = Hung()
    a, b = A(4.9, -2.9, -3.55), A(17.3, -2.9, -3.75)
    q, g = hose(a, b, 4.3, -1.7, .30)
    h.add('lead', q, 1300, 'hg_rubber').add('leadglands', g, 900, 'hg_brass')
    h.sway(['lead'], a, b, stiff=.45, most=22)
    pin, s, t, p = celltab((mx - .3, 0, -13.35))
    h.add('cellpin', pin, 500, 'hg_iron').add('celltab', s, 700, 'hg_web').add('celltabst', t, 900, 'hg_thread')      # cellpin goes with the cell: wears['mag']
    return h.sway(['celltab', 'celltabst'], p, stiff=.25, most=60, rides='mag')


def celltab(at):
    """(nova) at: the middle of the cell's foot."""
    x, y, z = at
    pin = join([B.tube([(x, y - 1.15, z - .42), (x, y + 1.15, z - .42)], .13, 12)] + [B.tube([(x, y + s * 1.05, z + .25), (x, y + s * 1.05, z - .62)], .20, 12) for s in (1, -1)])
    p = A(x, y, z - .42)
    P = [p + A(.20, 0, -3.9), p + A(.22, 0, -1.6), p + A(.20, 0, -.05), p + A(0, 0, .22), p + A(-.20, 0, -.05), p + A(-.24, 0, -1.8), p + A(-.26, 0, -4.3)]
    s, t = B.strap(P, 1.55, .15, across=(0, 1, 0))
    return pin, s, t, p


def titan(k=1):
    """A fat hose over the tread plate on its right; and a chain that hangs down from it to the ground's side of things, as a petrol lorry has, for the sparks."""
    h = Hung()
    a, b = A(7.9, -6.75, 1.2), A(27.2, -7.35, -3.2)
    q, g = hose(a, b, 4.6, -2.0, .66, ribs=30)
    h.add('hose', q, 5200, 'hg_rubber').add('hoseglands', g, 1300, 'hg_iron')
    h.sway(['hose'], a, b, stiff=.6, most=16)
    e, p = eye((9.2, 6.02, -5.2), out=.80, r=.50, wire=.16)
    h.add('eartheye', e, 900, 'hg_iron')
    m = p - A(0, 0, 5.9)
    h.add('earth1', links(p, 6.1, .92, .14), 1900, 'hg_iron').add('earth2', links(m - A(0, 0, .15), 6.6, .92, .14, lean=(.3, 0, 0)), 2000, 'hg_iron')
    h.sway(['earth1'], p, most=80).sway(['earth2'], m, most=80, on='earth1')
    return h


def saw(k=1):
    """Its fuel line, out of the tank in the handle; and the rag he wipes it with, tied round the bottom bar."""
    h = Hung()
    a, b = A(-3.4, 1.75, -4.75), A(4.7, 4.25, -3.7)
    q, g = hose(a, b, 3.0, 1.1, .36)
    h.add('fuelline', q, 1300, 'hg_fuel').add('fuelclips', g, 900, 'hg_iron')
    h.sway(['fuelline'], a, b, stiff=.5, most=24)
    p = A(-7.6, 1.55, -6.1)
    h.add('ragknot', join([knot(p + A(0, -.15, .35), .62, .40, .4), knot(p + A(.1, 0, .05), .45, .34, 1.7)]), 1600, 'hg_rag')
    h.add('rag1', cloth(p + A(-.15, .12, 0), 8.4, .9, 4.6, 3, .35), 1500, 'hg_rag').add('rag2', cloth(p + A(.35, .55, .1), 6.2, .8, 3.8, 8, -.3), 1300, 'hg_rag')
    h.sway(['rag1'], p, most=70).sway(['rag2'], p + A(.3, .4, 0), most=70)
    return h


def knuckles(p, k=1):
    """Five links of a chain that was longer, on a staple at the little finger's end. p: where, on the band."""
    h = Hung()
    x, y, z = p
    st = B.tube(np.c_[x + .36 * np.cos(np.linspace(0, math.pi, 14)), np.full(14, y), z + .10 - .62 * np.sin(np.linspace(0, math.pi, 14))], .115, 10)
    q = A(x, y, z - .42)
    h.add('brokeneye', st, 420, 'hg_iron').add('broken', links(q, 3.5, .82, .125), 1700, 'hg_iron')
    return h.sway(['broken'], q, most=70)
