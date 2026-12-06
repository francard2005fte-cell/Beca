import numpy as np
import matplotlib.pyplot as plt

"""
Resolucion sistema de ecuaciones diferenciales con metodo de Runge-Kutta N = 4
[t1,t2]: intervalos de tiempo
h: paso
M: cantidad de subintervalos
f,g: funciones de dx e dy sobre dt
F, G: Valores aproximadas de x, y
(x0,y0): valores iniciales
"""

def f(t,x,y):           #funcion x = f(t,x,y)
    return 1-y
def  g(t,x,y):          #funcion y = g(t,x,y)
    return x**2-y**2

def RK4Method(t1,t2,x0,y0,h):
    M = int((t2-t1)/h)
    T = np.linspace(t1,t2,M+1)
    F = np.zeros(M+1) ; F[0] = x0
    G = np.zeros(M+1) ; G[0] = y0
    for i in range(M):
        f1 = h*f(T[i],F[i],G[i])
        g1 = h*g(T[i],F[i],G[i])
        f2 = h*f(T[i]+h/2, F[i]+f1/2, G[i]+g1/2)
        g2 = h*g(T[i]+h/2, F[i]+f1/2, G[i]+g1/2)
        f3 = h*f(T[i]+h/2, F[i]+f2/2, G[i]+g2/2)
        g3 = h*g(T[i]+h/2, F[i]+f2/2, G[i]+g2/2)
        f4 = h*f(T[i]+h, F[i]+f3, G[i]+g3)
        g4 = h*g(T[i]+h, F[i]+f3, G[i]+g3)
        F[i+1] = F[i]+(f1+2*f2+2*f3+f4)/6
        G[i+1] = G[i]+(g1+2*g2+2*g3+g4)/6
    return T, F, G
t, x, y = RK4Method(-100,100,1.5,1,0.05)
t2, x2, y2 = RK4Method(-100,100,2,1,0.05)
t3, x3, y3 = RK4Method(-100,100,3,1,0.05)
t4, x4, y4 = RK4Method(-100,100,4,1,0.05)

plt.plot(x,y,label="x0=1.5")
plt.plot(x4,y4,label="x0=4")
plt.plot(x2,y2,label="x0=2")
plt.plot(x3,y3,label="x0=3")
plt.legend()
plt.grid()
plt.show()