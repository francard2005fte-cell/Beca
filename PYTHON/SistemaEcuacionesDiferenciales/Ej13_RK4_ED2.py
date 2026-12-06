import numpy as np
import matplotlib.pyplot as plt
"""
Simulacion computacional modelo depredador-presa 
Sistema de ecuaciones diferenciales metodo de Runge-Kutta

x(t); poblacion de presa
y(t); poblacion depredador
f = dx/dt
g = dy/dt
[t1,t2]; Intervalos de tiempo
x0, y0; Poblaciones iniciales
A,B,C,D; Coeficientes simulados
T; Conjunto de tiempos
F; Conjunto de aproxicaciones de x(t)
G; Conjunto de aproxicaciones de y(t)
"""
A = 2
B = 0.02
C = 0.0002
D = 0.8
def f(t,x,y):
    return A*x-B*x*y
def g(t,x,y):
    return C*x*y-D*y


def DepredadorPresa(t1,t2,x0,y0,h):
    M = int((t2-t1)/h)
    T = np.linspace(t1,t2,M+1)
    F = np.zeros(M+1) ; F[0] = x0
    G = np.zeros(M+1) ; G[0] = y0
    
    #resolucion RK4 method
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
ta, xa, ya = DepredadorPresa(0, 5, 3000, 120, 0.2)    
tb, xb, yb = DepredadorPresa(0, 5, 5000, 100, 0.2)    

plt.plot(ta,xa,"g", label="conejos = 3000")
plt.plot(ta,ya,"r", label="linces = 120")
plt.plot(tb,xb,"b", label="conejos = 5000")
plt.plot(tb,yb,"o", label="linces = 100")

plt.legend()
plt.xlabel("Tiempo[años]")
plt.ylabel("cantidad de animales")
plt.grid()
plt.show()