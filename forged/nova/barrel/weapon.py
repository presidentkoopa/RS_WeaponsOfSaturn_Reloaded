import numpy as np
D = {'tube': 0.7}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'tube':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 1.1, q * .22, q)
    return q
