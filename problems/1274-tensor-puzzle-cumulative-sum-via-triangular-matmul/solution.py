import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    lower_triangle = np.array(np.arange(len(a))[:, None] >= np.arange(len(a))[None, :]).astype(np.float64)
    return lower_triangle @ a
