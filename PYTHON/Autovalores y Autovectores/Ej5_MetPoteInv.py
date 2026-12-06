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
        LambdaInicial = lambdaFinal
    print("Maximo de iteraciones")
    return lambdaFinal, X
A = np.array([[0.4, 0.2, 0.1],
              [0.4, 0.6, 0.1],
              [0.2, 0.2, 0.8]])

alpha = 1.1

lamb, x = PotenciasInversas(A,alpha)
x = x / np.sum(x)
Dist = 80000*x
print(f"autoversor {iter} = {lamb}, Autovector {iter} = {x}")
print(f"Distribucion estable para 80000 habitantes es \n Empresa X = {Dist[0]} \n Empresa Y = {Dist[1]}, \n Empresa Z = {Dist[2]}")
        
        
        
    