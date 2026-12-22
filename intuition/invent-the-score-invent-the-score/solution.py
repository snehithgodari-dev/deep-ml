import numpy as np

def similarity(search, doc):
    s = np.asarray(search, dtype=float)
    d = np.asarray(doc, dtype=float)
    s_norm = np.linalg.norm(s)
    d_norm = np.linalg.norm(d)
    if s_norm == 0.0 or d_norm == 0.0:
        return 0.0
    score = float(np.dot(s, d) / (s_norm * d_norm))
    return float(np.clip(score, 0.0, 1.0))