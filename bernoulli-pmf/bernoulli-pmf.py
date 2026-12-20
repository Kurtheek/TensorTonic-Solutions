import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    for i in range(len(x)):
        if x[i] == 1:
            x[i] = p
        else:
            x[i] = 1-p
    
    return {
        "pmf": x,
        "mean": float(p),
        "variance": float(p*(1-p))
    }
    pass