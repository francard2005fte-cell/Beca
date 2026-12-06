import numpy as np
import matplotlib.pyplot as plt
"""
Velocidad de reaccion quimica
Reaccion A + B -> C
k: cte de concentraciones
t: tiempo
h: Paso de intervalos
[t1,t2]: intervalo de tiempo
T: Conjunto Tiempo [segundos]
Y: Conjunto y(t)
a,b: concentraciones iniciales de cada sustancia
"""
a = 70      #[milimoles/litro]
b = 50      #[milimoles/litro]
k = 0.01
def concentraciones(t,y):
    return k*(a-y)*(b-y)

def aproximadorRK4(f,T,Y,h,M):
    for i in range(M):
        k1 = h*f(T[i], Y[i])
        k2 = h*f(T[i]+h/2, Y[i]+k1/2)
        k3 = h*f(T[i]+h/2, Y[i]+k2/2)
        k4 = h*f(T[i]+h, Y[i]+k3)
        Y[i+1] = Y[i]+(k1+2*k2+2*k3+k4)/6
    return Y

def RK4(f,t1,t2,a,b,k,h):
    M = int((t2-t1)/h)
    C = np.zeros(M+1)
    T = np.linspace(t1,t2,M+1)
    C[0] = 0
    
    RK4_C = aproximadorRK4(f,T,C,h,M)
    
    plt.plot(T, RK4_C,"r")
    plt.plot(T, 350*(1-np.exp(-0.2*T))/(7-5*np.exp(-0.2*T)))
    plt.grid()
    plt.xlabel("Tiempo[segundos]")
    plt.ylabel("Concentraciones [milimoles/litro]")
    plt.show()
    
    return

RK4(concentraciones, 0, 20, a, b, k, 0.5)
