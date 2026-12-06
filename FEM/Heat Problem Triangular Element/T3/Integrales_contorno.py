import numpy as np
from Funciones_forma import Funcion_forma

gp = 1/np.sqrt(3)

def _neumann(nodos, coords, flujo, R, k, h, Tinf, S):
    # 2 puntos de Gauss sobre t en [0,1]
    tg = np.array([-gp, gp])
    for n1, n2 in zip(nodos[:-1], nodos[1:]):
        x1, y1 = coords[n1,:2]
        x2, y2 = coords[n2,:2]
        L = np.hypot(x2 - x1, y2 - y1)
        ds = L/2
        dof = [n1, n2]
        Re = np.zeros(2); He = np.zeros((2, 2))

        for t in tg:
            N = np.array([0.5*(1-t), 0.5*(t+1)])
            xg = N @ [x1, x2]; yg = N @ [y1, y2]
            Re += (k * flujo(xg, yg) + h * Tinf) * N * ds
            He += h * np.outer(N, N) * ds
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
