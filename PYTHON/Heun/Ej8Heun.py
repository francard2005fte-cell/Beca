import numpy as np
import matplotlib.pyplot as plt

def g(t,y):
    # return t**2 - y
    #return np.exp(-2*t)-2*y
    return 2*t*y**2
def HeunMethod(f,a,b,y0,h):
    M = int((b-a)/h)
    Y = np.zeros(M+1)
    T = np.arange(a,b+h,h)
    Y[0] = y0
    for i in range(M):
        k1 = f(T[i], Y[i])
        k2 = f(T[i+1], Y[i]+h*k1)
        Y[i+1] = Y[i]+h/2*(k1+k2)
    return Y[M]

def aproximador(f,a,b,y0,h,Ea = 1.e-6):
    
    y1 = HeunMethod(f,a,b,y0,h)
    y2 = HeunMethod(f,a,b,y0,h/2)
    D_p = y2 + (y2-y1)/3

    while True:
        print(h)
        h/=2
        y1 = y2
        y2 = HeunMethod(f,a,b,y0,h/2)
        D = y2 + (y2 - y1)/3
        if abs(D-D_p)<=Ea:
            break
        D_p = D
    print(D, h)
    return D, h
h1 = aproximador(g,0,2,1,0.05)
        



