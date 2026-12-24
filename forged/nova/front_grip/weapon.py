import numpy as np
D = {'coil': 0.6}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'shell':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 2.1, q * .22, q)
    return q
