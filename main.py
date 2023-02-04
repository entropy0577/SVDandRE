import numpy as np
import RowEchelon
import Eigenvalues

x = RowEchelon.Reduce(np.array([[-1,1], [-1,2], [-3,2]]))
y = Eigenvalues.PowerIteration(np.array([[0.5,0.5],[0.2,0.8]]), num_iter=10)
z = Eigenvalues.RayleighQuotient(y,np.array([[0.5,0.5],[0.2,4]]))
print(x)
print(y)
print(z)
