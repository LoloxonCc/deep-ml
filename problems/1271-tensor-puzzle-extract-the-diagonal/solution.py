import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    return A.reshape(-1)[::(len(A)+1)]
