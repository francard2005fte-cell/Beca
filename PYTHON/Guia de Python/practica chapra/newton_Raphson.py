import numpy as np
import matplotlib.pyplot as plt
"""
por metodo Newton-Raphson resolver altura de un tanque de volumen V = 520 m^3
Input:
f; funcion de theta 1
fp; df/dx
h1; angulo theta 1 estimado
Output:
h2; raiz estimada
iter; contador iteraciones

"""
Vint = np.arange(0, 520, 10)
R = 5

def NR(f, fp, h1, maxit = 30, E = 1.e-3):
    iter = 0
    for i in range(maxit):
        h2 = h1 - f(h1) / fp(h1)
        if abs((h2 - h1)/h2) < E:
            iter = i + 1
            return h2, iter
        h1 = h2
    iter = i + 1
    return h2, iter

def f(h):
    return  h**3 - 3*R*(h**2) + 3 * V / np.pi

def fp(h):
    return 3 * (h**2) - 6 * R * h

h1 = 2.5
list_h = []
list_V = []
for V in Vint:
    res = NR(f, fp, h1)
    print (res, V)
    list_h.append(res[0])
    list_V.append(V) 

plt.plot(list_V, list_h)
plt.show()
