import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    n = len(x)
    mean = 0

    for i in range(n):
        mean += x[i]
    mean /= n

    squared_sum = 0

    for i in range(n):
        squared_sum += (x[i] - mean)**2

    variance = squared_sum / (n - 1)
    standard_deviation = np.sqrt(variance)

    return {
        "variance": float(variance),
        "standard_deviation": float(standard_deviation)
    }