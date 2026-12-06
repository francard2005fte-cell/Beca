import numpy as np
import matplotlib.pyplot as plt
"""
simulacion de Pandemia
P; personas contagiadas
Q; personas sanas
L; poblacion total
"""
def f(y,k,L):
    return k*y*(L-y)

def PandemSim(f,a,b,y0,k,L,h):
    M = int((b-a)/h)
    P = np.zeros(M+1)
    Q = np.zeros(M+1)
    T = np.zeros(M+1)
    P[0] = y0
    T[0] = a
    A = 0
    for i in range(1,M + 1):
        T[i] = a + i*h
        P[i] =  P[i-1] + h * f(P[i-1],k,L)
        Q[i] = L - P[i] 
        #integral
        A = A + (P[i-1]+P[i])*h/2
    MediaC = np.mean(P)
    ValorMedio = A/(b-a)
    print(f"media ={MediaC}, Valor medio = {ValorMedio}")
    plt.plot(T,P,"g.")
    plt.plot(T,Q,"b.")
    plt.show()
    return T,P,Q
res = PandemSim(f,0,60,250,0.00003,25000,0.2)