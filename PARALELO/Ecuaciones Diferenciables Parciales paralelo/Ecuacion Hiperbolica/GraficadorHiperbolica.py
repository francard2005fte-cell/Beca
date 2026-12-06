import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

info = pd.read_csv("EcuacionHiperbolica.csv", header=None)

U = info.values
M,N = U.shape


x = np.linspace(0,1,N)
t = np.linspace(0,1,M)

Xg, Tg = np.meshgrid(x, t, indexing='ij')

fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(Xg, Tg, U.T, cmap='viridis')

ax.set_xlabel('x')
ax.set_ylabel('t')
ax.set_zlabel('u(x,t)')

plt.show()
    