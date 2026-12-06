import numpy as np
import matplotlib.pyplot as plt

def p(t):
    return 1/t
def q(t):
    return -1/t**2
def r(t):
    return 1

def SisTrigonal(A,B,C,D):
    """
    Resolucion sistema matricial trigonal mediante eliminacion de la diagonal inferior y normalizacion de la diagonal principal
    A: Diagonal inferior
    B: Ciagonal intermedia
    C: Diagonal superior
    D: Vector de terminos independientes
    X: Vecrot solucion
    """
    N = len(D)
    
    Ac = A.copy()
    Bc = B.copy()
    Cc = C.copy()
    Dc = D.copy()
    
    for i in range(1,N):
        mult = Ac[i]/Bc[i-1]
        Bc[i] = Bc[i] - mult*Cc[i-1]
        Dc[i] = Dc[i] - mult*Dc[i-1]
    X = np.zeros(N)
    X[N-1] = Dc[N-1]/Bc[N-1]
    for i in range(N-2, -1, -1):
        X[i] = (Dc[i] - Cc[i]*X[i+1])/Bc[i]
    return X

def DiferenciasFinitas(a,b,alpha,beta,M):
    """
    Resolucion Ecuaciones diferenciales de 2do orden del tipo X" = p(t) * x' + q(t) * x + r(t) mediante metodo de diferencias finitas.
    X' = (x(t(i+1))-x(t(i)))/2*h  #derivada en el punto central mediante los puntos de alrededor
    X" = (x(t(i-1)) - 2*x(t(i)) + x(t(i+1))) / h**2 #diferencia entre pendientes hacia delante y atras
    se resuleve sistema matricial trigonal con coedicientes
    A(i) = -1 - h/2 * P(i)      #x(i-1)
    B(i) = 2 - h**2 * q(i)      #x(i)
    C(i) = h/2 * p(i) -1        #x(i+1)
    D(i) = -h**2 * r(t)
    """
    N = M-1
    h = (b-a)/M
    T = np.linspace(a+h,b-h,N)
    Va = np.zeros(N)
    Vb = np.zeros(N)
    Vc = np.zeros(N)
    Vd = np.zeros(N)
    
    # Rellenado de vectores de la matriz de funciones de diferencias finitas
    for i in range(N):
        
        Va[i] = -1 - h/2 * p(T[i])
        Vb[i] = 2 + h**2 * q(T[i])
        Vc[i] = h/2 * p(T[i]) - 1
        Vd[i] = -h**2 * r(T[i])
        
    # Ajuste de fornteras
    Vd[0] -= Va[0] * alpha
    Vd[-1] -= Vc[-1] * beta

    X_resultado = SisTrigonal(Va, Vb, Vc, Vd)   
    
    return T, X_resultado

t, x = DiferenciasFinitas(0.5, 4.5, 1, 2, 20)

ya = t**2 + 4*t + 5
yb = (0.2913843206 * np.cos(t) + 1.001299385 * np.sin(t))/np.sqrt(t)
yc = t**2 - 0.2525826491 * t - 2.5284442297 * t * np.log(t)

plt.plot(t,x,label="Aproximacion")
plt.plot(t,yc,label="Funcion exacta")
plt.grid()
plt.legend()
plt.xlabel("Tiempo")
plt.ylabel("X")
plt.show()