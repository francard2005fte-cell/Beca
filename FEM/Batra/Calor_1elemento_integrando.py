import numpy as np
import matplotlib.pyplot as plt
# import torch

# device = "cuda" if torch.cuda.is_available() else device = "cpu"

## Solucion ec diferencial de calor k u´´ - alpha * u Mediante metodo de elementos finitos
# Inicialmente por dos nodos uno al inicio de la barra y otro al final

Num_nodes = 2
Grad_lib = 1
Num_elementos = Num_nodes - 1
Longitud_Barra = 1.0

n = Num_nodes * Grad_lib

K = np.zeros((n,n))
F = np.zeros(n)
alpha = 0.1
k = 0.1

# Parametrizacion de intervalos de omega e hacia omega M Para poder integrar en los elementos
def Funciones_forma(s, he):  # x1,x2; inicio y final del elemento de la malla  x; Valor del punto a evaluar
    
    # Valores de las funciones base
    N1 = (1-s)/2
    N2 = (1+s)/2
    
    # Derivadas de las funciones base
    d_N1 = -1/he
    d_N2 = 1/he
    
    return N1, N2, d_N1, d_N2

# Submatrices de elemento Ke y relleno Matriz K
e = int(n / Num_nodes)

# numero de steps para la integral usando el metodo del trapecio
N_steps = 1000
ds = 2/N_steps

for e in range(Num_elementos):
    Ke = np.zeros((2,2))
    # Definimos la longitud de este elemento en particular
    x1 = e * (Longitud_Barra / Num_elementos) # Nodo izquierdo
    x2 = (e + 1) * (Longitud_Barra / Num_elementos) # Nodo derecho
    he = x2 - x1

    # Integral, metodo del trapecio
    for step in range(N_steps-1):
        s = step * ds - 1
        s_next = (step+1) * ds - 1
        
        N1, N2, d_N1, d_N2 = Funciones_forma(s, he)
        N1_next, N2_next, d_N1_next, d_N2_next = Funciones_forma(s_next, he)
        
        Ke[0,0] += ds * he/2 * (k * d_N1**2 + alpha * N1**2+k * d_N1_next**2 + alpha * N1_next**2)/2
        Ke[0,1] += ds * he/2 * (k * d_N1*d_N2 + alpha * N1*N2 + k * d_N1_next*d_N2_next + alpha * N1_next*N2_next)/2
        Ke[1,1] += ds * he/2 * (k * d_N2**2 + alpha * N2**2 + k * d_N2_next**2 + alpha * N2_next**2)/2
        
    K[e,e] =+ Ke[0,0]
    K[e+1, e] =+ Ke[0,1]
    K[e, e+1] =+ Ke[0,1]
    K[e+1, e+1] =+ Ke[1,1]
    print(f"elemento = {e}")

    
print("Matriz de Rigidez Global K:")
print(K)
    

    