import numpy as np
import matplotlib.pyplot as plt

"""
Resolucion sistema de ecuaciones diferenciales de 2do orden con metodo de Runge-Kutta N = 4
sistema de ecuaciones:
f = dx/dt = y = x'
g = dy/dt = x"
[t1,t2]: intervalos de tiempo
h: paso
M: cantidad de subintervalos
F, G: Valores aproximadas de x, y
(x0,y0): valores iniciales
"""
def f(t,x,y):
    return y
def g(t,x,y):
    #return (45*np.exp(2*t) + 3*x + 5*y)/2
    #return -9*x-6*y
    return 12 - 3*y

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
t, x, y = RK4Method(0,2.0,5,1,0.05)

plt.plot(t,x,"g")
#plt.plot(t,4*np.exp(-t/2) + 7*np.exp(3*t) - 9*np.exp(2*t),".")
#plt.plot(t,4*np.exp(-3*t)+8*t*np.exp(-3*t), ".")
plt.plot(t,4+4*t+np.exp(-3*t), ".")

plt.grid()
plt.show()