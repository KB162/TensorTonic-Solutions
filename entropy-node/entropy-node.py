import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    #we are given y's so we first need to calculate the probablity and then apply entropy 
    if len(y) == 0:
        return 0.0

    #count the occurances of each 0f the unique class available 
    uniques, counts = np.unique(y,return_counts=True)

    #calculate pribablity of the class 
    probs = counts / len(y)

    return float(-np.sum(probs * np.log2(probs)))
    
    pass