import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("EcuacionParabolica.csv", header = None)
U = df.values
N = len(U[0,:])
M = len(U[:,0])
x1=0.;x2=1.;t1=0.;t2=0.2;
t = np.linspace(t1,t2,M)
x = np.linspace(x1,x2+0.2,N)

Xg, Tg = np.meshgrid(x, t, indexing='ij')
fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(Xg, Tg, U.T, cmap='viridis')

ax.set_xlabel('x')
ax.set_ylabel('t')
ax.set_zlabel('u(x,t)')

plt.show()
    
    