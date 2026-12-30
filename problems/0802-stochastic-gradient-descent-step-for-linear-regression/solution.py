import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    """
    Perform n_iter steps of stochastic gradient descent on a linear regression
    model with MSE loss, cycling through samples in order.

    Returns the final weight vector as a Python list.
    """
    i = 0
    newWeights = weights
    while i < n_iter:
        sample = i % len(y)
        actual_y = y[sample]
        pred_y = X[sample] @ newWeights
        # 2/n X.T(X@W - y)
        grad = 2 * (pred_y - actual_y) * X[sample]
        newWeights = newWeights - learning_rate * grad
        i+=1
    return newWeights
