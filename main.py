import numpy as np
import RowEchelon
import Eigenvalues
import SVDandDiag

x = RowEchelon.Reduce(np.array([[-1,1], [-1,2], [-3,2]]))
y = Eigenvalues.PowerIteration(np.array([[0.5,0.5],[0.2,0.8]]), num_iter=10)
z = Eigenvalues.RayleighQuotient(y,np.array([[4,1],[1,4]]))
a = SVDandDiag.Diag(np.array([[0,1,1],[0,0,4],[0,0,3]]))
print(x)
print(y)
print(z)
print(a)
