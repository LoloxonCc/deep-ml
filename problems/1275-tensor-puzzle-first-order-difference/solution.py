import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    mult =  np.array(np.arange(len(a))[:, None] == np.arange(len(a))[None, :]).astype(np.float64) - (np.arange(len(a))[:, None] - 1 == np.arange(len(a))[None, :]).astype(np.float64)
    return mult @ a
