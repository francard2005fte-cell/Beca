import numpy as np
def Funcion_forma(psi, eta, xe, ye):
    # Funciones de forma y sus derivadas transformadas
    zeta = 1 - psi - eta
    N1 = psi*(2*psi - 1) ; dN1_dpsi = 4*psi - 1 ; dN1_deta = 0
    N2 = eta*(2*eta - 1) ; dN2_dpsi = 0 ; dN2_deta = 4*eta - 1
    N3 = zeta*(2*zeta - 1) ; dN3_dpsi = 1 - 4*zeta ; dN3_deta = 1 - 4*zeta
    N4 = 4*psi*eta ; dN4_dpsi = 4*eta ; dN4_deta = 4*psi
    N5 = 4*eta*zeta ; dN5_dpsi = -4*eta ; dN5_deta = 4*(zeta - eta)
    N6 = 4*psi*zeta ; dN6_dpsi = 4*(zeta - psi) ; dN6_deta = -4*psi

    N = np.array([N1, N2, N3, N4, N5, N6])

    dN_dpsi = np.array([dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi, dN5_dpsi, dN6_dpsi])
    dN_deta = np.array([dN1_deta, dN2_deta, dN3_deta, dN4_deta, dN5_deta, dN6_deta])
    dx_dpsi = dN_dpsi@xe; dy_dpsi = dN_dpsi@ye
    dx_deta = dN_deta@xe; dy_deta = dN_deta@ye

    J = np.array([[dx_dpsi, dy_dpsi],
                [dx_deta, dy_deta]])
    
    Jinv = np.linalg.inv(J)

    G = np.array([dN_dpsi, dN_deta])
    B = Jinv@G

    detJ = np.abs(np.linalg.det(J))

    return detJ, N, B