import numpy as np
import matplotlib.pyplot as plt

def g(t,y):     #funcion a aproximar
    # return t**2-y     #f1
    return 2*t*y**2   #f2

def RK4(f,a,b,y0,h):
    M = int((b-a)/h)
    T = np.linspace(a,b,M+1)
    Y = np.zeros(M+1)
    Y[0] = y0
    for i in range(M):
        k1 = h* f(T[i],Y[i])
        k2 = h* f(T[i]+h/2, Y[i]+k1/2)
        k3 = h* f(T[i]+h/2, Y[i]+k2/2)
        k4 = h* f(T[i]+h, Y[i]+k3)
        Y[i+1] = Y[i]+(k1+2*k2+2*k3+k4)/6
    return T, Y
#t, y = RK4(g,0,3,1,0.1)         #h = 0.1 (blue)
t1, y1 = RK4(g,0,0.94,1,0.05)      #h = 0.05 (green)

#plt.plot(t,y)
plt.plot(t1,y1,"g")
# plt.plot(t,-np.exp(-t)+t**2-2*t+2,"r")   #Funcion real 1
plt.plot(t1,1/(1-(t1**2)),"r")   #Funcion real 2
plt.grid()
plt.show()
    