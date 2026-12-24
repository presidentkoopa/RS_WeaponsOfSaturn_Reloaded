import numpy as np
D = {'spine': 0.5}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'drum1':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 2.4, q * .22, q)
    if part == 'drum2':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 2.4, q * .22, q)
    return q
