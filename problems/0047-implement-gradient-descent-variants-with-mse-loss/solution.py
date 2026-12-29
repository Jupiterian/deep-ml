import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    ## batch -> all n samples
    if method=='batch':
        epoch = 0
        newWeights = np.array(weights)
        n = len(y)
        while epoch < n_epochs:
            ## writing the gradient: 1/n(Xw - y)^2 => 2/n X^T(Xw - y)
            newWeights = newWeights - learning_rate * (2/n * X.T @ (X@newWeights - y))
            epoch+=1
        return newWeights
    if method=='stochastic':
        newWeights = np.array(weights)
        n = len(y)
        epoch = 0
        while epoch < n_epochs:
            for i in range(0, n):
                gradient = 2 * X.T[:, i].reshape(-1,1) @ (X[i].reshape(-1, 1).T@newWeights - y[i])
                newWeights = newWeights - (learning_rate * gradient)
            epoch+=1
        return newWeights
    if method=='mini_batch':
        
        try:
            batchedX = np.split(X, batch_size, axis=0)
            batchedy = np.split(y, batch_size)
        except:
            remainder = X.shape[0] % batch_size
            batchingsize = X.shape[0] - remainder
            batchedX = np.split(X[:batchingsize], batch_size, axis=0)
            batchedX.append(X[batchingsize:])
            remainder = len(y) % batch_size
            batchingsize = len(y) - remainder
            batchedy = np.split(y[:batchingsize], batch_size)
            batchedy.append(y[batchingsize:])
        newWeights = np.array(weights)
        n = batch_size
        epoch = 0
        while epoch < n_epochs:
            for i in range(0, len(batchedX)):
                n = batchedX[i].shape[0]
                gradient = 2/n * batchedX[i].T @ (batchedX[i]@newWeights - batchedy[i])
                newWeights = newWeights - (learning_rate * gradient)
            epoch+=1
        return newWeights


