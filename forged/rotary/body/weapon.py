import numpy as np
D = {'armature': 0.6, 'star': 0.5, 'cbrass': 1.3, 'clead': 1.3, 'brass1': 1.3, 'lead1': 1.3}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'housing':
        x, y, z = p.T
        q = np.where(np.hypot(y, z) < 5.3, q * .22, q)
    if part == 'ammobox':
        x, y, z = p.T
        q = np.where((x > 7.02) & (x < 14.98) & (y > -9.98) & (y < 0.18) & (z > -20.05), q * .22, q)
    return q
