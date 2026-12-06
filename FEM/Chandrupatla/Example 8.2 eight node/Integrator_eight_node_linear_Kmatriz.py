import numpy as np

nen = 8
cc = np.sqrt(3/5)
w1 = 0.888889
w2 = 0.555556

xip = np.array([
    # Esquinas (4 puntos: +-cc, +-cc)
    [-cc, -cc, w2, w2],
    [ cc, -cc, w2, w2],
    [ cc,  cc, w2, w2],
    [-cc,  cc, w2, w2],

    # Medios de los bordes (4 puntos: combinaciones de 0 y +-cc)
    [  0, -cc, w1, w2],
    [ cc,   0, w2, w1],
    [  0,  cc, w1, w2],
    [-cc,   0, w2, w1],

    # Centro (1 punto: 0, 0)
    [  0,   0, w1, w1]
])

def Generador_K_F_eight(S, R, Matriz_conectividad, Cooords_nodos, Tc, Q, ne):


    for k in range(ne):
        se = np.zeros((nen,nen))
        re = np.zeros(nen)

        # extraigo posiciones de los nodos del elemento
        p1, p2, p3, p4, p5, p6, p7, p8 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3, p4, p5, p6, p7, p8], dtype=int)
        xe = np.array([Cooords_nodos[int(p1),0], Cooords_nodos[int(p2),0], Cooords_nodos[int(p3),0], Cooords_nodos[int(p4),0], Cooords_nodos[int(p5),0], Cooords_nodos[int(p6),0], Cooords_nodos[int(p7),0], Cooords_nodos[int(p8),0]])
        ye = np.array([Cooords_nodos[int(p1),1], Cooords_nodos[int(p2),1], Cooords_nodos[int(p3),1], Cooords_nodos[int(p4),1], Cooords_nodos[int(p5),1], Cooords_nodos[int(p6),1], Cooords_nodos[int(p7),1], Cooords_nodos[int(p8),1]])
        # print(xe, ye)

        for IP in range(xip.shape[0]):
            psi = xip[IP, 0]; eta = xip[IP, 1]

            # FUNCIONES DE FORMA Y DERIVADAS
            # Nodos de esquina
            N1 = -0.25 * (1 - psi) * (1 - eta) * (1 + psi + eta)
            dN1_dpsi = 0.25 * (1 - eta) * (2 * psi + eta)
            dN1_deta = 0.25 * (1 - psi) * (psi + 2 * eta)

            N2 = -0.25 * (1 + psi) * (1 - eta) * (1 - psi + eta)
            dN2_dpsi = 0.25 * (1 - eta) * (2 * psi - eta)
            dN2_deta = -0.25 * (1 + psi) * (psi - 2 * eta)

            N3 = -0.25 * (1 + psi) * (1 + eta) * (1 - psi - eta)
            dN3_dpsi = 0.25 * (1 + eta) * (2 * psi + eta)
            dN3_deta = 0.25 * (1 + psi) * (psi + 2 * eta)

            N4 = -0.25 * (1 - psi) * (1 + eta) * (1 + psi - eta)
            dN4_dpsi = 0.25 * (1 + eta) * (2 * psi - eta)
            dN4_deta = -0.25 * (1 - psi) * (psi - 2 * eta)

            # Nodos intermedios
            N5 = 0.5 * (1 - psi**2) * (1 - eta)
            dN5_dpsi = -psi * (1 - eta)
            dN5_deta = -0.5 * (1 - psi**2)

            N6 = 0.5 * (1 + psi) * (1 - eta**2)
            dN6_dpsi = 0.5 * (1 - eta**2)
            dN6_deta = -eta * (1 + psi)

            N7 = 0.5 * (1 - psi**2) * (1 + eta)
            dN7_dpsi = -psi * (1 + eta)
            dN7_deta = 0.5 * (1 - psi**2)

            N8 = 0.5 * (1 - psi) * (1 - eta**2)
            dN8_dpsi = -0.5 * (1 - eta**2)
            dN8_deta = -eta * (1 - psi)

            N = np.array([N1, N2, N3, N4, N5, N6, N7, N8])

            dN_dpsi = np.array([dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi, dN5_dpsi, dN6_dpsi, dN7_dpsi, dN8_dpsi])
            dN_deta = np.array([dN1_deta, dN2_deta, dN3_deta, dN4_deta, dN5_deta, dN6_deta, dN7_deta, dN8_deta])
            dx_dpsi = dN_dpsi@xe; dy_dpsi = dN_dpsi@ye
            dx_deta = dN_deta@xe; dy_deta = dN_deta@ye

            J = np.array([[dx_dpsi, dy_dpsi],
                        [dx_deta, dy_deta]])
            
            Jinv = np.linalg.inv(J)

            detJ = np.linalg.det(J)

            G = np.array([[dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi, dN5_dpsi, dN6_dpsi, dN7_dpsi, dN8_dpsi],
                        [dN1_deta, dN2_deta, dN3_deta, dN4_deta, dN5_deta, dN6_deta, dN7_deta, dN8_deta ]])
            B = Jinv@G

            weight = xip[IP, 2] * xip[IP, 3]
            domega = detJ * weight
            se += Tc * (B.T @ B) * domega

            Q_gp = N @ Q[dof] 
            re += N * Q_gp* domega

        # Guardado en matriz S
        
        # S[np.ix_(dof, dof)] += se
        S[np.ix_(dof, dof)] += se
        R[dof] += re


def Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y):

    integral_error_H1_semi_sq = 0.0
    integral_error_L2_sq = 0.0

    for k in range(ne):
        
        # extraigo posiciones de los nodos del elemento
        p1, p2, p3, p4, p5, p6, p7, p8 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3, p4, p5, p6, p7, p8], dtype=int)
        xe = np.array([Cooords_nodos[int(p1),0], Cooords_nodos[int(p2),0], Cooords_nodos[int(p3),0], Cooords_nodos[int(p4),0], Cooords_nodos[int(p5),0], Cooords_nodos[int(p6),0], Cooords_nodos[int(p7),0], Cooords_nodos[int(p8),0]])
        ye = np.array([Cooords_nodos[int(p1),1], Cooords_nodos[int(p2),1], Cooords_nodos[int(p3),1], Cooords_nodos[int(p4),1], Cooords_nodos[int(p5),1], Cooords_nodos[int(p6),1], Cooords_nodos[int(p7),1], Cooords_nodos[int(p8),1]])
        Te = T[dof]
        # print(xe, ye)

        for IP in range(xip.shape[0]):
            psi = xip[IP, 0]; eta = xip[IP, 1]

            # FUNCIONES DE FORMA Y DERIVADAS
            # Nodos de esquina
            N1 = -0.25 * (1 - psi) * (1 - eta) * (1 + psi + eta)
            dN1_dpsi = 0.25 * (1 - eta) * (2 * psi + eta)
            dN1_deta = 0.25 * (1 - psi) * (psi + 2 * eta)

            N2 = -0.25 * (1 + psi) * (1 - eta) * (1 - psi + eta)
            dN2_dpsi = 0.25 * (1 - eta) * (2 * psi - eta)
            dN2_deta = -0.25 * (1 + psi) * (psi - 2 * eta)

            N3 = -0.25 * (1 + psi) * (1 + eta) * (1 - psi - eta)
            dN3_dpsi = 0.25 * (1 + eta) * (2 * psi + eta)
            dN3_deta = 0.25 * (1 + psi) * (psi + 2 * eta)

            N4 = -0.25 * (1 - psi) * (1 + eta) * (1 + psi - eta)
            dN4_dpsi = 0.25 * (1 + eta) * (2 * psi - eta)
            dN4_deta = -0.25 * (1 - psi) * (psi - 2 * eta)

            # Nodos intermedios
            N5 = 0.5 * (1 - psi**2) * (1 - eta)
            dN5_dpsi = -psi * (1 - eta)
            dN5_deta = -0.5 * (1 - psi**2)

            N6 = 0.5 * (1 + psi) * (1 - eta**2)
            dN6_dpsi = 0.5 * (1 - eta**2)
            dN6_deta = -eta * (1 + psi)

            N7 = 0.5 * (1 - psi**2) * (1 + eta)
            dN7_dpsi = -psi * (1 + eta)
            dN7_deta = 0.5 * (1 - psi**2)

            N8 = 0.5 * (1 - psi) * (1 - eta**2)
            dN8_dpsi = -0.5 * (1 - eta**2)
            dN8_deta = -eta * (1 - psi)

            N = np.array([N1, N2, N3, N4, N5, N6, N7, N8])

            dN_dpsi = np.array([dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi, dN5_dpsi, dN6_dpsi, dN7_dpsi, dN8_dpsi])
            dN_deta = np.array([dN1_deta, dN2_deta, dN3_deta, dN4_deta, dN5_deta, dN6_deta, dN7_deta, dN8_deta])
            dx_dpsi = dN_dpsi@xe; dy_dpsi = dN_dpsi@ye
            dx_deta = dN_deta@xe; dy_deta = dN_deta@ye

            J = np.array([[dx_dpsi, dy_dpsi],
                        [dx_deta, dy_deta]])
            
            Jinv = np.linalg.inv(J)

            detJ = np.linalg.det(J)

            G = np.array([[dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi, dN5_dpsi, dN6_dpsi, dN7_dpsi, dN8_dpsi],
                        [dN1_deta, dN2_deta, dN3_deta, dN4_deta, dN5_deta, dN6_deta, dN7_deta, dN8_deta ]])
            B = Jinv@G

            # Coordenadas del punto de integración en el espacio físico
            x_gp = N @ xe
            y_gp = N @ ye
            dOmega = detJ * xip[IP, 2] * xip[IP, 3]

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
        