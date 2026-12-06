import numpy as np
from Mallador_rectangulo_four_node import mallador_rectangulo
from Integrator_four_node_linear_Kmatriz import Generador_K_F_four
# from Integrator_four_node_linear_Kmatriz import Generador_K_F_eight
from Integrator_four_node_error import Error_L2_H1
from BConditions import Contorno
import matplotlib.pyplot as plt

# CONDICONES DEL PROBLEMA   --------------------------------------------------------------------------------
altura = 1
base = 1
# N_nodos_b = 50
# N_nodos_h = 50

N_test = 10
Nodos_test = np.linspace(10,100, N_test, dtype=int)

Tc = 1  # k
Tinf = 0  # T infinito
h = -0.0
qout = -0.0

# FINCIONES DE PRUEBA SOLUCION MANUFACTURADA ---------------------------------------------------------------
def f(x,y):
    return x**2 * y + y**2 * x
def df_y(x,y):
    return 2*y*x + x**2
def df_x(x,y):
    return 2*x*y + y**2
def df_xx(x,y):
    return 2*y
def df_yy(x,y):
    return 2*x

# def f(x,y):
#     return x * np.exp(y)
# def df_y(x,y):
#     return x * np.exp(y)
# def df_x(x,y):
#     return np.exp(y)
# def df_xx(x,y):
#     return 0
# def df_yy(x,y):
#     return x * np.exp(y)


# def f(x,y):
#     return np.sin(np.pi*x) * np.cos(np.pi*y)
# def df_y(x,y):
#     return np.sin(np.pi*x) * (-np.pi*np.sin(np.pi*y))
# def df_x(x,y):
#     return np.cos(np.pi*y) * (np.pi*np.cos(np.pi*x))
# def df_xx(x,y):
#     return np.cos(np.pi*y) * (-np.pi**2*np.sin(np.pi*x))
# def df_yy(x,y):
#     return np.sin(np.pi*x) * (-np.pi**2*np.cos(np.pi*y))

# def f(x,y):
#     return x**2 + y**2
# def df_y(x,y):
#     return 2*y
# def df_x(x,y):
#     return 2*x
# def df_xx(x,y):
#     return 2
# def df_yy(x,y):
#     return 2


# Testeo Funcion
Error = np.zeros((3, N_test))
for i, N_nodos in enumerate(Nodos_test):
    print(f" Numero de nodos por eje = {N_nodos}")
    # Numero de nodos y de elementos
    nn = int(N_nodos**2)
    ne = int((N_nodos-1)**2)

    x, y = np.meshgrid(np.linspace(0, base, int(N_nodos)), np.linspace(0, altura, int(N_nodos)))
    X = df_xx(x, y)
    Y = df_yy(x, y)
    Q = (-(X + Y)).flatten() 
    # print(f"lenQ = {Q.size}")
    # Q = np.zeros(nn) -4
    # print(f"lenQ = {Q.size}")
    # print(Q)


    # MALLA , MATRIZ DE RIGIDEZ Y VECTOR DE FUERZAS ---------------------------------------------------------------------------------------
    Cooords_nodos, Matriz_conectividad = mallador_rectangulo(base, altura, int(N_nodos), int(N_nodos))

    
    S = np.zeros((nn, nn))
    R = np.zeros(nn)

    Generador_K_F_four(S, R, Matriz_conectividad, Cooords_nodos, Tc, Q, ne)


    # CONDICIONES DE CONTORNO ----------------------------------------------------------------------------------

    # Condiciones de Contorno
    Ndivx = N_nodos - 1
    Ndivy = N_nodos - 1

    T = Contorno(Ndivx, Ndivy, base, altura, Matriz_conectividad, S, R, h, Tinf, df_x, df_y, Cooords_nodos, f, nn)
    print("Temperaturas calculadas con éxito.")

    # ==========================================
    # VERIFICACIÓN DE ERROR FRENTE A LA SOLUCIÓN EXACTA
    # ==========================================

    Error_L2, Error_H1 = Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y)
    print(f"Error L2 = {Error_L2}, Error H1 = {Error_H1}")
    h = altura/N_nodos
    # print(T)
    T_analitica = f(Cooords_nodos[:, 0], Cooords_nodos[:, 1]).reshape(1,nn)
    # print(T_analitica)
    Error[0, i] = Error_L2
    Error[1, i] = Error_H1
    Error[2, i] = 1/h


# GRAFICO ----------------------------------------------------------------

inv_h = Error[2, :]
err_l2 = Error[0, :]
err_h1 = Error[1, :]

# Ajuste por mínimos cuadrados para pendientes
p_l2 = np.polyfit(np.log10(inv_h), np.log10(err_l2), 1)[0]
p_h1 = np.polyfit(np.log10(inv_h), np.log10(err_h1), 1)[0]

# Estilo tipográfico compacto
plt.rcParams.update({
    "font.size": 10,
    "mathtext.fontset": "cm"
})

# figsize=(9.5, 4.2) y dpi=100 entra cómodo en cualquier resolución
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.2), dpi=100)

# 1. Subplot L2
ax1.loglog(inv_h, err_l2, 'o-', color='#1f77b4', linewidth=1.8, markersize=5, 
           label=f'FEM $Q_4$ ($m = {p_l2:.2f}$)')
ref_l2 = err_l2[0] * (inv_h / inv_h[0])**(-2.0)
ax1.loglog(inv_h, ref_l2, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^2)$')

ax1.set_title(r"Convergencia en Norma $L^2$")
ax1.set_xlabel(r"$1/h$")
ax1.set_ylabel(r"$\|u - u_h\|_{L^2}$")
ax1.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax1.legend(frameon=True)

# 2. Subplot H1
ax2.loglog(inv_h, err_h1, 's-', color='#d62728', linewidth=1.8, markersize=5, 
           label=f'FEM $Q_4$ ($m = {p_h1:.2f}$)')
ref_h1 = err_h1[0] * (inv_h / inv_h[0])**(-1.0)
ax2.loglog(inv_h, ref_h1, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h)$')

ax2.set_title(r"Convergencia en Norma $H^1$")
ax2.set_xlabel(r"$1/h$")
ax2.set_ylabel(r"$\|u - u_h\|_{H^1}$")
ax2.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax2.legend(frameon=True)

plt.tight_layout()

# Si quieres guardarlo en alta resolución para informes, el dpi se define acá sin afectar la pantalla:
# plt.savefig("convergencia.png", dpi=300, bbox_inches="tight")

plt.show()