import numpy as np

def Diag(matrix: np.array):
    if (matrix.shape[0] != matrix.shape[1]):
        return None
    eigval, eigvec = np.linalg.eig(matrix)
    diag = np.zeros(matrix.shape)
    ortho = np.zeros(matrix.shape)
    for i in range(matrix.shape[0]):
        diag[i, i] = eigval[i]
        ortho[i] = eigvec[i]
