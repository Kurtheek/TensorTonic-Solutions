import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    choose = math.comb(n, k)
    pmf = choose*(p**k)*((1-p)**(n-k))

    cdf = 0

    for i in range(k+1):
        choose_cdf = math.comb(n, i)
        cdf += choose_cdf*(p**i)*((1-p)**(n-i))

    return {
        "pmf": pmf,
        "cdf": cdf
    }
    pass