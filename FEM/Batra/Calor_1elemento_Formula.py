import numpy as np
import matplotlib.pyplot as plt
# import torch

# device = "cuda" if torch.cuda.is_available() else device = "cpu"

## Solucion ec diferencial de calor k u´´ - alpha * u Mediante metodo de elementos finitos
# Inicialmente por dos nodos uno al inicio de la barra y otro al final

Num_nodes = 10
int_nodes = Num_nodes-1
Grad_lib = 1
Num_elementos = Num_nodes - 1
Longitud_Barra = 3.0

n = Num_nodes * Grad_lib

K = np.zeros((n,n))
F = np.zeros(n-1)
alpha = 3
k = 2

# Submatrices de elemento Ke y relleno Matriz K
e = int(n / Num_nodes)


for e in range(Num_elementos):
    # Definimos la longitud de este elemento en particular
    x1 = e * (Longitud_Barra / Num_elementos) # Nodo izquierdo
    x2 = (e + 1) * (Longitud_Barra / Num_elementos) # Nodo derecho
    he = x2 - x1
        
    K[e,e] += k/he + alpha * he/3
    K[e+1, e] += -k/he + alpha * he / 6
    K[e, e+1] += -k/he + alpha * he / 6
    K[e+1, e+1] += k/he + alpha * he/3
    print(f"elemento = {e}")

    
print("Matriz de Rigidez Global K:")
print(K) 

K_real = K[0:int_nodes, 0:int_nodes]
    
# Suponiendo que el flujo vale f1 = 5
F[:] = -20 * K[0:int_nodes,-1]
F[0] = 5

print(f"F = {F}")

d = np.zeros(n)
d[0:int_nodes] = np.linalg.solve(K_real,F)
d[int_nodes] = 20

print(f"d = {d}")

X = np.linspace(0,Longitud_Barra,n)
plt.plot(X, d)
plt.grid()
plt.show()