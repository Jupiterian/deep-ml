import numpy as np

def check_positive_definite(matrix: list) -> dict:
    """
    Check if a matrix is positive definite and compute its eigenvalues.
    
    Args:
        matrix: A 2D list representing a square matrix
        
    Returns:
        dict with 'is_positive_definite' (bool) and 'eigenvalues' (list of floats sorted ascending)
    """
    # Your code here
    ## 1 check symmetry
    A = np.array(matrix)
    symmetric = 0
    if np.array_equal(A, A.T):
        symmetric+=1
    # eigenvalues
    eigenvalues = np.linalg.eigvals(A)
    eigenvalues = np.real(eigenvalues)
    eigenvalues = np.round(eigenvalues, 4)
    is_positive_definite = False
    eigenvalues = eigenvalues.tolist()
    if eigenvalues == [abs(x) for x in eigenvalues] and 0 not in eigenvalues and symmetric==1:
        is_positive_definite = True
    eigenvalues.sort()
    answer = {
        "is_positive_definite":is_positive_definite,
        "eigenvalues":eigenvalues
    }
    return answer
