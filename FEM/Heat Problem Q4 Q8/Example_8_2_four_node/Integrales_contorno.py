import numpy as np
from Example_8_2_four_node.Funciones_forma import Funcion_forma

# cc = np.sqrt(3/5)
# w1 = 8/9
# w2 = 5/9

# xip = np.array([
#                 [0.0, w1],
#                 [cc, w2],
#                 [-cc, w2]
#                 ])

cc = 1/np.sqrt(3)
puntos_gauss = [-cc, cc]
pesos = [1.0, 1.0]


def BC_izq(nodos_izq, Cooords_nodos, Matriz_conectividad, df_x, R, S, h, Tinf, Tc):

    # Iteramos sobre los segmentos que forman el borde (pares de nodos)
    for j in range(len(nodos_izq) - 1):
        n1, n2 = nodos_izq[j], nodos_izq[j+1]
        dof_1d = [n1, n2]
        x1, y1, _ = Cooords_nodos[n1]
        x2, y2, _ = Cooords_nodos[n2]
        xe = np.array([x2, 0.0, 0.0, x1])
        ye = np.array([y2, 0.0, 0.0, y1])

        Re = np.zeros(2)
        He = np.zeros((2, 2))

        for yi, w in zip(puntos_gauss, pesos):
            _, N, ds, _, _ = Funcion_forma(-1.0, yi, xe, ye)
            N_1d = np.array([N[3], N[0]])
            x_gp = N_1d @ [x1, x2]
            y_gp = N_1d @ [y1, y2]
            q_val = -df_x(x_gp, y_gp)

            Re += Tc * N_1d * q_val * ds * w
            Re += N_1d * (h * Tinf) * ds * w
            He += np.outer(N_1d, N_1d) * h * ds * w

        R[dof_1d] += Re
        S[np.ix_(dof_1d, dof_1d)] += He


def BC_sup(nodos_sup, Cooords_nodos, Matriz_conectividad, df_y, R, S, h, Tinf, Tc):

    for j in range(len(nodos_sup) - 1):
        n1, n2 = nodos_sup[j], nodos_sup[j+1]
        dof_1d = [n1, n2]
        x1, y1, _ = Cooords_nodos[n1]
        x2, y2, _ = Cooords_nodos[n2]
        xe = np.array([0.0, 0.0, x1, x2])
        ye = np.array([0.0, 0.0, y1, y2])

        Re = np.zeros(2)
        He = np.zeros((2, 2))

        for xi, w in zip(puntos_gauss, pesos):
            _, N, _, ds, _ = Funcion_forma(xi, 1.0, xe, ye)
            N_1d = np.array([N[2], N[3]])
            x_gp = N_1d @ [x1, x2]
            y_gp = N_1d @ [y1, y2]
            q_val = df_y(x_gp, y_gp)

            Re += Tc * N_1d * q_val * ds * w
            Re += N_1d * (h * Tinf) * ds * w
            He += np.outer(N_1d, N_1d) * h * ds * w

        R[dof_1d] += Re
        S[np.ix_(dof_1d, dof_1d)] += He


def T_fija_der_aba_SOLVER(nodos_inf, nodos_drc, Cooords_nodos, Matriz_conectividad, f, R, S, nn):
    # Identificamos los nodos de cada borde

    # Unimos los nodos asegurando que no haya duplicados (por la esquina inferior derecha)
    NU = np.unique(np.concatenate((nodos_drc, nodos_inf)))
    

    # Inicializamos el vector de temperaturas prescritas
    
    x_NU = Cooords_nodos[NU, 0]
    y_NU = Cooords_nodos[NU, 1]
    U = f(x_NU, y_NU)

    nodos_activos = np.unique(Matriz_conectividad)
    dof_free = np.setdiff1d(nodos_activos, NU)

    # 2. Partición de la matriz S y el vector R
    S1 = S[np.ix_(dof_free, dof_free)]
    R1 = R[dof_free].copy()

    # 3. Transferir el efecto de las temperaturas conocidas al vector de cargas
    R1 -= S[np.ix_(dof_free, NU)] @ U

    T1 = np.linalg.solve(S1, R1)
        
    T = np.zeros(nn)
    T[NU] = U
    T[dof_free] = T1

    return T
