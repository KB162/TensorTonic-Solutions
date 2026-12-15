import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    return float(sum(x * p for x, p in zip(x, p)))
    pass