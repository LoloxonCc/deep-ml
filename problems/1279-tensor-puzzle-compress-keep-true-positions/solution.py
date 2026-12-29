import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    out = np.arange(len(v)) * 0.0
    out[:len(v[g])] = v[g]
    return out