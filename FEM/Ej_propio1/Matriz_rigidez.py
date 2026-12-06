import numpy as np
import torch



def Rigidez_Fuerza(malla, Matriz_Conectividad, K, F, f):

    for e, elemento in enumerate(Matriz_Conectividad):
        n1, n2, n3 = int(elemento[0]), int(elemento[1]), int(elemento[2])

        x1, y1 = malla[n1, 0], malla[n1, 1]
        x2, y2 = malla[n2, 0], malla[n2, 1]
        x3, y3 = malla[n3, 0], malla[n3, 1]

        # Ke = torch.zeros((3, 3), dtype=dtype)
        # print(f"Element: ({e.x1}, {e.y1}), ({e.x2}, {e.y2}), ({e.x3}, {e.y3})")
        Area = 0.5 * abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))
        alpha_i = x2 * y3 - x3 * y2
        beta_i = y2 - y3
        gamma_i = x3 - x2
        alpha_j = x1 * y3 - x3 * y1
        beta_j = y3 - y1
        gamma_j = x1 - x3
        alpha_k = x1 * y2 - x2 * y1
        beta_k = y1 - y2
        gamma_k = x2 - x1

        K[n1, n1] += (beta_i**2 + gamma_i**2) / (4 * Area) # Corregido: gamma_i en lugar de beta_j
        K[n1, n2] += (beta_i * beta_j + gamma_i * gamma_j) / (4 * Area)
        K[n1, n3] += (beta_i * beta_k + gamma_i * gamma_k) / (4 * Area)
        
        K[n2, n2] += (beta_j**2 + gamma_j**2) / (4 * Area)
        K[n2, n3] += (beta_j * beta_k + gamma_j * gamma_k) / (4 * Area)
        
        K[n3, n3] += (beta_k**2 + gamma_k**2) / (4 * Area)
        
        K[n2, n1] += (beta_i * beta_j + gamma_i * gamma_j) / (4 * Area)
        K[n3, n1] += (beta_i * beta_k + gamma_i * gamma_k) / (4 * Area)
        K[n3, n2] += (beta_j * beta_k + gamma_j * gamma_k) / (4 * Area)
        F[n1] += f[n1] * Area / 3
        F[n2] += f[n2] * Area / 3
        F[n3] += f[n3] * Area / 3
        

    return K, F