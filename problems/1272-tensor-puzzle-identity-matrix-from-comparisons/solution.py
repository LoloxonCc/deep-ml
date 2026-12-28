import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    return np.array(np.arange(n)[None, :] == np.arange(n)[:, None]).astype(np.float64)
