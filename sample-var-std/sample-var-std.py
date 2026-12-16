import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype=float)
    n = len(x)
    t = np.mean(x)

    summation = np.sum((x - t) ** 2)
    variance = summation / (n - 1)
    sd = np.sqrt(variance)

    return {
        "variance": float(variance),
        "standard_deviation": float(sd)
    }