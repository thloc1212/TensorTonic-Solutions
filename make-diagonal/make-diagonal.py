import numpy as np

def make_diagonal(v):
    """
    Returns: (n, n) NumPy array with v on the main diagonal
    """
    # Write code here
    v = np.asarray(v)
    m = v.shape[0]
    A = np.zeros((m, m))

    for i in range(m):
        A[i][i] = v[i]

    return A
    
    pass
