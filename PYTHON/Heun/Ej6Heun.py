import numpy as np
import matplotlib.pyplot as plt
"""
Proyectil con rozamiento
v; velocidad
K; coef rozamiento con aire
M; Masa proyectil
c = K/M
"""
c=0.1
def velocidad(t,v):
    return -10 - c * v 

def Heun(f,a,b,v0,h):
    M = int((b-a)/h)        #cantidad intervalos
    V = np.zeros(M+1)       #Velocidades
    T = np.arange(a,b+h,h)  #Tiempos
    V[0] = v0               #Velocidad inicial
    for i in range(M):
        k1 = f(T[i],V[i])
        k2 = f(T[i+1],V[i]+h*k1)        #aproximacion Euler
        V[i+1] = V[i] + h/2*(k1+k2)             #aproximacion Heun metodo trapecio
    return T,V
t1,v1 = Heun(velocidad,0,100,40,0.05)

plt.plot(t1,v1,"g")
plt.plot(t1, 140*np.exp(-t1/10)-100)
plt.grid()
plt.ylabel("Velocidad [m/s]")
plt.xlabel("tiempo [s]")
plt.show()