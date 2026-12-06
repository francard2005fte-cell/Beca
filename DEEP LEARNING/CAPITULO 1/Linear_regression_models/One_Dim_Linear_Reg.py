import numpy as np
import torch
import matplotlib.pyplot as plt

# Pendiente de la funcion real
x = 1

# Genera intervalos
a = np.arange(-2,2, .25)
# Los pasa a columna
a = a.reshape(-1,1)

# Genera las mediciones con ruido
b = x*a + np.random.randn(*a.shape)
plt.plot(a, x*a, color="k", linewidth=2, label= "True line")

plt.plot(a, b, "x", color="r", markersize=10, label="Data con ruido")

# Calcula SVD y aproxima la regrecion lineal a mao
U, S, VT = np.linalg.svd(a, full_matrices=False)
xtilde = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b

# Gradifica la recta aproximada
plt.plot(a, xtilde * a, "--", color="b", linewidth=4, label="Line Regression line")

# Calculo a mano de la pseudoinversa
xtilde1 = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b
# Calculo por numpy de la pseudoinversa // Ya trunca su hay mucho ruido
xtilde2 = np.linalg.pinv(a) @ b

plt.show()