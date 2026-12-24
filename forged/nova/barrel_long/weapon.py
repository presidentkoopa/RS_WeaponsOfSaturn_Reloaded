import numpy as np
D = {'tube': 0.7}


def dim(part, p):
    q = np.full(len(p), D.get(part, 1.0))
    return q
