import importlib.util, os
import numpy as np
_s = importlib.util.spec_from_file_location('bones', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'riot_forged', 'weapon.py'))
W = importlib.util.module_from_spec(_s)
_s.loader.exec_module(W)
AT, AS = (4.0, 0.0, 1.6800000000000002), {'wrist': 'wood', 'spinef': 'spine', 'ringed': 'pump', 'cbrass': 'brass', 'cred': 'red'}


def dim(part, p):
    q = np.asarray(p, float) + AT
    return np.asarray(W.dim(AS.get(part, part), q), float)
