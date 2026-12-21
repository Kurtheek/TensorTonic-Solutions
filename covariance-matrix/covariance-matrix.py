import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X_arr = np.asarray(X, dtype=float)
    N = X_arr.shape[0]
    
    mu = np.mean(X_arr, axis=0)
    X_c = X_arr - mu
    
    cov = (X_c.T @ X_c) / (N - 1)
    return cov