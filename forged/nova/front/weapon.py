import numpy as np
D = {'glow': 0.4}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'hood':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 2.3, q * .22, q)
    return q
