import numpy as np
from Example_8_2_four_node.Funciones_forma import Funcion_forma

nen = 4
# cc = 1/np.sqrt(3)

# xip = np.array([
#     [-cc, -cc],
#     [ cc, -cc],
#     [ cc,  cc],
#     [-cc,  cc]
# ])

def Generador_K_F_four(S, R, Matriz_conectividad, Cooords_nodos, Tc, df_xx, df_yy, ne):
    xip_coords, pesos = np.polynomial.legendre.leggauss(2)
    for k in range(ne):
        se = np.zeros((nen,nen))
        re = np.zeros(nen)

        # extraigo posiciones de los nodos del elemento
        p1, p2, p3, p4 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3, p4], dtype=int)
        xe = np.array([Cooords_nodos[int(p),0] for p in dof])
        ye = np.array([Cooords_nodos[int(p),1] for p in dof])
        # print(xe,ye)

        for IPX in range(xip_coords.shape[0]):
            for IPY in range(xip_coords.shape[0]):
                psi = xip_coords[IPX]; eta = xip_coords[IPY]

                J, N, _, _, G = Funcion_forma(psi, eta, xe, ye)
                
                Jinv = np.linalg.inv(J)

                detJ = np.linalg.det(J)

                B = Jinv@G

                se += Tc * (B.T @ B) * detJ * pesos[IPX] * pesos[IPY]

                x_gp = N @ xe
                y_gp = N @ ye
                # Q_gp = N @ Q[dof]
                Q_gp = -(df_xx(x_gp, y_gp) + df_yy(x_gp, y_gp))
                re += N * Q_gp * detJ * pesos[IPX] * pesos[IPY]

        # Guardado en matriz S
        
        # S[np.ix_(dof, dof)] += se
        S[np.ix_(dof, dof)] += se
        R[dof] += re


def Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y):
    xip_coords, pesos = np.polynomial.legendre.leggauss(2)
    print(xip_coords)
    integral_error_H1_semi_sq = 0.0
    integral_error_L2_sq = 0.0

    for k in range(ne):

        # extraigo posiciones de los nodos del elemento
        p1, p2, p3, p4 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3, p4], dtype=int)
        xe = np.array([Cooords_nodos[int(p),0] for p in dof])
        ye = np.array([Cooords_nodos[int(p),1] for p in dof])
        Te = T[dof]
        # print(xe, ye)

        for IPX in range(xip_coords.shape[0]):
            for IPY in range(xip_coords.shape[0]):
                psi = xip_coords[IPX]; eta = xip_coords[IPY]

                J, N, _, _, G = Funcion_forma(psi, eta, xe, ye)

                Jinv = np.linalg.inv(J)
                detJ = np.linalg.det(J) 

                B = Jinv @ G

                # Coordenadas del punto de integración en el espacio físico
                x_gp = N @ xe
                y_gp = N @ ye
                # print(x_gp)
                dOmega = detJ * pesos[IPX] * pesos[IPY]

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