import numpy as np
D = {}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'ribs':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 2.4, q * .22, q)
    if part == 'mouth':
        x, y, z = p.T
        q = np.where((np.hypot(y,z) < 2.4) & (x < 27), q * .22, q)
    return q
