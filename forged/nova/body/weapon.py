import numpy as np
D = {'coil': 0.6, 'core': 0.4, 'pip1': 1.5}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'receiver':
        x, y, z = p.T
        q = np.where((np.hypot(y, z) < 2.55) & (x > 14.5) & (x < 23), q * .22, q)
    return q
