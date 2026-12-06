import numpy as np

def Potencias(A, X, epsilon = 1.e-6, maxit = 100):
    """
    Resolucion de autovalores y autovectores por metodo de potencias
    
    Input:
    :param A: Matriz de orden n x n
    :param X: Vector inicial de orden n x 1
    :param epsilon: Tolerancia
    :param maxit: Maximo numero de iteraciones
    Output:
    :param landa: Autovalor dominante (autovalor mas grande)
    :param V: Autovector dominante
    """
    N = len(A[0,:])
    X = np.ones(N)
    # Parametros iniciales
    lambda1 = 0
    contador = 0
    error = 1
    
    # Normalizacion de X de entrada
    while contador <= maxit:
        contador += 1
        
        Y = A @ X
        
        lambda2 = X @ Y
        
        if np.linalg.norm(Y) == 0:
            print("division por cero")
            break
        X = Y / np.linalg.norm(Y)
        error = abs(lambda1 - lambda2)
        if error <= epsilon:
            return lambda2, X
        lambda1 = lambda2
    print("MAXIMO DE ITERACIONES")
    return lambda2, X

# Ejercicio a
# A = np.array([[1, 2, -1],
#               [1, 0, 1],
#               [4, -4, 5]]) ;     A = A.astype(float)

# Ejercicio b
A = np.zeros((15,15))
for j in range(15):
    for i in range(15):
        if i == j: A[j,i] = i+j
        else: A[j,i] = i*j

N = len(A[0,:])
# Determino el rango hasta el maximo de autovalores que puede tener una matriz cuadrada
AutoValores = np.zeros(N)
AutoVectores = np.zeros((N,N))
# Punto inicial del autovector transladado
alpha = 13.1

for i in range(N):
    AutoValores[i], AutoVectores[:,i] = Potencias(A, alpha)
    
    # Tecnica de deflacion, donde A = sumatoria lamda * v * v´ donde v*v' = 1, se restan estos autovalores y se pueden encontrar los demas.
    Producto = np.outer(AutoVectores[:,i],AutoVectores[:,i])
    A -= AutoValores[i] * Producto

    
    print(f"Autovalor {i+1} = {AutoValores[i]}, AutoVector {i+1} = {AutoVectores[i]} \n")
     