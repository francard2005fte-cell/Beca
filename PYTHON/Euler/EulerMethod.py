import numpy as np


def f(k,L,y):
    return y*k*(L-y)
def integral()

def EulerMethod(f, a, b, h, k, L, y0):
    M = int((b-a)/h)
    Y = np.zeros(M+1)
    T = np.zeros(M+1)
    Y[0] = y0
    for i in range(1,60):
        T[i] = a + i*h
        Y[i] = Y[i-1] + h * f(T[i],Y[i])
        print(Y[i])
    return [T[i],Y[i]]
res = EulerMethod(f, 0, 3, 24, 1)
print(res)
        