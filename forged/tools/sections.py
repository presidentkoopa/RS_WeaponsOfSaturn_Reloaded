"""A gun in sections, for this set: what every make.py here needs beside its shapes (after examples/brutality_rifle/make.py, the first one he passed).

    python make.py [piece ...] [coarse=2]  |  looks  |  whole  |  together [whole_...]        a folder a piece: parts.npz, weapon.json, weapon.py (what each part is worth in the picture), look.py

ALL: name -> (build, its joint in AT or None, {part: triangles}, {part: worth}).  WHOLE: a folder for each build that is photographed -> its pieces (the body is always in it)."""
import json
import math
import os
import re
import shutil
import sys

import numpy as np


def bones(HERE, folder, rough):
    """The shapes of a gun he passed, to be cut apart: (its module, with_last). with_last(make, last) makes one of its parts with one more thing done to it just before it is a mesh."""
    import importlib.util
    from forge2.forged.kit.solids import Vol
    s = importlib.util.spec_from_file_location(folder + '_bones', os.path.join(HERE, '..', folder, 'weapon.py'))
    W = importlib.util.module_from_spec(s)
    s.loader.exec_module(W)

    class Cutting(Vol):
        last = None

        def mesh(self, *a, **k):
            if Cutting.last:
                Cutting.last(self)
            return Vol.mesh(self, *a, **k)

    def with_last(make, last, *a):
        Cutting.last = last
        try:
            return make(*a)
        finally:
            Cutting.last = None
    W.Vol = Cutting
    W.vol = lambda x, y, z, vox=.03: Cutting(x, y, z, vox * rough[0])
    return W, with_last


DIM = """import importlib.util, os
import numpy as np
_s = importlib.util.spec_from_file_location('bones', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', %r, 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
AT, AS = %r, %r


def dim(part, p):                                # what a place was worth on the gun he passed, in the gun's own space
    q = np.asarray(p, float) + AT
    return np.asarray(W.dim(AS.get(part, part), q), float)
"""


def look(G, n, lo, hi, pre=''):
    r, c = np.linalg.norm(hi - lo) / 2, (lo + hi) / 2
    t = open(os.path.join(G['HERE'], 'look_all.py')).read()
    for q in re.findall(r'^#<.*$', t, re.M):                                 # "#< ../mp40/look_all.py": that gun's surfaces, to be used here too
        u = open(os.path.join(G['HERE'], q[2:].strip())).read()
        t = t.replace(q, u[u.index('\ndef ') + 1:u.index('\nif NAME')])
    if n == 'body' and G.get('HUNG') and G['HUNG'].look:                      # what hangs on it (tools/hangs.py): its surfaces last
        t += '\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'look_hangs.py')).read() + ';'.join("MT[%r]=%s(%r).m" % (k, v, k) for k, v in G['HUNG'].look.items()) + '\n'
    return t.replace('@N@', n).replace('@P@', pre).replace('@R@', '%.2f' % r).replace('@C@', '%.2f,%.2f,%.2f' % tuple(c)).replace('@K@', repr({k: v[0] for k, v in G['ALL'][n][2].items() if isinstance(v, tuple)}))


