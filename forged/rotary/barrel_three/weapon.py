import numpy as np
D = {'spine': 0.5}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'cage':
        x, y, z = p.T
        q = np.where((np.hypot(y,z) < 5.5) & (x > 2) & (x < 20), q * .22, q)
    return q
