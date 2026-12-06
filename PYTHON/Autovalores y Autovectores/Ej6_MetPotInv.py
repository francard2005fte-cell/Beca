import numpy as np

def Cafe(B, alpha, epsilon = 1.e-6, Maxit = 100):
    N = len(B[0,:])
    B = B.astype(float)
    X = np.ones(N)
    X = X.astype(float)
    
    # Condiciones iniciales
    cnt = 0
    Error = 1
    lambdaInicial = 0
    B = B - alpha * np.identity(N)
    
    while Maxit >= cnt:
        cnt += 1
        
        Y = np.linalg.solve(B,X)
        
        u = X @ Y
        
        if np.linalg.norm(Y) == 0:
            print("Norma de Y = 0")
            break
        X = Y / np.linalg.norm(Y)
        
        lambdaFinal = 1/u + alpha
        
        Error = abs(lambdaFinal-lambdaInicial)
        if Error<=epsilon:
            return lambdaFinal, X
        
        lambdaInicial = lambdaFinal
    print("Maximo de iteraciones")
    return lambdaFinal, X

B = 0.1*np.array([
            [1,2,2,6,2],
            [1,1,1,1,2],
            [1,3,4,1,2],
            [3,3,1,1,2],
            [4,1,2,1,2]
            ])

BEsperado = 0.1*np.array([
            [3,2,2,6,2],
            [1,1,1,1,2],
            [1,3,4,1,2],
            [2,3,1,1,2],
            [3,1,2,1,2]
            ])

alpha = 10
lamb, x = Cafe(B, alpha)
lamb1, x1 = Cafe(BEsperado, alpha)
x = x / np.sum(x)
x1 = x1 / np.sum(x1)

GananciaAnualTotal = 60*10**6 * 12
GananciaAnualInicialPorMarca = 60*10**6 * x * 12
GananciaAnualFinalPorMarca = 60*10**6 * x1 * 12
CostoPublicitario = 40*10**6
rendimiento = GananciaAnualFinalPorMarca[0]-GananciaAnualInicialPorMarca[0]
if rendimiento > CostoPublicitario:
    r = "si"
else:
    r = "no"
print(f"Ganancia anual total = ${GananciaAnualTotal} \n Costo Publicitario = ${CostoPublicitario} \n Gacancia de la marca sin publicidad = ${GananciaAnualInicialPorMarca[0]} \n Ganancia esperada con publicidad = ${GananciaAnualFinalPorMarca[0]} \n Rendimiento esperado = ${rendimiento} \n Es rentable la inversion? {r}")
        
        