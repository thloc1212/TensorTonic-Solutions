import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
#    (m, n) = np.shape(A)
#    X = np.zeros((n, m))

#    for i in range(n):
#        for j in range(m):
#            X[i][j] = A[j][i]
    A = np.asarray(A)

    m, n = A.shape
    
    return np.array([[A[j][i] for j in range(m)] for i in range(n)])
    
    pass
