import numpy as np
def Generador_K_F_four(S, R, Matriz_conectividad, Cooords_nodos, Tc, Q, ne):

    nen = 4
    cc = 1/np.sqrt(3)

    xip = np.array([
        [-cc, -cc],
        [ cc, -cc],
        [ cc,  cc],
        [-cc,  cc]
    ])

    for k in range(ne):
        se = np.zeros((nen,nen))
        re = np.zeros(nen)

        # extraigo posiciones de los nodos del elemento
        p1, p2, p3, p4 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3, p4], dtype=int)
        xe = np.array([Cooords_nodos[int(p1),0], Cooords_nodos[int(p2),0], Cooords_nodos[int(p3),0], Cooords_nodos[int(p4),0]])
        ye = np.array([Cooords_nodos[int(p1),1], Cooords_nodos[int(p2),1], Cooords_nodos[int(p3),1], Cooords_nodos[int(p4),1]])
        # print(xe, ye)

        for IP in range(4):
            psi = xip[IP, 0]; eta = xip[IP, 1]

            # Funciones de forma y sus derivadas transformadas
            N1 = 0.25*(1-psi)*(1-eta); dN1_dpsi = -0.25*(1-eta); dN1_deta = -0.25*(1-psi)
            N2 = 0.25*(1+psi)*(1-eta); dN2_dpsi = 0.25*(1-eta); dN2_deta = -0.25*(1+psi)
            N3 = 0.25*(1+psi)*(1+eta); dN3_dpsi = 0.25*(1+eta); dN3_deta = 0.25*(1+psi)
            N4 = 0.25*(1-psi)*(1+eta); dN4_dpsi = -0.25*(1+eta); dN4_deta = 0.25*(1-psi)

            N = np.array([N1, N2, N3, N4])

            dN_dpsi = np.array([dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi ])
            dN_deta = np.array([dN1_deta, dN2_deta, dN3_deta, dN4_deta ])
            dx_dpsi = dN_dpsi@xe; dy_dpsi = dN_dpsi@ye
            dx_deta = dN_deta@xe; dy_deta = dN_deta@ye

            J = np.array([[dx_dpsi, dy_dpsi],
                        [dx_deta, dy_deta]])
            
            Jinv = np.linalg.inv(J)

            detJ = np.linalg.det(J)

            G = np.array([[dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi],
                        [dN1_deta, dN2_deta, dN3_deta, dN4_deta ]])
            B = Jinv@G

            se += Tc * (B.T @ B) * detJ

            re += Q[dof] * N * detJ

        # Guardado en matriz S
        
        # S[np.ix_(dof, dof)] += se
        S[np.ix_(dof, dof)] += se
        R[dof] += re