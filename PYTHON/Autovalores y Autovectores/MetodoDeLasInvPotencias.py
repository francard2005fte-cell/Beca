import numpy as np

def PotenciasInversas(A, alpha, epsilon = 1.e-6, Maxit = 100):
    N = len(A[0,:])
    A = A.astype(float) 
    X = np.ones(N)
    X = X.astype(float)
    
    # Condiciones iniciales
    A = A - alpha * np.identity(N)
    LambdaInicial = 0
    cnt = 0
    error = 1
    
    while cnt <= Maxit:
        cnt += 1
        
        # Define Y = (A-alpha*I)**(-1) * X
        Y = np.linalg.solve(A,X)
        # Resuelve autovalor dominante de la inversa de A
        # Donde u = 1/(lambda-alpha)
        u = X @ Y
        
        if np.linalg.norm(Y) == 0:
            break
        X = Y / np.linalg.norm(Y)
        
        lambdaFinal = 1/u + alpha
        
        error = abs(LambdaInicial-lambdaFinal)
        if error <= epsilon:
            return lambdaFinal, X
        print(LambdaInicial)
        LambdaInicial = lambdaFinal
    print("Maximo de iteraciones")
    return lambdaFinal, X

A = np.array([[2, 1],
              [1, 3]])

res = PotenciasInversas(A,3)
print(res)
        
        
        
    