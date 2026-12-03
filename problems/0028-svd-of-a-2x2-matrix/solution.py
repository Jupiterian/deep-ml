import numpy as np

def svd_2x2(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix.
    
    Args:
        A: 2x2 numpy array
    
    Returns:
        U: 2x2 orthogonal matrix (left singular vectors)
        s: 1D array of singular values
        V: 2x2 matrix (right singular vectors)
    """
    # Your code here
    aat = A @ A.T
    eigenU, evectU = np.linalg.eig(aat)
    eigenU = np.sqrt(eigenU)

    ## AV = U * diag(s)
    ## Av1 = U1 * diag(s) oh wait its 2x2 so we can just backcalculate

    #fix1
    product1 = (evectU[:, 0]) * eigenU[0]
    product2 = (evectU[:, 1]) * eigenU[1]
    ## REF implementation to backsolve for x
    def solve(X, y):
        r1 = X[0]
        r2 = X[1]
        try:
            multiplier = r2[0]/r1[0]
            newr2 = r2 - multiplier * r1
            refX = [r1, newr2]
            refX = np.array(refX)
            #fix 2
            y[1] = y[1] - multiplier*y[0]
        except:
            refX = [r2, r1]
            y = [y[1], y[0]]
            refX = np.array(refX)
        
        
        try:
            w2 = y[1]/refX[1][1]
        except:
            w2 = 0
        
        try:
            w1 = (y[0] - w2 * refX[0][1])/refX[0][0]
        except:
            w1 = 0
        
        w = np.array([w1, w2])

        return w
    
    v1 = solve(A, product1)
    v2 = solve(A, product2)
    evectV = np.array([v1, v2])

    return ((evectU, eigenU, evectV))