import numpy as np
D = {}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'box':
        x, y, z = p.T
        q = np.where((y > -3.15) & (y < -.85) & (x > -2.65) & (x < 4.1) & (abs(z) < 2.3), q * .22, q)
    return q
