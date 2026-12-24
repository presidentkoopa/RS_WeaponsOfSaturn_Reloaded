import numpy as np
D = {'tubes': 0.6}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    return q
