import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["figure.figsize"] = [16,8]

xC = np.array([2,1]) # Media de la data
sig = np.array([2,0.5]) # Eje principal

theta = np.pi/3

R = np.array([[np.cos(theta), -np.sin(theta)], # Matriz de rotacion
             [np.sin(theta), np.cos(theta)]])

nPoints = 10000  #Numero de puntos

# Generacion de Datos Rotados y estirados
X = R @ np.diag(sig) @ np.random.randn(2, nPoints) + np.diag(xC) @ np.ones((2,nPoints))

# Primer Grafico
fig = plt.figure()
axl = fig.add_subplot(121)
axl.plot(X[0,:],X[1,:], "k.")
axl.grid()
plt.xlim((-6,8))
plt.ylim((-6,8))

# Calcula Media y matriz Centrada
Xavg = np.mean(X, axis=1)
B = X - np.tile(Xavg,(nPoints,1)).T

# Find principal Components (SVD)
U, S, VT = np.linalg.svd(B/np.sqrt(nPoints), full_matrices=0)

ax2 = fig.add_subplot(122)
ax2.plot(X[0,:],X[1,:], "k.")
ax2.grid()
plt.xlim((-6,8))
plt.ylim((-6,8))

theta = 2 * np.pi * np.arange(0, 1, 0.01)

# Intervalos de confianza
Xstd = U @ np.diag(S) @ np.array([np.cos(theta), np.sin(theta)])
ax2.plot(Xavg[0] + Xstd[0,:], Xavg[1] + Xstd[1,:], "c-", linewidth=2)
ax2.plot(Xavg[0] + 2*Xstd[0,:], Xavg[1] + 2*Xstd[1,:], "c-", linewidth=2)
ax2.plot(Xavg[0] + 3*Xstd[0,:], Xavg[1] + 3*Xstd[1,:], "c-", linewidth=2)

# Direcciones de los componentes U[:,0] es la direccion de mayor covarianza y U[:,1] es el de minima covarianza
ax2.plot(np.array([Xavg[0], Xavg[0] + U[0,0]*S[0]]),
         np.array([Xavg[1], Xavg[1] + U[1,0]*S[0]]), "r-")
ax2.plot(np.array([Xavg[0], Xavg[0] + U[0,1]*S[1]]),
         np.array([Xavg[1], Xavg[1] + U[1,1]*S[1]]), "r-")
plt.show()