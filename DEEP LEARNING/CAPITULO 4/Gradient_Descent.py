import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
plt.rcParams["figure.figsize"] = [10, 10]
plt.rcParams.update({"font.size": 18})
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

# Gradient Desceny for f(x) = x**2 + 3*y**2

N_max_steps = 100
x = np.zeros(N_max_steps)
y = np.zeros(N_max_steps)
f = np.zeros(N_max_steps)
Error = 1.e-6

# Initial Point
x[0] = 3; y[0] = 2
f[0] = x[0]**2 + 3*y[0]**2

for j in range(len(x)-1):
    Delta = (x[j]**2 + 9*y[j]**2)/(2*x[j]**2 + 54*y[j]**2)
    x[j+1] = (1 - 2*Delta)*x[j]
    y[j+1] = (1 - 6*Delta)*y[j]
    f[j+1] = x[j+1]**2 + 3*y[j+1]**2

    if np.abs(f[j+1] - f[j]) < Error:
        x = x[:j+2]
        y = y[:j+2]
        f = f[:j+2]
        print(f"Minimo en x= {x} \n y= {y} \n f(x,y)= {f}")
        break

    if j == N_max_steps-1:
        print("maximo de repeticiones")

#Plot
X_line = np.linspace(-1,4,25)
Y_line = np.linspace(-1,4,25)
X, Y = np.meshgrid(X_line, Y_line)
Z = X**2 + 3*Y**2

ax.scatter(x[0], y[0], f[0], color="blue", s=100, label="Initial Point", zorder=5)
ax.scatter(x, y, f, color="red", s=50, label="Iterative Path", zorder=4)
ax.plot(x, y, f, color="black", linewidth=2, zorder=4)
ax.plot_surface(X, Y, Z, label="Function")

ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Y')
ax.set_zlabel('f(x,y)')
plt.grid()
plt.legend()
plt.show()
