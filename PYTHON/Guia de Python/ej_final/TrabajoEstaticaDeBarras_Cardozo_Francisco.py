import numpy as np
import matplotlib.pyplot as plt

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
d = np.sqrt(L1**2 + L2**2)
f = np.sqrt(a**2 + d **2)




eq = np.zeros(3)
def f(t1, t2, t3):
    delta = t3 - t2
    beta = delta - np.pi
    g = b + c * np.sin(beta)   # (t2) c*np.cos(beta)  (t3) c*np.cos(beta)
    h = c * np.cos(beta) # (t2) c* np.sin(beta)   (t3) -c * np.sin(beta)
    B = M / (a * np.sin(t1-t2))
    eq[0] = a * np.sin(t1) + g * np.sin(t2) - h * np.cos(t2)
    eq[1] = d - h * np.cos(t2) - g * np.cos(t2)
    eq[2] = F * e * np.sin(t3 - 25. * np.pi/180. + np.tan(L2/L1)) - B * c * np.sin(180. - t3 + t2)

    deq3_dt1 = (-np.cos(t1 - t2)*M /(a*np.sin(t1-t2)**2))*c*np.sin(180. - t3 + t2)
    deq2_dt2 = -c*np.sin(beta)*np.cos(t2) + h *np.sin(t2) - c*np.cos(beta) * np.cos(t2) + g * np.sin(t2)
    deq3_dt3 = F * e * np.cos(t3 - 25. * np.pi/180. + np.tan(L2/L1)) + B * c * np.cos(180 - t3 + t2)
   
    J = [
        [a * np.cos(t1), g * np.cos(t2) + h * np.sin(t2), 0],
        [0, deq2_dt2, 0],
        [deq3_dt1, 0, deq3_dt3]
    
    ]
    delta = np.linalg.solve(J, eq)
    return delta


def newthonRaphsonMetod(f, t1, t2, t3, Maxit = 20, Ea = 1.e-7):
    iter = 0
    for i in range(Maxit):
        iter = iter+1
        t1 = t1 - f(t1,t2,t3)[0]
        t2 = t2 - f(t1,t2,t3)[1]
        t3 = t3 - f(t1,t2,t3)[2]
        if np.linalg.norm(eq) < Ea:
            return t1*180/np.pi, t2*180/np.pi, t3*180/np.pi
        if iter == Maxit:
            print("maximo iteraciones")
    return t1*180/np.pi, t2*180/np.pi, t3*180/np.pi
res = newthonRaphsonMetod(f, 120.*np.pi/180., 46.54*np.pi/180., (180-31.8)*np.pi/180.)
print(res)