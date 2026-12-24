import numpy as np
D = {'engine': 0.55, 'cord': 0.8, 'guide': 0.5, 'link0': 1.3, 'link1': 1.3}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'casing':
        x, y, z = p.T
        q = np.where((abs(y) < 1.45) | ((x > 7) & (x < 15) & (abs(y) < 4.2) & (z > -.6) & (z < 8.4)), q * .22, q)
    if part == 'cord':
        x, y, z = p.T
        q = np.where(x > 4.4, q * .22, q)
    if part == 'engine':
        x, y, z = p.T
        q = np.where(abs(y) < 1.3, q * .22, q)
    return q
