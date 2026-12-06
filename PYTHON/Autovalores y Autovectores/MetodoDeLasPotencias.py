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
    N = len(X)
    # Parametros iniciales
    lambda1 = 0
    contador = 0
    error = 1
    state = 1
    # Normalizacion de X de entrada
    X = X / np.linalg.norm(X)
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

A = np.array([[2, 1],
              [1, 3]])

X = np.array([1,1])

res = Potencias(A, X)
            
print(res)
            
        
    