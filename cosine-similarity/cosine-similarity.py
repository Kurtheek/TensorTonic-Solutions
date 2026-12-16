import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    norm_a = 0
    norm_b = 0
    total = 0

    for i in range(len(a)):
        norm_a += a[i]*a[i]
        norm_b += b[i]*b[i]
        total += a[i]*b[i]

    if norm_a == 0 or norm_b == 0:
        return 0.0

    ans = total/(np.sqrt(norm_a)*np.sqrt(norm_b))

    return float(ans)