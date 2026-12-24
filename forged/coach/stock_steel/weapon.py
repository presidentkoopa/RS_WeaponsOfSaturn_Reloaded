import importlib.util, os
import numpy as np
_s = importlib.util.spec_from_file_location('bones', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'coach_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
AT, AS = (-15.040000000000003, 0.0, -14.600000000000001), {'blockl': 'barrell', 'blockr': 'barrelr', 'iron': 'forend', 'cord': 'forend'}


def dim(part, p):                                # what a place was worth on the gun he passed, in the gun's own space
    q = np.asarray(p, float) + AT
    return np.asarray(W.dim(AS.get(part, part), q), float)
