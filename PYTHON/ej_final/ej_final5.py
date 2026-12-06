import numpy as np
import matplotlib.pyplot as plt
"""
Resolucion ejercicio de estatica de 4 barras una fija y relacion F/M = 0.15
Hecho por suma de vectores y trabajo virtual
input;
th1; angulo x, AB
th3; angulo y, CD
F; Fuerza
M; Momento
Lij; longitudes barras
output;
r; relacion
tht; angulo aproximado
"""

L1 = 60
L2 = 20
Lab = 20
Lbc = 40
Lcd = 50
Lde = 20
Lad = np.sqrt(L1**2 + L2**2)
Lbd = np.sqrt(Lab**2 + Lad **2)

list_th1 = []
list_thmid = []
def solver(f, th1p, th2p, maxit = 30, E = 1.e-7):
    thmid = 0
    if f(th1p) * f(th2p) > 0:
        print("referencias igual signo")
    print("in")
    iter = 0
    thprev = (th1p + th2p) / 2
    for i in range(maxit):
        list_th1.append(th1p)
        thmid = (th1p * f(th2p) - th2p * f(th1p)) / (f(th2p) - f(th1p))
        if abs((thmid - thprev)/thmid) < E:
            iter = i + 1
            print("in2")
            return thmid, iter
        if f(thmid) * f(th1p) > 0:
            th1p = thmid
            print("in3")
        else:
            th2p = thmid
            print("th2")
        thprev = thmid
        list_thmid.append(thmid)
    iter = i + 1
    return thmid, iter

def angulos(th1):
    y = np.acos((Lab**2 + Lad**2 - 2 * Lab * Lad * np.cos(th1 - np.atan(L2/L1)))/(2 * Lbc * Lcd) ) # Funcion de angulo CD, BD (th1)
    v = np.asin ((Lcd/Lbc) * np.sin(y))                                                          # Funcion de angulo BD, BC (th1) 
    u = np.asin((Lbd/Lbc) * np.sin(y))                                                           # Funcion de angulo CD, BC (th1) 
    gamma = np.sin((Lad/Lbd) * np.sin(th1 - np.atan(L2/L1)))                                     # Funcion de angulo AB, AD (th1)
    phi = np.pi - gamma - th1 + np.atan(L2/L1)                                                   # Funcion de angulo AD, BD (th1)
    beta = np.pi / 2 - np.atan(L1/L2) - phi                                                      # Funcion de angulo BD, x  (th1)
    th2 = v + beta
    # th3 = np.pi / 2 - y + beta
    return ((Lcd * np.sin(np.pi - u))/(Lab * Lde * np.sin(np.pi - th2 - gamma + beta) * np.sin(y - beta + 25. * np.pi / 180.))) - 0.15

    
res = solver(angulos, th1p = 0 * np.pi /180., th2p = 190. * np.pi / 180.)
print(res)

# for th1 in (0 * np.pi /180., 190. * np.pi / 180., 100000):
#             solver(angulos, th1,)
#             list_thmid.append(((Lcd * np.sin(np.pi - u))/(Lab * Lde * np.sin(np.pi - th2 - gamma + beta) * np.sin(y - beta + 25. * np.pi / 180.))))
    

print(list_th1)
print(list_thmid)
plt.plot(list_th1, list_thmid, ".")
plt.show()





