import numpy as np
D = {'core': 0.6, 'hoops': 0.6, 'window1': 1.5}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    if part == 'hull':
        x, y, z = p.T
        q = np.where(((np.hypot(y, z) < 4.6) & (x > 23.5) & (x < 36)) | ((np.hypot(x-17.0, z+2.6) < 4.2) & (y > 1.2) & (y < 6.9)), q * .22, q)
    if part == 'canopy':
        x, y, z = p.T
        q = np.where(z < 3.6, q * .22, q)
    return q
