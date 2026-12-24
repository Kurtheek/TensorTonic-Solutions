import numpy as np

def relu(x) -> np.ndarray:
    x = np.array(x, dtype=float)
    return np.maximum(0, x)