import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from sympy import Matrix, pi, simplify, symbols
# from sympy.physics.mechanics import *

"""
Resolucion ejercicio 4 barras una fija con una fuerza y momento aplicados
1 - Resolucion ecuaciones equilibrio de cada barra cada theta 1 mediante metodo Newton-Raphson
2 - Resolucion sistema cerrado de 4 barras partiendo de la relacion 
"""

L1 = 60
L2 = 20
a = 20   
b = 40        
c = 50  
e = 20      
F = 400 
M = 400 / 0.15
d = sp.sqrt(L1**2 + L2**2)
f = sp.sqrt(a**2 + d **2)

t1 = sp.symbols("t1")
t2 = sp.symbols("t2")
t3 = sp.symbols("t3")
deq = sp.zeros(3)
delta = t3 - t2
beta = delta - sp.pi
g = b + c * sp.sin(beta)   # (t2) c*sp.cos(beta)  (t3) c*sp.cos(beta)
h = c * sp.cos(beta) # (t2) c* sp.sin(beta)   (t3) -c * sp.sin(beta)
B = M / (a * sp.sin(t1-t2))
deq[0] = a * sp.sin(t1) + g * sp.sin(t2) - h * sp.cos(t2)
deq[1] = d - h * sp.cos(t2) - g * sp.cos(t2)
deq[2] = F * e * sp.sin(t3 - 25. * sp.pi/180. + sp.tan(L2/L1)) - B * c * sp.sin(sp.pi - t3 + t2)

deq1_dt1 = sp.diff(deq[0], t1)
deq2_dt1 = sp.diff(deq[1], t1)
deq3_dt1 = sp.diff(deq[2], t1)
deq1_dt2 = sp.diff(deq[0], t2)
deq2_dt2 = sp.diff(deq[1], t2)
deq3_dt2 = sp.diff(deq[2], t2)
deq1_dt3 = sp.diff(deq[0], t3)
deq2_dt3 = sp.diff(deq[1], t3)
deq3_dt3 = sp.diff(deq[2], t3)


eq = sp.Matrix(3)
def f(t1, t2, t3):
    delta = t3 - t2
    beta = delta - sp.pi
    g = b + c * sp.sin(beta)   # (t2) c*sp.cos(beta)  (t3) c*sp.cos(beta)
    h = c * sp.cos(beta) # (t2) c* sp.sin(beta)   (t3) -c * sp.sin(beta)
    B = M / (a * sp.sin(t1-t2))
    eq[0] = a * sp.sin(t1) + g * sp.sin(t2) - h * sp.cos(t2)
    eq[1] = d - h * sp.cos(t2) - g * sp.cos(t2)
    eq[2] = F * e * sp.sin(t3 - 25. * sp.pi/180. + sp.tan(L2/L1)) - B * c * sp.sin(sp.pi - t3 + t2)

    # deq3_dt1 = (-sp.cos(t1 - t2)*M /(a*sp.sin(t1-t2)**2))*c*sp.sin(180. - t3 + t2)
    # deq3_dt2 = - B * c * sp.cos(sp.pi - t3 + t2) - c * sp.sin(sp.pi - t3 + t2) * (sp.cos(t1 - t2) / (sp.sin(t1 - t2)**2))
    # deq2_dt2 = -c*sp.sin(beta)*sp.cos(t2) + h *sp.sin(t2) - c*sp.cos(beta) * sp.cos(t2) + g * sp.sin(t2)
    # deq3_dt3 = F * e * sp.cos(t3 - 25. * sp.pi/180. + sp.tan(L2/L1)) + B * c * sp.cos(180 - t3 + t2)
   
    # J = [
    #     [deq1_dt1, deq1_dt2, deq1_dt3],
    #     [deq2_dt1, deq2_dt2, deq2_dt3],
    #     [deq3_dt1, deq3_dt2, deq3_dt3]
    # ]
    vars = sp.Matrix([t1,t2,t3])
    J = eq.jacobian (vars)
    print(J)
    delta = np.linalg.solve(J, eq)
    return delta


def newthonRaphsonMetod(f, t1, t2, t3, Maxit = 20, Ea = 1.e-7):
    iter = 0
    for i in range(Maxit):
        iter = iter+1
        t1 = t1 - f(t1,t2,t3)[0]
        t2 = t2 - f(t1,t2,t3)[1]
        t3 = t3 - f(t1,t2,t3)[2]
        if sp.linalg.norm(eq) < Ea:
            return t1*180/sp.pi, t2*180/sp.pi, t3*180/sp.pi
        if iter == Maxit:
            print("maximo iteraciones")
    return t1*180/sp.pi, t2*180/sp.pi, t3*180/sp.pi
res = newthonRaphsonMetod(f, 120.*sp.pi/180., 46.54*sp.pi/180., (180-31.8)*sp.pi/180.)
print(res)