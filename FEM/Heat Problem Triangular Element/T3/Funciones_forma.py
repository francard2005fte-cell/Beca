import numpy as np
def Funcion_forma(psi, eta, xe, ye):
    # Funciones de forma y sus derivadas transformadas
    N1 = psi ; dN1_dpsi = 1 ; dN1_deta = 0
    N2 = eta ; dN2_dpsi = 0 ; dN2_deta = 1
    N3 = 1-psi-eta ; dN3_dpsi = -1 ; dN3_deta = -1

    N = np.array([N1, N2, N3])

    dN_dpsi = np.array([dN1_dpsi, dN2_dpsi, dN3_dpsi])
    dN_deta = np.array([dN1_deta, dN2_deta, dN3_deta])
    dx_dpsi = dN_dpsi@xe; dy_dpsi = dN_dpsi@ye
    dx_deta = dN_deta@xe; dy_deta = dN_deta@ye

    J = np.array([[dx_dpsi, dy_dpsi],
                [dx_deta, dy_deta]])
    
    G = np.array([dN_dpsi, dN_deta])

    Jinv = np.linalg.inv(J)
    
    detJ = np.abs(np.linalg.det(J))

    B = Jinv@G
    
    return detJ, N, B