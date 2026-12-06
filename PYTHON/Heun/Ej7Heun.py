import numpy as np
import matplotlib.pyplot as plt
"""
Ley estimulo respuesta
R; reaccion
E; estimulo
"""
def res(s,r):
    return 1/s
def Heun(f,a,b,r0,h):
    M = int((b-a)/h)
    R = np.zeros(M+1)
    S = np.arange(a,b+h,h)
    R[0] = r0
    for i in range(M):
        k1 = f(S[i],R[i])
        k2 = f(S[i+1],R[i]+h*k1)
        R[i+1] = R[i] + h/2*(k1+k2)
    return S, R
s1, r1 = Heun(res,0.1,5.1,0,0.1)
plt.plot(s1,r1,"g")
plt.plot(s1,np.log(s1/0.1))
plt.grid()
plt.ylabel("R")
plt.xlabel("S")
plt.show()