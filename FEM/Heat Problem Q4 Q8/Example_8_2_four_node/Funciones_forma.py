import numpy as np
def Funcion_forma(psi, eta, xe, ye):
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
    
    # Jinv = np.linalg.inv(J)

    # detJ = np.linalg.det(J)
    G = np.array([dN_dpsi, dN_deta])

    ds_eta = np.sqrt(dx_deta**2 + dy_deta**2)
    ds_psi = np.sqrt(dx_dpsi**2 + dy_dpsi**2)

    return J, N, ds_eta, ds_psi, G