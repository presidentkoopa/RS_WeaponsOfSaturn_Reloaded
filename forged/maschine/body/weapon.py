import numpy as np
D = {'telescope': 0.35, 'follower': 0.35, 'bolt': 0.9, 'cbrass': 1.0, 'clead': 1.0, 'bar': 1.2}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'receiver':
        x, y, z = p.T
        q = np.where(np.hypot(y, z) < 1.66, q * .22, q)
    if part == 'magazine':
        x, y, z = p.T
        q = np.where((abs(y) < 1.18) & (abs(x-23.40-0.0095*(-z-1.9)**2) < 3.14), q * .22, q)
    if part == 'well':
        x, y, z = p.T
        q = np.where((abs(y) < 1.42) & (abs(x-23.40-0.0095*(-z-1.9)**2) < 3.6) & (z > -8.3), q * .22, q)
    return q
