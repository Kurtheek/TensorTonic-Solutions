import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:

    X = np.array(X, dtype=float)

    # Calculate mean and population standard deviation
    mean = np.mean(X, axis=axis, keepdims=True)
    std = np.std(X, axis=axis, keepdims=True)

    # Standardize
    result = np.zeros_like(X, dtype=float)

    np.divide(X - mean, std, out=result, where=(std > eps))

    return result