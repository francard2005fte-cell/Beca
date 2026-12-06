import torch
import numpy as np
import matplotlib.pyplot as plt

if torch.cuda.is_available():
    torch.set_default_device("cuda")
else:
    torch.set_default_device("cpu")
torch.set_default_dtype(torch.float32)

# Defino Datos del problema
grad_lib = 1
n_elementos = 5
n_nodes = n_elementos + 2
n = n_nodes * grad_lib
f = 700.0      

K = torch.zeros((n , n))
F = torch.zeros(n)

class element:
    x1 = 0.0
    x2 = 0.0   
    x3 = 0.0
    y1 = 0.0
    y2 = 0.0
    y3 = 0.0
    n1 = 0
    n2 = 0
    n3 = 0

# Generacion malla
malla = []
for i in range(n_elementos):
    e = element()
    
    # 'c' representa el avance en el eje x. 
    # Para i=0,1 -> c=0. Para i=2,3 -> c=1, etc.
    c = i // 2 
    
    if i % 2 == 0:
        # Triángulo inferior del cuadrado
        e.x1 = c
        e.y1 = 0
        e.x2 = c + 1
        e.y2 = 0
        e.x3 = c
        e.y3 = 1
        
        # Asignación de Nodos (ID Global)
        e.n1 = 2 * c           # Nodo en (c, 0)
        e.n2 = 2 * (c + 1)     # Nodo en (c+1, 0)
        e.n3 = 2 * c + 1       # Nodo en (c, 1)
        
    else:
        # Triángulo superior del cuadrado
        e.x1 = c + 1
        e.y1 = 0
        e.x2 = c
        e.y2 = 1
        e.x3 = c + 1
        e.y3 = 1
        
        # Asignación de Nodos (ID Global)
        e.n1 = 2 * (c + 1)     # Nodo en (c+1, 0)
        e.n2 = 2 * c + 1       # Nodo en (c, 1)
        e.n3 = 2 * (c + 1) + 1 # Nodo en (c+1, 1)
    
    malla.append(e)


for e, count in zip(malla, range(len(malla))):
    n1, n2, n3 = e.n1, e.n2, e.n3

    # Ke = torch.zeros((3, 3), dtype=dtype)
    # print(f"Element: ({e.x1}, {e.y1}), ({e.x2}, {e.y2}), ({e.x3}, {e.y3})")
    Area = 0.5 * abs((e.x2 - e.x1) * (e.y3 - e.y1) - (e.x3 - e.x1) * (e.y2 - e.y1))
    alpha_i = e.x2 * e.y3 - e.x3 * e.y2
    beta_i = e.y2 - e.y3
    gamma_i = e.x3 - e.x2
    alpha_j = e.x1 * e.y3 - e.x3 * e.y1
    beta_j = e.y3 - e.y1
    gamma_j = e.x1 - e.x3
    alpha_k = e.x1 * e.y2 - e.x2 * e.y1
    beta_k = e.y1 - e.y2
    gamma_k = e.x2 - e.x1

    K[n1, n1] += (beta_i**2 + gamma_i**2) / (4 * Area) # Corregido: gamma_i en lugar de beta_j
    K[n1, n2] += (beta_i * beta_j + gamma_i * gamma_j) / (4 * Area)
    K[n1, n3] += (beta_i * beta_k + gamma_i * gamma_k) / (4 * Area)
    
    K[n2, n2] += (beta_j**2 + gamma_j**2) / (4 * Area)
    K[n2, n3] += (beta_j * beta_k + gamma_j * gamma_k) / (4 * Area)
    
    K[n3, n3] += (beta_k**2 + gamma_k**2) / (4 * Area)
    
    K[n2, n1] += (beta_i * beta_j + gamma_i * gamma_j) / (4 * Area)
    K[n3, n1] += (beta_i * beta_k + gamma_i * gamma_k) / (4 * Area)
    K[n3, n2] += (beta_j * beta_k + gamma_j * gamma_k) / (4 * Area)
print("Matriz de Rigidez K:")
print(K)

def apply_boundary_condition(K_mat, F_vec, node_index, value):
    # a. Trasladamos la carga que genera este desplazamiento a los nodos libres
    F_vec -= K_mat[:, node_index] * value
    
    # b. Aislamos el nodo haciendo la fila y columna igual a 0
    K_mat[:, node_index] = 0
    K_mat[node_index, :] = 0
    
    # c. Forzamos que la ecuación local sea 1 * u_i = value
    K_mat[node_index, node_index] = 1.0
    F_vec[node_index] = value

# Aplicamos los desplazamientos fijos
apply_boundary_condition(K, F, 0, 10.0)
# apply_boundary_condition(K, F, 1, 10.0)
apply_boundary_condition(K, F, -1, 0.0)

u = torch.linalg.solve(K, F)
print("Desplazamientos u:")
print(u)
