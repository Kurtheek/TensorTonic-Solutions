from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    mean = 0
    for i in range(len(x)):
        mean += x[i]
    mean = mean/len(x)

    x.sort()
    n = len(x)
    median = 0
    
    if n % 2 == 0:
        median = (x[n//2] + x[n//2 - 1])/2
    else:
        median = x[n//2]

    max_freq = 0
    mode = 0
    
    for i in range(len(x)):
        count = 0
    
        for j in range(len(x)):
            if x[i] == x[j]:
                count += 1
    
        if count > max_freq:
            max_freq = count
            mode = x[i]
    
    mode = float(mode)

    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }