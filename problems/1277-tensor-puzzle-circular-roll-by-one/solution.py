import numpy as np

def roll(a: np.ndarray) -> np.ndarray:
    return a[(np.arange(len(a)) + 1) % len(a)]
