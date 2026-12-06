import numpy as np
import matplotlib.pyplot as plt

def g(t,y):
    return np.exp(-t**2/2)

def aproximadorRK4(f,T,Y,F,h,M):
    for i in range(M):
        k1 = h*f(T[i], Y[i])
        k2 = h*f(T[i]+h/2, Y[i]+k1/2)
        k3 = h*f(T[i]+h/2, Y[i]+k2/2)
        k4 = h*f(T[i]+h, Y[i]+k3)
        Y[i+1] = Y[i]+(k1+2*k2+2*k3+k4)/6
    return Y

def integ(f,a,b,y0,h):
    M = int((b-a)/h)
    T = np.linspace(a,b,M+1)
    Y = np.zeros(M+1)
    F = np.zeros(M+1)
    Y[0] = y0
    
    f = aproximadorRK4(g,T,Y,F,h,M)
    
    F = 1/2 + 1/(np.sqrt(2*np.pi))*f
    
    plt.plot(T, F,"r")
    plt.grid()
    plt.show()
    
    print(T,"\n")
    print(F)
    return f
integ(g,0,3,0,0.1)
    
    