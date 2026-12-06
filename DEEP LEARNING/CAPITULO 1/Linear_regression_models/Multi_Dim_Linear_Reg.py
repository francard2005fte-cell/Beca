import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

A = np.array(pd.read_csv("Data/hald_ingredients.csv"))
b = np.array(pd.read_csv("Data/hald_heat.csv"))
b = b.reshape(-1,1)

# Descomposicion en valores singulares
U, S, VT = np.linalg.svd(A, full_matrices=False)

# Forma a mano
xtilde = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b
print(f"X tilde 1 = {xtilde}")

#Grafico
plt.plot(b, "k", linewidth=2, label="Heat Data")
plt.plot(A @ xtilde, "r-o", linewidth=2, markersize=6, label="Regression")
plt.show()

# Funcion ya creada
A_pseudo = np.linalg.pinv(A)
xtilde2 = A_pseudo @ b
print(f"X tilde 2 = {xtilde2}")

Test = np.array([[5, 40, 10, 35]])
Heat_test = Test @ xtilde2
print(f"El calor entregado para los valores de {Test} es: {Heat_test} kcal")