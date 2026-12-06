import numpy as np
import matplotlib.pyplot as plt

def f(t,x,y):   #funcion dx/dt
    return y
def g(t,x,y):   #funcion d(dx/dt)/dt
    #return 8*np.sin(5*t)-25*x   #Ej 10
    return 9*np.sin(5*t)-20*y-125*x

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
t, x, y= RK4Method(0,2.0,0,0,0.05)

plt.plot(t,y)
plt.grid()
plt.show()