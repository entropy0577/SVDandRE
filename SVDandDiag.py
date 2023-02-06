import numpy as np


def Diag(matrix: np.array):
    if matrix.shape[0] != matrix.shape[1]:
        return None
    eigval, eigvec = np.linalg.eig(matrix)
    diag = np.zeros(matrix.shape)
    tran = np.zeros(matrix.shape)
    try:
        for i in range(matrix.shape[0]):
            if eigval == 0:
                print("Matrix cannot be diagonalised")
                return None
            diag[i, i] = eigval[i]
            tran[i] = eigvec[i]
    except IndexError:
        return None
    return tran, diag


def GramSchmidt(matrix):
    n, k = matrix.shape
    ortho = np.zeros(matrix.shape)
    ortho[0] = matrix[0] / np.linalg.norm(matrix[0])
    for i in range(1,k):
        ortho[i] = matrix[i]
