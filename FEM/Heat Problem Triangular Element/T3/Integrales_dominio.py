import numpy as np
from Funciones_forma import Funcion_forma

gauss_one_point = np.array([(1/3, 1/3, 1/2)])

d, e = 2/3, 1/6
# d, c = 1/2, 1/2
w1 = 1/6
gauss_three_points = np.array([(e, e, w1), (e, d, w1), (d, e, w1)], dtype=float)


a, b, c = 0.659027622374092, 0.231933368553031, 0.109039009072877
w = 1/12
gauss_six_points = np.array([(a, b, w), (b, a, w), (a, c, w), (c, a, w), (b, c, w), (c, b, w)])




def Generador_K_F_four(S, R, Matriz_conectividad, Cooords_nodos, k, df_xx, df_yy, ne):
    for j in range(ne):
        
        p1, p2, p3 = Matriz_conectividad[j,:]
        dof = np.array([p1, p2, p3], dtype=int)
        xe = np.array([Cooords_nodos[int(p),0] for p in dof])
        ye = np.array([Cooords_nodos[int(p),1] for p in dof])

        Se = np.zeros((3, 3)); Re = np.zeros(3)
        for psi, eta, weight in gauss_one_point:
            detJ, N, B = Funcion_forma(psi, eta, xe, ye)
            
            x_gp = N @ xe
            y_gp = N @ ye
            Q_gp = -k*(df_xx(x_gp, y_gp) + df_yy(x_gp, y_gp))

            Re += N * Q_gp * detJ * weight
            Se += k * (B.T @ B) * detJ * weight

        R[dof] += Re
        S[np.ix_(dof, dof)] += Se

# gp = 1/3
# weight = 1/2

# def Generador_K_F_four(S, R, Matriz_conectividad, Cooords_nodos, k, df_xx, df_yy, ne):
#     for j in range(ne):
        
#         p1, p2, p3 = Matriz_conectividad[j,:]
#         dof = np.array([p1, p2, p3], dtype=int)
#         xe = np.array([Cooords_nodos[int(p),0] for p in dof])
#         ye = np.array([Cooords_nodos[int(p),1] for p in dof])

#         detJ, N, B = Funcion_forma(gp, gp, xe, ye)
        
#         x_gp = N @ xe
#         y_gp = N @ ye
#         Q_gp = -k*(df_xx(x_gp, y_gp) + df_yy(x_gp, y_gp))

#         R[dof] += N * Q_gp * detJ * weight
#         S[np.ix_(dof, dof)] += k * (B.T @ B) * detJ * weight



def Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y):
    integral_error_H1_semi_sq = 0.0
    integral_error_L2_sq = 0.0
    L_inf = 0.0

    for k in range(ne):

        # extraigo posiciones de los nodos del elemento
        p1, p2, p3 = Matriz_conectividad[k,:]
        dof = np.array([p1, p2, p3], dtype=int)
        xe = np.array([Cooords_nodos[int(p),0] for p in dof])
        ye = np.array([Cooords_nodos[int(p),1] for p in dof])
        Te = T[dof]


        L_inf = max(L_inf, np.max(np.abs(Te - f(xe, ye))))

        for psi, eta, weight in gauss_six_points:

            detJ, N, B = Funcion_forma(psi, eta, xe, ye)

            # Coordenadas del punto de integración en el espacio físico
            x_gp = N @ xe
            y_gp = N @ ye
            dOmega = detJ * weight

            # L2
            T_e = N @ Te
            T_exact = f(x_gp, y_gp)
            integral_error_L2_sq += (T_exact - T_e)**2 * dOmega

            # H1 semi-norm
            gradT = B @ Te
            gradT_exact = np.array([df_x(x_gp, y_gp), df_y(x_gp, y_gp)])

            #L inf
            L_inf = max(L_inf, np.max(np.abs(T_e - f(x_gp, y_gp))))

            error_grad = gradT - gradT_exact
            integral_error_H1_semi_sq += np.dot(error_grad, error_grad) * dOmega


    error_L2 = np.sqrt(integral_error_L2_sq)
    error_H1 = np.sqrt(integral_error_L2_sq + integral_error_H1_semi_sq)

    return error_L2, error_H1, L_inf