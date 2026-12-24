"""The six ammo looks on a gun, before there is a pack (his word, 2026-12-24 15:38: "there shoulkd be six of them in total"): the very shapes forge2/ammo_looks.py puts in the game, at the places SIX says in the gun's make.py.

    python six.py <out.jpg> <gun>[:build] ...        a row a gun: Number in the Gun, Screen, Side Counter, Light Bar, Number on a Line, Big Arc. Seen from where the eye is; the side one from its side."""
import importlib.util
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
from forge2 import ammo, ammo_looks as AL, view  # noqa: E402

D = np.load(os.path.join(HERE, '..', '..', '..', 'forge2', 'kit', 'ammo.npz'))
NAMES = ['Number in the Gun', 'Screen', 'Side Counter', 'Light Bar', 'Number on a Line', 'Big Arc']
GREEN, DIM, STEEL, GLASS = (70, 255, 110), (30, 130, 55), (78, 82, 90), (10, 13, 12)
TONE = dict(brass=(205, 160, 70), red=(165, 28, 22), wood=(135, 78, 38), black=(44, 45, 48), steel=(150, 153, 158), blued=(62, 66, 76))


def tone(k):
    k = re.sub(r'\d+$', '', k.split('_', 1)[1])
    if 'brass' in k or k in ('bead', 'mark'):
        return TONE['brass']
    if k in ('red', 'cred', 'shull', 'follower', 'telescope'):
        return TONE['red']
    if k in ('stock', 'pump', 'wrist', 'forend', 'gripl', 'gripr', 'cuff', 'cord') and True:
        return TONE['wood']
    if k in ('lower', 'grip', 'shell', 'pad', 'bell', 'ringed', 'dial'):
        return TONE['black']
    if k in ('strap', 'bolt', 'staples', 'butt', 'heel', 'nut', 'bars', 'handle', 'slide', 'hammer') or 'screw' in k or 'pin' in k:
        return TONE['steel']
    return TONE['blued']


def gun(g, build):
    d = os.path.join(HERE, '..', g, 'whole_' + build)
    z, t = np.load(d + ('/low.npz' if os.path.exists(d + '/low.npz') else '/parts.npz')), open(d + '/look.py').read()      # (the light copies, when it has been put together: far quicker)
    go, hid = dict(eval(re.search(r'^GO=(.*)$', t, re.M).group(1))), eval(re.search(r'^HID=(.*)$', t, re.M).group(1))
    out, body = [], []
    for k in json.load(open(d + '/weapon.json'))['parts']:
        n = k.split('_', 1)[1]
        if n in hid or n in ('count', 'glass', 'cross'):
            continue
        v, f = z[k + '_v'].astype(float) + np.array(go.get(k, (0, 0, 0))), z[k + '_f']
        out.append((v, f, np.zeros((len(v), 2)), np.full((4, 4, 3), tone(k), np.uint8), None))
        if k.startswith('q0_'):
            body.append(v[f])
    return out, np.concatenate(body), np.concatenate([o[0] for o in out])


def mesh(v, f, c):
    v, f = np.asarray(v, float), np.asarray(f, int)
    return v, np.r_[f, f[:, ::-1]], np.zeros((len(v), 2)), np.full((4, 4, 3), c, np.uint8), None


def words(text, C, A, B, size, big, high, font=0):
    n, out, w = np.cross(A, B), [], [2.25 if high > 1.5 else 1.05] * len(text)
    x = -(len(text) - 1) / 2 * w[0]
    for i, k in enumerate(text):
        g, t = D['%d_%s_v' % (font, k)], D['%d_%s_t' % (font, k)]
        p = np.c_[(g[:, 0] - float(D['%d_%s_w' % (font, k)]) / 2) * high, (g[:, 1] - .5) * high]
        out.append(mesh(C + A * ((p[:, :1] + x + i * w[0] + big[0]) * size) + B * ((p[:, 1:] + big[1]) * size) + n * .03, t, GREEN))
    return out


def light(F):
    V, T, U = np.array(F.V), np.array(F.T), np.array([u for u, _ in F.U])
    return [mesh(V, T[(U[T[:, 0]] < .5) == b], c) for b, c in ((True, GREEN), (False, DIM)) if ((U[T[:, 0]] < .5) == b).any()]


def look(P, tris, allv, st, says, spare='120'):
    A, B = AL.E if hasattr(AL, 'E') else (ammo.A, ammo.B)
    if st == 6:
        x, s, n = P['arc']
        near = allv[(allv[:, 0] > x - 40) & (allv[:, 0] < x + 8)]
        C = np.array((x, np.percentile(near[:, 1], 99.8) + 12.4 * s, np.percentile(near[:, 2], 99.8) + 2.2 * s))
        F, T, U = ammo.ring(n)
        q = F[n]
        return [mesh(C + A * q[:, :1] * s + B * q[:, 1:] * s, T, GREEN)] + words(says, C, A, B, s, (0, 0), 2.25) + words(spare, C, A, B, s, (6.2, -.4), 1.0)
    AL.PLACE['It'] = P
    o = AL.looks('It', tris)[st]
    out = []
    if o.get('metal'):
        V, N, U, T = o['metal'].done()
        g = U[T[:, 0], 0] > .5
        out += [mesh(V, T[q], c) for q, c in ((g, GLASS), (~g, STEEL)) if q.any()]
    for k in ('decor', 'gauge', 'line'):
        if o.get(k):
            out += light(o[k][-1])
    if not o.get('noglow'):
        s = o['s'][0] if isinstance(o['s'], tuple) else o['s']
        text = says.zfill(2) if o.get('pad') else says
        out += words(text, o['C'], o['A'], o['B'], s, o.get('big', (0, 0)), 2.25)
        if o.get('small'):
            out += words(spare, o['C'], o['A'], o['B'], s, (o['small'][0] + 1.05, o['small'][1]), 1.0)
    return out


def main(out, guns, size=(700, 470)):
    from PIL import Image, ImageDraw
    sheet = Image.new('RGB', (size[0] * 6, size[1] * len(guns)), (0, 0, 0))
    for r, q in enumerate(guns):
        g, _, b = q.partition(':')
        s = importlib.util.spec_from_file_location('mk_' + g, os.path.join(HERE, '..', g, 'make.py'))
        G = importlib.util.module_from_spec(s)
        s.loader.exec_module(G)
        M, tris, allv = gun(g, b or 'own')
        hold = getattr(G, 'SEEN', dict(at=(2, 1.0, 0), far=30))
        for i in range(6):
            L = look(G.SIX, tris, allv, i + 1, G.COUNTER.get('says', '8'))
            c = np.array(hold['at'], float) if i != 2 else np.array((G.SIX['side'][0], 1.0, G.SIX['side'][1]))
            d = np.array((-1, .30, .62) if i != 2 else (-.45, 1, .35))
            if i == 5:
                c = c + (4, 5 * G.SIX['arc'][1], 1)
            e = c + d / np.linalg.norm(d) * hold['far'] * (1.35 if i == 5 else 1 if i != 2 else .85)
            im = view.draw(M + L, e, c, size=size, fov=42, over=1)
            im = im if hasattr(im, 'convert') else Image.fromarray(np.asarray(im).astype(np.uint8))
            im = im.convert('RGB').point(lambda v: min(255, int(v * 1.35)))
            ImageDraw.Draw(im).text((8, 6), '%s: %s' % (q, NAMES[i]), fill=(255, 230, 90))
            sheet.paste(im, (i * size[0], r * size[1]))
    sheet.save(out, quality=92)
    print(sheet.size)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
