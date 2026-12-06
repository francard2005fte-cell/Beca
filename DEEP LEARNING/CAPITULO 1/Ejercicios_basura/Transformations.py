import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Ajusta parametros del grafico
plt.rcParams["figure.figsize"] = [16,8]
plt.rcParams['font.size'] = 18

theta = np.array([np.pi/15, -np.pi/9, -np.pi/20])
Sigma = np.diag([3, 1, 0.5]) # Define S para distorcionar (x,y,z)

# Rotacion en X
Rx = np.array([[1, 0, 0],
               [0, np.cos(theta[0]), -np.sin(theta[0])],
               [0, np.sin(theta[0]), np.cos(theta[0])]])

# Rotacion en Y
Ry = np.array([[np.cos(theta[1]), 0, np.sin(theta[1])],
               [0, 1, 0],
               [-np.sin(theta[1]), 0, np.cos(theta[1])]])

# Rotacion en Z
Rz = np.array([[np.cos(theta[2]), -np.sin(theta[2]), 0],
               [np.sin(theta[2]), np.cos(theta[2]), 0],
               [0, 0, 1]])

# Rotacion y escalado

X = Rz @ Ry @ Rx @ Sigma # Matriz de transformacion
# U, S, V = np.linalg.svd(X, full_matrices = False)
# X = U @ np.diag(S)

# Grafico
fig = plt.figure() # Crea el primer gráfico 3D (1 fila, 2 columnas, posición 1)
axl = fig.add_subplot(121, projection = "3d")

# Parametrizacion en coordenadas esfericas
u = np.linspace(-np.pi, np.pi, 30)
v = np.linspace(0, np.pi, 30)
# Producto externo, cruza todos los valores
x = np.outer(np.cos(u), np.sin(v))
y = np.outer(np.sin(u), np.sin(v))
z = np.outer(np.ones(np.size(u)), np.cos(v))

# 
surf1 = axl.plot_surface(x, y, z, cmap = "jet", alpha = 0.6) # Dibuja la superficie de la esfera
surf1.set_edgecolor("k")  # Le pone líneas negras ("k" de black)
axl.set_xlim3d(-2,2) # Fija los límites de los ejes de -2 a 2
axl.set_ylim3d(-2,2)
axl.set_zlim3d(-2,2)

# Define los arrays para la matriz transformada
xR = np.zeros_like(x)
yR = np.zeros_like(y)
zR = np.zeros_like(z)

for i in range(x.shape[0]):
    for j in range(x.shape[1]):
        vec = [x[i,j], y[i,j], z[i,j]] # Extrae el vector 3d
        vecR = X @ vec # Aplica Transformacion lineal

        # Reemplaza en Matriz Transformada
        xR[i,j] = vecR[0]
        yR[i,j] = vecR[1]
        zR[i,j] = vecR[2]

axl2 = fig.add_subplot(122, projection = "3d") # Crea el primer gráfico 3D (1 fila, 2 columnas, posición 2)
surf2 = axl2.plot_surface(xR, yR, zR, cmap = "jet", alpha = 0.6) # Dibuja la superficie de la esfera
surf2.set_edgecolor("k") # Le pone líneas negras ("k" de black)
axl2.set_xlim3d(-2,2) # Fija los límites de los ejes de -2 a 2
axl2.set_ylim3d(-2,2)
axl2.set_zlim3d(-2,2)
plt.show()