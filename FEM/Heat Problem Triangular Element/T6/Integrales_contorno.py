import numpy as np
from Funciones_forma import Funcion_forma

# cc = np.sqrt(3/5)
# w1 = 8/9
# w2 = 5/9

# xip = np.array([
#                 [0.0, w1],
#                 [cc, w2],
#                 [-cc, w2]
#                 ])


def _neumann(nodos, coords, flujo, R, k, h, Tinf, S):
    # 3 puntos de Gauss sobre t en [-1,1]
    gp = 0.7745966692
    gx = np.array([-gp,0, gp])          # Gauss 3 puntos en [-1, 1]
    w1 = 5/9; w2 = 8/9
    wg = np.array([w1, w2, w1])          # Pesos de Gauss 3 puntos
    for e in range(0, len(nodos) - 2, 2):
        dof = [nodos[e], nodos[e+1], nodos[e+2]]
        xe = coords[dof, 0]
        ye = coords[dof, 1]

        Re = np.zeros(3); He = np.zeros((3, 3))
        for t, w in zip(gx, wg):

            N = np.array([t*(t - 1)*0.5, 1-t**2, t*(t + 1)*0.5])
            dN = np.array([t - 0.5, -2*t, t + 0.5])

            detJ  = np.hypot(dN @ xe, dN @ ye)      # ds/dxi
            q  = flujo(N @ xe, N @ ye)

            Re += (k*q + h*Tinf) * N * detJ * w
            He += h * np.outer(N, N) * detJ * w

        R[dof] += Re
        S[np.ix_(dof, dof)] += He



def _dirichlet(activos, nodos, coords, f, T):
    nodos = np.unique(nodos)
    T[nodos] = f(coords[nodos, 0], coords[nodos, 1])   # valor prescrito
    return np.setdiff1d(activos, nodos)   

def resolver_activos(S, R, activos, T):
    fijos = np.setdiff1d(np.arange(len(R)), activos)
    S1 = S[np.ix_(activos, activos)]
    R1 = R[activos] - S[np.ix_(activos, fijos)] @ T[fijos]
    T[activos] = np.linalg.solve(S1, R1)
    return T




# def T_fija_der_aba_SOLVER(nodos_inf, nodos_drc, Cooords_nodos, Matriz_conectividad, f, R, S, nn):
#     # Identificamos los nodos de cada borde

#     # Unimos los nodos asegurando que no haya duplicados (por la esquina inferior derecha)
#     NU = np.unique(np.concatenate((nodos_drc, nodos_inf)))
    

#     # Inicializamos el vector de temperaturas prescritas
    
#     x_NU = Cooords_nodos[NU, 0]
#     y_NU = Cooords_nodos[NU, 1]
#     U = f(x_NU, y_NU)

#     nodos_activos = np.unique(Matriz_conectividad)
#     dof_free = np.setdiff1d(nodos_activos, NU)

#     # 2. Partición de la matriz S y el vector R
#     S1 = S[np.ix_(dof_free, dof_free)]
#     R1 = R[dof_free].copy()

#     # 3. Transferir el efecto de las temperaturas conocidas al vector de cargas
#     R1 -= S[np.ix_(dof_free, NU)] @ U

#     T1 = np.linalg.solve(S1, R1)
        
#     T = np.zeros(nn)
#     T[NU] = U
#     T[dof_free] = T1

#     return T
