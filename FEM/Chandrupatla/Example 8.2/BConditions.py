import numpy as np
def Contorno(Ndivx, Ndivy, base, altura, Matriz_conectividad, S, R, h, Tinf, df_x, df_y, Cooords_nodos, f, nn):

    # Conveccion a la izquierda
    for j in range(Ndivy):
        # Calculo del elemento que tiene la cara izquierda
        n = int(j * Ndivx)
        p1, _, _, p4 = Matriz_conectividad[n,:]
        dof = np.array([p1, p4], dtype=int) 

        x1, y1 = Cooords_nodos[int(p1), :]
        x4, y4 = Cooords_nodos[int(p4), :]
        Le = np.hypot(x1 - x4, y1 - y4)

        # Calculo de la contribucion de conveccion
        hmat = Le*h / 6 * np.array([[2, 1], [1, 2]])
        rinf = h*Tinf *Le/2 * np.array([1,1])

        # Guardado en matriz S y R
        S[np.ix_(dof, dof)] += hmat
        R[dof] += rinf

    qsup = df_y(np.linspace(0.0, base, Ndivx), altura)
    # print(f"Flujo en la cara superior: {qsup}")

    # Flujo encima
    for i in range(Ndivx):
        # Se obtiene el elemento que tiene la cara superior
        n =  int(Ndivx*(Ndivy-1) + i)
        _, _, p3, p4 = Matriz_conectividad[n,:]
        dof = np.array([p3, p4], dtype=int) 

        x3, y3 = Cooords_nodos[int(p3), :]
        x4, y4 = Cooords_nodos[int(p4), :]
        Le = np.hypot(x4 - x3, y4 - y3)
        rq = qsup[i] * Le / 2.0 * np.array([1.0, 1.0])

        R[dof] += rq


    qizq = -df_x(0.0, np.linspace(0.0, altura, Ndivy))  

    # Flujo izq
    for i in range(Ndivy):
        # Se obtiene el elemento que tiene la cara superior
        n =  int(Ndivx * i)
        p1, _, _, p4 = Matriz_conectividad[n,:]
        dof = np.array([p1, p4], dtype=int) 

        x1, y1 = Cooords_nodos[int(p1), :]
        x4, y4 = Cooords_nodos[int(p4), :]
        Le = np.hypot(x1 - x4, y1 - y4)
        rqx = qizq[i] * Le / 2.0 * np.array([1.0, 1.0])

        R[dof] += rqx


        # ==========================================
    # DEFINICIÓN DE SPCs (Temperaturas fijas)
    # ==========================================
    tol = 1e-6

    # Identificamos los nodos de cada borde
    nodos_derecha = np.where(np.abs(Cooords_nodos[:, 0] - base) <= tol)[0]
    nodos_abajo = np.where(np.abs(Cooords_nodos[:, 1] - 0.0) <= tol)[0]

    # Temperaturas de frontera
    # T_derecha = f(nodos_derecha, base)
    # T_abajo = f(nodos_abajo, 0.0)
    # print(T_abajo)

    # Unimos los nodos asegurando que no haya duplicados (por la esquina inferior derecha)
    NU = np.unique(np.concatenate((nodos_derecha, nodos_abajo)))


    # Inicializamos el vector de temperaturas prescritas

    x_NU = Cooords_nodos[NU, 0]
    y_NU = Cooords_nodos[NU, 1]
    U = f(x_NU, y_NU)

    # # Asignamos el valor correspondiente a cada nodo fijo
    # for i, nodo in enumerate(NU):
    #     if nodo in nodos_abajo:
    #         U[i] = T_abajo
        
    #     # Colocamos el 'if' de la derecha después. 
    #     # Si hay un nodo en la esquina compartida, prevalecerá este valor.
    #     if nodo in nodos_derecha:
    #         U[i] = T_derecha

    # El número total de nodos fijos debe ser: N_nodos_b + N_nodos_h - 1 (por la esquina compartida)
    # esperados = N_nodos_b + N_nodos_h - 1
    # print(f"Nodos restringidos encontrados: {len(NU)} | Esperados: {esperados}")
    # print(f"valor Nodos restringidos: {U}")

    # ==========================================
    # SOLVER (Partición y Resolución)
    # ==========================================
    # 1. Separar grados de libertad libres y prescritos
    dof_all = np.arange(nn)
    dof_free = np.setdiff1d(dof_all, NU)

    # 2. Partición de la matriz S y el vector R
    S1 = S[np.ix_(dof_free, dof_free)]
    R1 = R[dof_free].copy()

    # 3. Transferir el efecto de las temperaturas conocidas al vector de cargas
    R1 -= S[np.ix_(dof_free, NU)] @ U

    # 4. Resolver el sistema reducido
    T1 = np.linalg.solve(S1, R1)

    # 5. Ensamblar el vector de temperaturas global final
    T = np.zeros(nn)
    T[NU] = U
    T[dof_free] = T1
    return T
