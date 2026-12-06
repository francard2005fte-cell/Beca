import numpy as np
def Funcion_forma(psi, eta, xe, ye):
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

    G = np.array([dN_dpsi, dN_deta])
    # Jinv = np.linalg.inv(J)

    # detJ = np.linalg.det(J)

    ds_eta = np.sqrt(dx_deta**2 + dy_deta**2)
    ds_psi = np.sqrt(dx_dpsi**2 + dy_dpsi**2)

    return J, N, ds_eta, ds_psi, G