import numpy as np
from Matriz_rigidez import Rigidez_Fuerza
from Mallador_rectangulo import mallador_rectangulo

def funcion_prueba(x, y, a0, a1, a2):
        u = a1 * x**2 + a2 * y**2 + a0
        du_dx2 = 2 * a1
        du_dy2 = 2 * a2

        f = np.ones_like(x)  # Inicializo f con la misma forma que x
        f *= - (du_dx2 + du_dy2) + u
        return u, f

# Defino longitudes de b y h, lado y altura del rectangulo
b = 1
h = 1
# Defino la cantidad de nodos por dimension
N_nodos_b = 100
N_nodos_h = 100

# Genero la malla y la matriz de conectividad
malla, Matriz_Conectividad = mallador_rectangulo(b, h, N_nodos_b, N_nodos_h)

# Determino valores de prueba 
a0 = b/2
a1 = 1
a2 = 1
u_analitica, f = funcion_prueba(malla[:, 0], malla[:, 1], a0, a1, a2)


# inicializo la matriz de rigidez K y el vector de fuerzas F en ceros
K_0 = np.zeros((N_nodos_b * N_nodos_h, N_nodos_b * N_nodos_h))
F_0 = np.zeros((N_nodos_b * N_nodos_h, 1))

# Calculo la matriz de rigidez K y el vector de fuerzas F
K, F = Rigidez_Fuerza(malla, Matriz_Conectividad, K_0, F_0, f)



u = np.linalg.solve(K, F)

print(F)
print("Solución del sistema K*u = F:")
print(u)
print("Solucion analítica:")
print(u_analitica)