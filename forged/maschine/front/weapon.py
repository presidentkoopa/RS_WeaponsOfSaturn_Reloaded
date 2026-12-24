import numpy as np
D = {'hot': 0.3}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'shell':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 1.7, q * .22, q)
    if part == 'glbarrel':
        x, y, z = p.T
        q = np.where(np.hypot(y,z-(-6.05)) < 2.16, q * .22, q)
    return q
