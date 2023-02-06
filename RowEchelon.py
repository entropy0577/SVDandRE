import numpy as np

def Reduce(matrix: np.array):
    lead = 0
    rowCount, columnCount = matrix.shape

    for i in range(rowCount):
        if columnCount <= lead:
            return matrix
        matrixindex = i
        while matrix[matrixindex, lead] == 0:
            matrixindex += 1
            if rowCount == matrixindex:
                matrixindex = i
                lead += 1
                if columnCount == lead:
                    return matrix
        if matrixindex != i:
            #swaps rows
            matrix[[matrixindex, i]] = matrix[[i, matrixindex]]
        matrix[i] = matrix[i]/matrix[i, lead]
        for j in range(rowCount):
            if j != i:
                temp = matrix[j, lead]*matrix[i]
                matrix[j] = matrix[j] - temp
        lead += 1
    return matrix



