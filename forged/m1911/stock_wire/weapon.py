import numpy as np
D = {}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    return q
