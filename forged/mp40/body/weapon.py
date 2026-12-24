import numpy as np
D = {'telescope': 0.35, 'follower': 0.35, 'bolt': 0.9, 'lower': 1.05, 'cbrass': 1.0, 'clead': 1.0}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'tube':
        x, y, z = p.T
        q = np.where(np.hypot(y, z) < 2.1, q * .22, q)
    if part == 'magazine':
        x, y, z = p.T
        q = np.where((abs(x-24.40) < 1.88) & (abs(y) < 1.07), q * .22, q)
    if part == 'well':
        x, y, z = p.T
        q = np.where((abs(x-24.40) < 2.12) & (abs(y) < 1.30) & (z > -7.6), q * .22, q)
    return q
