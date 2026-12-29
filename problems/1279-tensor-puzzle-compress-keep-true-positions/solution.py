import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    lower_triangle = np.array(np.arange(len(a))[:, None] >= np.arange(len(a))[None, :]).astype(np.float64)
    return lower_triangle @ a

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    dest = cumsum(g.astype(int)) - 1
    j = np.arange(len(v))
    take = g[None, :] & (dest[None, :] == np.arange(len(v))[:, None])
    return (take.astype(v.dtype) * v[None, :]).sum(axis = 1)
