import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    n = len(x)
    e_x = 0
    for i in range(n):
        e_x += x[i]*p[i]

    return float(e_x)
        
    pass