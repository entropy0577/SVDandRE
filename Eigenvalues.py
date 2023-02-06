import numpy as np


def PowerIteration(matrix: np.array, num_iter = 10):
    b_k = np.random.rand(matrix.shape[1])
    for i in range(num_iter):
        b_k1 = np.dot(matrix, b_k)
        b_k1_norm = np.linalg.norm(b_k1)

        b_k = b_k1 / b_k1_norm

    return b_k


def RayleighQuotient(vector: np.array, matrix: np.array):
    num = np.transpose(vector) @ matrix @ vector
    dom = np.transpose(vector) @ vector
    return num / dom