def pieces(G, names, kw):
    from forge2.forged.kit.solids import save
    G['ROUGH'][0] = float(kw.get('coarse', 1))
    for n in names or G['ALL']:
        d = os.path.join(G['HERE'], n)
        os.makedirs(d, exist_ok=True)
        build, joint, made, worth, *same = G['ALL'][n]
        Q = build()
        if n == 'body' and G.get('HUNG'):                                # what hangs on it: parts of their own (tools/hangs.py)
            Q, made = dict(Q, **G['HUNG'].parts()), dict(made, **G['HUNG'].made)
        if joint:
            Q = {k: ((q[0] - np.array(G['AT'][joint])).astype(np.float32), *q[1:]) for k, q in Q.items()}
        assert set(Q) == set(made), set(Q) ^ set(made)
        save(os.path.join(d, 'parts.npz'), Q)
        json.dump(dict(parts={k: t if isinstance(t, tuple) else ('steel', t) for k, t in made.items()}, pack='plain', sky='gun', **(dict(same=same[0]) if same else {})), open(os.path.join(d, 'weapon.json'), 'w'))
        a = np.vstack([q[0] for q in Q.values()])
        code = 'import numpy as np\nD = %r\n\n\ndef dim(part, p):\n    q = np.full(len(p), D.get(part, 1.0))\n' % worth
        for part, line in G.get('INSIDE', {}).get(n, {}).items():        # places nobody sees: a line of numpy that says where
            code += '    if part == %r:\n        x, y, z = p.T\n        q = np.where(%s, q * .22, q)\n' % (part, line)
        if n in G.get('DIMS', {}):                                      # or the gun it was made from says it, place by place
            code = G['DIMS'][n]
        else:
            code += '    return q\n'
        open(os.path.join(d, 'weapon.py'), 'w').write(code)
        open(os.path.join(d, 'look.py'), 'w').write(look(G, n, a.min(0) - .05, a.max(0) + .05))
        print('== %s: %d parts, %d triangles meant, %s to %s' % (n, len(Q), sum(t[1] if isinstance(t, tuple) else t for t in made.values()), a.min(0).round(1), a.max(0).round(1)), flush=True)


def looks(G):
    """The colours again, no shape touched."""
    for n in G['ALL']:
        f = os.path.join(G['HERE'], n, 'parts.npz')
        if os.path.exists(f):
            z = np.load(f)
            a = np.vstack([z[k] for k in z.files if k.endswith('_v')])
            open(os.path.join(G['HERE'], n, 'look.py'), 'w').write(look(G, n, a.min(0) - .05, a.max(0) + .05))


def whole(G, name, low=False):
    """A folder with the gun put together, for its picture only."""
    HERE, d = G['HERE'], os.path.join(G['HERE'], name)
    os.makedirs(d, exist_ok=True)
    Q, spec, txt, go = {}, {}, '', []
    for i, n in enumerate(('body',) + tuple(G['WHOLE'][name])):
        z, pre, j = np.load(os.path.join(HERE, n, 'parts.npz')), 'q%d_' % i, G['ALL'][n][1]
        ks = [k[:-2] for k in z.files if k.endswith('_v')]
        a = np.vstack([z[k + '_v'] for k in ks])
        for k in ks:
            for e in ('_v', '_f', '_c', '_n', '_uv'):
                if k + e in z.files:
                    Q[pre + k + e] = z[k + e]
            spec[pre + k] = ('steel', 0)
            go.append((pre + k, [float(v) for v in (G['AT'][j] if j else (0, 0, 0))]))
        for k, (v, f) in G.get('PANES', {}).get(n, lambda: {})().items():
            Q[pre + k + '_v'], Q[pre + k + '_f'], spec[pre + k] = v, f, ('steel', 0)
            go.append((pre + k, [float(v) for v in G['AT']['top']]))
        if n == 'body' and G.get('COUNTER'):                               # the number the game will put there
            import counters
            v, f = counters.figures(G['COUNTER'], G['COUNTER'].get('says', '8'))
            Q[pre + 'count_v'], Q[pre + 'count_f'], spec[pre + 'count'] = v, f, ('steel', 0)
            go.append((pre + 'count', [0.0, 0.0, 0.0]))
        txt += look(G, n, a.min(0), a.max(0), pre) + '\nfor _k in list(MT):\n    if _k[:1]!="q" or not _k[1:2].isdigit():MT[%r+_k]=MT.pop(_k)\n' % pre
    txt += "h=M('count');h.set(Base_Color=(.02,.30,.06),Roughness=.5,Emission_Color=(.10,1.0,.22),Emission_Strength=1.5);MT['q0_count']=h.m\nh=M('dial');h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=.09,Coat_Weight=.6,Coat_Roughness=.03);MT['q0_dial']=h.m\n"
    txt += 'GO=%r\nHID=%r\ndef pose(shot):\n    bpy.context.scene.cycles.tile_size=8192      # in one go: a big picture in tiles is written to drive C: as it is made, and C: was full on 2026-12-24\n    for k,p in GO:\n        if k in bpy.data.objects:bpy.data.objects[k].location=p\n    for o in bpy.data.objects:\n        if o.name.split("_",1)[-1].split(".")[0] in HID:o.hide_render=True\n' % (go, G.get('HID', ()))
    np.savez(os.path.join(d, 'parts.npz'), **Q)
    np.savez_compressed(os.path.join(d, 'extra.npz'), **{k: q for k, q in Q.items() if k[3:8] in ('glass', 'cross', 'count')})      # small: with it the gun can be put together where the big models are not (bake_local.py)
    json.dump(dict(parts=spec, pack='plain', sky='gun'), open(os.path.join(d, 'weapon.json'), 'w'))
    open(os.path.join(d, 'look.py'), 'w').write(txt + 'CAM=%r\nSTAGE=%s\n' % (G['CAMS'], G.get('STAGE', 'dict(fstop=16,wall=90,exp=.85)')))


