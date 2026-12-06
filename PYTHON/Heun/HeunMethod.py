import numpy as np
import matplotlib.pyplot as plt

def f(t,y):
    # return t**2 - y
    return np.exp(-2*t)-2*y
def HeunMethod(f,a,b,y0,h):
    M = int((b-a)/h)
    Y = np.zeros(M+1)
    T = np.arange(a,b+h,h)
    Y[0] = y0
    for i in range(M):
        k1 = f(T[i], Y[i])
        k2 = f(T[i+1], Y[i]+h*k1)
        Y[i+1] = Y[i]+h/2*(k1+k2)
    return T,Y
t1, y1 = HeunMethod(f,0,10,1/10,0.05)
t2, y2 = HeunMethod(f,0,10,1/10,0.1)

print(t1,y1)
print(t2,y2)
plt.plot(t1, (1/10)*np.exp(-2*t1)+t1*np.exp(-t1*2))
plt.plot(t1,y1, "g")#Label = "0.2")
plt.plot(t2,y2, "b")#Label = "0.1")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.grid(True)
plt.show()

