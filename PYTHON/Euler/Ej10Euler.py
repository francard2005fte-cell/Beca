import numpy as np
import matplotlib.pyplot as plt

def EulerMethod(a=0,b=20,h=0.01,y0=250):
    M = int((b-a)/h)
    T = np.zeros(M+1)
    Y = np.zeros(M+1)
    t = np.zeros(M+1)
    t = np.linspace(a,b,M+1)
    Y[0] = y0
    T[0] = 0
    print(M)
    for i in range(1,M+1):
        Y[i] = Y[i-1] + h*(1.3*Y[i-1] - 0.25 * (Y[i-1]**2) - 0.0001*Y[i-1]*T[i-1])
        T[i] = T[i-1] + h*(Y[i-1]+Y[i])/2
    return t, Y
t1, y1 = EulerMethod(y0=250)
t2, y2 = EulerMethod(y0=200)
t3, y3 = EulerMethod(y0=300)

plt.plot(t1, y1, label="y(0)=250")
plt.plot(t2, y2, label="y(0)=200")
plt.loglog(t3, y3, label="y(0)=300")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.legend()
plt.grid()
plt.show()

    
