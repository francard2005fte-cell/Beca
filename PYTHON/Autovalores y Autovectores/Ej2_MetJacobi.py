import numpy as np
import matplotlib.pyplot as plt

def Jacobi(A, epsilon = 1.e-7, maxit = 100):
    """
    Resolucion numerica de autovalores y autovectores mediante metodo de Jacobi
    
    Input
    :param A: Matriz a resolver (n x n)
    :param epsilon: Tolerancia
    
    Output:
    :param D: Matriz diagonal (n x n)
    :param V: Matriz de autovectores (n x n)
    """
    n = len(A[0,:])
    D = A.copy()
    V = np.identity(n)
    
    iter = 0
    # Restringe iteraciones
    while iter <= maxit:
        iter += 1
        # Seleccion de a(pq) siendo el maximo por debajo de la diagonal para reducir a 0
        p = 0 ; q = 0 ; a_max = 0
        for i in range(n-1):
            for j in range(i+1,n):
                if abs(D[j,i]) >= a_max:
                    p = i ; q = j ; a_max = abs(D[j,i])
                    
        # Condicion para finalizar
        if a_max <= epsilon:
            break
        
        theta = (-D[p,p] + D[q,q])/(2*D[q,p])
        t = np.sign(theta)/(abs(theta)+(theta**2+1)**(1/2))
        c = 1/(t**2+1)**(1/2)
        s = c*t
        
        # Matriz de rotacion
        R = np.identity(n) ; R[p,p] = c ; R[q,q] = c ; R[q,p] = -s ; R[p,q] = s
        
        #Primera rotacion B = R'*A
        for k in range(n):
            if k != p and k != q:
                dkp = D[k,p]
                dkq = D[k,q]

                D[k,p] = c*dkp - s*dkq
                D[p,k] = D[k,p] 
                
                D[k,q] = s*dkp + c*dkq
                D[q,k] = D[k,q]
        
        # Actualiza diagonal
        app = D[p,p]
        aqq = D[q,q]
        apq = D[p,q]
        
        # Multiplicacion B * R
        D[p,p] = c**2*app - 2*c*s*apq + s**2*aqq
        D[q,q] = s**2*app + 2*c*s*apq + c**2*aqq
        D[q,p] = 0
        D[p,q] = 0   
        
        for k in range(n):
            vkp = V[k,p]
            vkq = V[k,q]
            
            V[p,k] = c*vkp - s*vkq
            V[q,k] = s*vkp + c*vkq
    Autovalores = np.zeros(n)
    for i in range(n):
        Autovalores[i] = D[i,i]
    return Autovalores, V

k1 = 3 ; k2 = 2 ; k3 = 1
m1 = 1 ; m2 = 1 ; m3 = 1

K = np.array([[(k1+k2)/m1, -k2/m1, 0],
              [-k2/m2, (k3+k2)/m2, -k3/m2],
              [0, -k3/m3, k3/m3]
              ])
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Datos del sistema
# -----------------------------
k1 = 0.2 ; k2 = 0.4 ; k3 = 0.3
m1 = 2.5 ; m2 = 2.5 ; m3 = 2.5

# Matriz del sistema (K/M)
K = np.array([
    [(k1+k2)/m1,   -k2/m1,        0       ],
    [  -k2/m2,   (k2+k3)/m2,   -k3/m2     ],
    [     0,        -k3/m3,    -k3/m3     ]
])

# -----------------------------
# Autovalores y autovectores
# -----------------------------
# K * V = lambda * V
omega2, V = np.linalg.eig(K)

# ordenar por frecuencia creciente
idx = np.argsort(omega2)
omega2 = omega2[idx]
V = V[:, idx]

omega = np.sqrt(omega2)

print("Frecuencias naturales:")
print(omega)
print("\nModos (autovectores):")
print(V)

# -----------------------------
# Tiempo
# -----------------------------
T = np.linspace(0, 10, 100)

# -----------------------------
# Graficar cada modo
# -----------------------------
for i in range(3):          # modo i
    plt.figure()

    phi = V[:, i]                  # forma modal (3,)
    sinwt = np.sin(omega[i] * T)   # (100,)

    # X[j,t] = phi[j] * sin(omega[i]*t)
    X = np.outer(phi, sinwt)       # (3,100)

    for j in range(3):             # masa j
        plt.plot(T, X[j], label=f"x{j+1}")

    plt.title(f"Modo {i+1}   ω = {omega[i]:.3f}")
    plt.xlabel("t")
    plt.ylabel("desplazamiento")
    plt.legend()
    plt.grid()

plt.show()