def together(G, name):
    """The same folder with the game's copies in it and their pictures side by side: what is photographed on his card is what the game gets."""
    from PIL import Image
    d, Z, W, H = os.path.join(G['HERE'], name), {}, 6144, 3072
    where = [(0, 0, .5, 1), (.5, 0, .25, .5), (.75, 0, .25, .5), (.5, .5, .25, .5), (.75, .5, .125, .25), (.875, .5, .125, .25), (.75, .75, .125, .25)] if len(G['WHOLE'][name]) > 4 else [(0, 0, .5, 1), (.5, 0, .25, .5), (.75, 0, .25, .5), (.5, .5, .25, .5), (.75, .5, .25, .5)]
    out = dict(detail_n=Image.new('RGB', (W, H), (128, 128, 255)), bend=Image.new('L', (W, H), 128))
    for i, n in enumerate(('body',) + tuple(G['WHOLE'][name])):
        x, y, w, h = where[i]
        z = np.load(os.path.join(G['HERE'], n, 'low.npz'))
        for k in z.files:
            a = z[k]
            if k.endswith('_uv'):
                a = np.stack([x + a[..., 0] * w, y + a[..., 1] * h], -1).astype(np.float32)
            Z['q%d_%s' % (i, k)] = a
        for k, m in out.items():
            q = Image.open(os.path.join(G['HERE'], n, k + '.png')).convert(m.mode)
            m.paste(q.resize((round(w * W), round(h * H)), Image.BOX if k == 'detail_n' else Image.BILINEAR), (round(x * W), round(y * H)))
    P = np.load(os.path.join(d, 'extra.npz' if os.path.exists(os.path.join(d, 'extra.npz')) else 'parts.npz'))
    Z.update({k: P[k] for k in P.files if k[3:8] in ('glass', 'cross', 'count')})
    np.savez_compressed(os.path.join(d, 'low.npz'), **Z)
    for k, m in out.items():
        m.save(os.path.join(d, k + '.png'), compress_level=6)


def run(G):
    a = sys.argv[1:]
    names, kw = [x for x in a if '=' not in x], dict(x.split('=') for x in a if '=' in x)
    if names[:1] == ['together']:
        for k in names[1:] or G['WHOLE']:
            together(G, k)
        return
    if names in (['looks'], ['whole']):
        looks(G)
    else:
        pieces(G, names, kw)
    if names != ['looks']:
        for k, q in G['WHOLE'].items():
            if all(os.path.exists(os.path.join(G['HERE'], n, 'parts.npz')) for n in ('body',) + tuple(q)):
                whole(G, k)
