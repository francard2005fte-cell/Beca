import numpy as np
from Example_8_2_eight_node.Funciones_forma import Funcion_forma

cc = np.sqrt(3/5)
w1 = 8/9
w2 = 5/9

xip = np.array([
                [0.0, w1],
                [cc, w2],
                [-cc, w2]
                ])

def BC_izq(Ndivy, Ndivx, Cooords_nodos, Matriz_conectividad, df_x, R, S, h, Tinf, Tc):

    for j in range(Ndivy):
        n = int(j * Ndivx)

        dof = Matriz_conectividad[n, :] 
        xe = Cooords_nodos[dof, 0]
        ye = Cooords_nodos[dof, 1]

        Re = np.zeros(8)
        He = np.zeros((8,8))

        for IP in range(xip.shape[0]):
            eta = xip[IP, 0]
            weight = xip[IP, 1]

            _, N, ds, _, _ = Funcion_forma(-1.0, eta, xe, ye)

            x_gp = N@xe
            y_gp = N@ye

            q_val = -df_x(x_gp,y_gp)

            Re += Tc *N * q_val * ds * weight
            Re += N * (h * Tinf) * ds * weight
            He += np.outer(N, N) * h * ds * weight
        R[dof] += Re
        S[np.ix_(dof,dof)] += He


def BC_sup(Ndivy, Ndivx, Cooords_nodos, Matriz_conectividad, df_y, R, S, h, Tinf, Tc):

    for j in range(Ndivx):

        n =  int(Ndivx*(Ndivy-1) + j)

        dof = Matriz_conectividad[n, :] 
        xe = Cooords_nodos[dof, 0]
        ye = Cooords_nodos[dof, 1]

        Re = np.zeros(8)
        He = np.zeros((8,8))

        for IP in range(xip.shape[0]):
            psi = xip[IP, 0]
            weight = xip[IP, 1]

            _, N, _, ds, _ = Funcion_forma(psi, 1.0, xe, ye)

            x_gp = N@xe
            y_gp = N@ye

            q_val = df_y(x_gp,y_gp)

            Re += Tc * N * q_val * ds * weight
            Re += N * (h * Tinf) * ds * weight
            He += np.outer(N, N) * h * ds * weight
        R[dof] += Re
        S[np.ix_(dof,dof)] += He


def T_fija_der_aba_SOLVER(base, Cooords_nodos, Matriz_conectividad, f, R, S, nn):
    # Identificamos los nodos de cada borde
    tol = 1e-6
    nodos_derecha = np.where(np.abs(Cooords_nodos[:, 0] - base) <= tol)[0]
    nodos_abajo = np.where(np.abs(Cooords_nodos[:, 1] - 0.0) <= tol)[0]

    # Unimos los nodos asegurando que no haya duplicados (por la esquina inferior derecha)
    NU = np.unique(np.concatenate((nodos_derecha, nodos_abajo)))
    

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
