import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from sympy import symbols


r = 10
ro = 0.638
def g1(d):
    return ((3 * (d**2) * r - 4 * r**3 * ro)*3/np.pi)**(1/3)
def g2(d):
    return (((d**3) + 4 * r**3 * ro)*3/np.pi)**(1/2)
def derivada(f, d):
    d_sym = symbols("d")
    return sp.diff(f(d_sym), d_sym)

def punto_fijo(f, d0, Maxit = 20, Ea = 1.e-7):
    iter = 0
    P = [d0]
    # if -1 < derivada(f, d) < 1:
    for i in range (1, Maxit):
        iter = iter + 1
        print(iter)
        P.append(f(P[i - 1]))
        print(P[i])
        if abs(P[i] - P[i - 1]) < Ea:
            return P, (P[i])
    return P, P[-1]
P1, res1 = punto_fijo(g1, 2)
p2, res2 = punto_fijo(g2, 2)
print(f"raiz 1 : {res1}, raiz 2 : {res2}")

plt.plot(P1, range(len(P1)), ".b")
plt.show()