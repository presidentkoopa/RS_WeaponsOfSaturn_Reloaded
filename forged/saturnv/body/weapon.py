import numpy as np
D = {'rocket1': 1.4, 'bright1': 1.4, 'band1': 1.4, 'nozzle1': 1.4}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'breech':
        x, y, z = p.T
        q = np.where((np.hypot(y,z) < 1.8) & (x < 7), q * .22, q)
    if part == 'nose':
        x, y, z = p.T
        q = np.where(np.hypot(y,z) < 1.8, q * .22, q)
    return q
