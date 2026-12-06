import numpy as np
import matplotlib.pyplot as plt
import os
plt.rcParams["figure.figsize"] = [16, 8]
plt.rcParams.update({"font.size": 18})

# Cargo datos
H = np.loadtxt(os.path.join("Data", "housing.data"))

b = H[:,-1]
A = H[:,:-1]

# Genero una primer gilas de uno para tener la media de ordenada
A = np.pad(A, [(0,0),(0,1)], mode="constant", constant_values=1)

# Division data de entrenamiento, testeo y premutacion aleatoria de datos
n = 253
p = np.random.permutation(len(A[:,0]))
A = A[p, :]
b = b[p]
A_train = A[1:n]
b_train = b[1:n]
A_test = A[n:]
b_test = b[n:]

# TRAINING
# Solve Ax = b with SVD
U, S, VT = np.linalg.svd(A_train, full_matrices=0)
xtilde = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b_train

fig = plt.figure()
axl = fig.add_subplot(121)

plt.plot(b_train, "k", linewidth=2, label="Precio de las casas")
plt.plot(A_train@xtilde, "r-o", linewidth=1.5, markersize=6, label="Regression")
plt.xlabel("Neighborhood")

# TESTS
axl2 = fig.add_subplot(122)
plt.plot(b_test, "k", linewidth=2, label="Precio de las casas")
plt.plot(A_test@xtilde, "r-o", linewidth=1.5, markersize=6, label="Regression")
plt.xlabel("Neighborhood")
plt.legend()

plt.show()