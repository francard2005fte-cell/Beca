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

# Solve Ax = b with SVD
U, S, VT = np.linalg.svd(A, full_matrices=0)
xtilde = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b

fig = plt.figure()
axl = fig.add_subplot(131)

plt.plot(b, "k", linewidth=2, label="Precio de las casas")
plt.plot(A@xtilde, "r-o", linewidth=1.5, markersize=6, label="Regression")
plt.xlabel("Neighborhood")


axl2 = fig.add_subplot(132)
sort_ind = np.argsort(H[:,-1])
b = b[sort_ind]
plt.plot(b, "k", linewidth=2, label="Precio de las casas")
plt.plot(A[sort_ind,:]@xtilde, "r-o", linewidth=1.5, markersize=6, label="Regression")
plt.xlabel("Neighborhood")
plt.legend()

# Grafico para ver la importancia de cada variable
axl3 = fig.add_subplot(133)
A_mean = np.mean(A, axis=0)
A_mean = A_mean.reshape(-1,1)

A2 = A - np.ones((A.shape[0],1)) @ A_mean.T

for j in range(A.shape[1]-1):
    A2std = np.std(A2[:,j])
    A2[:,j] = A2[:,j] / A2std

A2[:,-1] = np.ones(A.shape[0])
U2, S2, VT2 = np.linalg.svd(A2, full_matrices=0)
xtilde2 = VT2.T @ np.linalg.inv(np.diag(S2)) @ U2.T @ b
x_tick = range(len(xtilde2)-1) + np.ones(len(xtilde2)-1)
plt.bar(x_tick, xtilde2[:-1])
plt.xlabel("Attribute")
plt.ylabel("Significance")
plt.xticks(x_tick)

plt.show()