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

def BC_izq(nodos_izq, Cooords_nodos, df_x, R, S, h, Tinf, Tc):

    for j in range(0, len(nodos_izq) - 2, 2):
            n1, n2, n3 = nodos_izq[j], nodos_izq[j+1], nodos_izq[j+2]
            dof = np.array([n1,n2,n3])
            x1, y1, _ = Cooords_nodos[n1] # Nodo inferior
            x2, y2, _ = Cooords_nodos[n2] # Nodo medio
            x3, y3, _ = Cooords_nodos[n3] # Nodo superior
            
            # Rellenamos con ceros un arreglo de 8 posiciones
            xe = np.zeros(8)
            ye = np.zeros(8)
            
            # Mapeamos a los índices del borde izquierdo (-1, eta)
            # IMPORTANTE: Revisa si tu Funcion_forma Q8 usa 0 (inf), 7 (medio) y 3 (sup)
            xe[0], xe[7], xe[3] = x3, x2, x1
            ye[0], ye[7], ye[3] = y3, y2, y1
    
            Re = np.zeros(3)
            He = np.zeros((3, 3))
    
            for yi, w in zip(xip[:,0], xip[:,1]):
                _, N, ds, _, _ = Funcion_forma(-1.0, yi, xe, ye)
                N_1d = np.array([N[3], N[7], N[0]])
                x_gp = N_1d @ [x1, x2, x3]
                y_gp = N_1d @ [y1, y2, y3]
                q_val = -df_x(x_gp, y_gp)
    
                Re += Tc * N_1d * q_val * ds * w
                Re += N_1d * (h * Tinf) * ds * w
                He += np.outer(N_1d, N_1d) * h * ds * w
    
            R[dof] += Re
            S[np.ix_(dof, dof)] += He


def BC_sup(nodos_sup, Cooords_nodos, df_y, R, S, h, Tinf, Tc):

    for j in range(0, len(nodos_sup) - 2, 2):
            n1, n2, n3 = nodos_sup[j], nodos_sup[j+1], nodos_sup[j+2]
            dof = np.array([n1,n2,n3])
            # Extraemos las coordenadas (asumiendo que Cooords_nodos es Nx3 o Nx2)
            x1, y1, _ = Cooords_nodos[n1] # Nodo inferior
            x2, y2, _ = Cooords_nodos[n2] # Nodo medio
            x3, y3, _ = Cooords_nodos[n3] # Nodo superior
            
            # Rellenamos con ceros un arreglo de 8 posiciones
            xe = np.zeros(8)
            ye = np.zeros(8)
            
            xe[2], xe[6], xe[3] = x3, x2, x1
            ye[2], ye[6], ye[3] = y3, y2, y1
    
            Re = np.zeros(3)
            He = np.zeros((3, 3))
    
            for xi, w in zip(xip[:,0], xip[:,1]):
                _, N, _, ds, _ = Funcion_forma(xi, 1.0, xe, ye)
                N_1d = np.array([N[3], N[6], N[2]])
                x_gp = N_1d @ [x1, x2, x3]
                y_gp = N_1d @ [y1, y2, y3]
                q_val = df_y(x_gp, y_gp)
    
                Re += Tc * N_1d * q_val * ds * w
                Re += N_1d * (h * Tinf) * ds * w
                He += np.outer(N_1d, N_1d) * h * ds * w
    
            R[dof] += Re
            S[np.ix_(dof, dof)] += He


def T_fija_der_aba_SOLVER(nodos_inf, nodos_drc, Cooords_nodos, Matriz_conectividad, f, R, S, nn):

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
