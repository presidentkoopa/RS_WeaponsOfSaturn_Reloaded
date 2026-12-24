import importlib.util, os
import numpy as np
_s = importlib.util.spec_from_file_location('vanilla_fist', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'vanilla', 'fist_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
D = {'blood1': 0.85, 'blood2': 0.85, 'blood3': 0.85, 'dry1': 0.75, 'dry2': 0.75, 'dry3': 0.75, 'hot': 0.7}


def dim(part, p):                                # the insides of the rings are only seen on nobody's hand
    if part != 'iron':
        return np.full(len(p), D.get(part, 1.0))
    return np.where(W.tree().query(p, workers=-1)[0] < .07, .40, 1.0)
