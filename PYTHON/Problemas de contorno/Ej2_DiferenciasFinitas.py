import numpy as np
import matplotlib.pyplot as plt

def p(t):
    return (-2/t)
def q(t):
    return (2/t**2)
def r(t):
    return (10*np.cos(np.log(t)))/t

def sistrigonal(A,B,C,D):
    Ac = A.copy()
    Bc = B.copy()
    Cc = C.copy()
    Dc = D.copy()
    M = len(D)
    X = np.zeros(M)
    
    for i in range(1,M):
        mult = Ac[i]/Bc[i-1]
        Bc[i] = Bc[i] - mult*Cc[i-1]
        Dc[i] = Dc[i] - mult*Dc[i-1]
    
    X[M-1] = Dc[M-1]/Bc[M-1]
    for i in range(M-2,-1,-1):
        X[i] = (Dc[i]-Cc[i]*X[i+1])/Bc[i]
    return X

def DifFinitas(a,b,h,alpha,beta,N):
    M = N-1
    h = (b-a)/M
    A = np.zeros(M)
    B = np.zeros(M)
    C = np.zeros(M)
    D = np.zeros(M)
    T = np.linspace(a+h,b-h,M)
    
    for i in range(M):
        A[i] = -1-h/2*p(T[i])
        B[i] = 2-h**2*q(T[i])
        C[i] = h/2 * p(T[i])-1
        D[i] = -h**2*r(T[i])
    print(A,B,C,D)
    D[0] = D[0] - A[0]*alpha
    D[-1] = D[-1] - C[-1]*beta
    
    x = sistrigonal(A,B,C,D)
    
    return x, T

X1, _ = DifFinitas(1,3,0.2,1,-1,20)
X2, _ = DifFinitas(1,3,0.1,1,-1,20)
X3, t = DifFinitas(1,3,0.05,1,-1,20)
print("Tiempo:",t,"\n Resultados:", X1)

plt.plot(t,X1)
plt.plot(t,X2)
plt.plot(t,X3)
plt.show()
        