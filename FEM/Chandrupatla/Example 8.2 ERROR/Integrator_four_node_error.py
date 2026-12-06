import numpy as np
def Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y):

    cc = 1/np.sqrt(3)

    xip = np.array([
        [-cc, -cc],
        [ cc, -cc],
        [ cc,  cc],
        [-cc,  cc]
    ])

    integral_error_H1_semi_sq = 0.0
    integral_error_L2_sq = 0.0

    for k in range(ne):

        # extraigo posiciones de los nodos del elemento
        p1, p2, p3, p4 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3, p4], dtype=int)
        xe = np.array([Cooords_nodos[int(p1),0], Cooords_nodos[int(p2),0], Cooords_nodos[int(p3),0], Cooords_nodos[int(p4),0]])
        ye = np.array([Cooords_nodos[int(p1),1], Cooords_nodos[int(p2),1], Cooords_nodos[int(p3),1], Cooords_nodos[int(p4),1]])
        Te = T[dof]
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

            G = np.array([dN_dpsi, dN_deta])
            B = Jinv @ G

            # Coordenadas del punto de integración en el espacio físico
            x_gp = N @ xe
            y_gp = N @ ye
            dOmega = detJ * 1.0

            # L2
            T_e = N @ Te
            T_exact = f(x_gp, y_gp)
            integral_error_L2_sq += (T_exact - T_e)**2 * dOmega

            # H1 semi-norm
            gradT = B @ Te
            gradT_exact = np.array([df_x(x_gp, y_gp), df_y(x_gp, y_gp)])

            error_grad = gradT - gradT_exact
            integral_error_H1_semi_sq += np.dot(error_grad, error_grad) * dOmega
            

    error_L2 = np.sqrt(integral_error_L2_sq)
    # error_H1_semi = np.sqrt(integral_error_H1_semi_sq)
    error_H1 = np.sqrt(integral_error_L2_sq + integral_error_H1_semi_sq)

    return error_L2, error_H1
        