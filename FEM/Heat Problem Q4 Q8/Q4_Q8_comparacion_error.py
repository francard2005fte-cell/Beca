from Example_8_2_eight_node.Tester_Q8 import Q8
from Example_8_2_four_node.Tester_Q4 import Q4
import numpy as np
import matplotlib.pyplot as plt

# CONDICONES DEL PROBLEMA   --------------------------------------------------------------------------------
altura = 1
base = 1
# N_nodos_b = 50
# N_nodos_h = 50

N_test = 5
Elements_Q8 = np.array([1, 2, 4, 6, 8, 11, 14, 18, 32, 40], dtype=int)
# Elements_Q8 = np.array([1, 2], dtype=int)
lc = base / Elements_Q8.astype(float)
N_test_Q8      = len(Elements_Q8)

Tc = 1  # k
Tinf = 0  # T infinito
h = -0.0
qout = -0.0

# FINCIONES DE PRUEBA SOLUCION MANUFACTURADA ---------------------------------------------------------------
# def f(x,y):
#     return x**2 * y + y**2 * x
# def df_y(x,y):
#     return 2*y*x + x**2
# def df_x(x,y):
#     return 2*x*y + y**2
# def df_xx(x,y):
#     return 2*y
# def df_yy(x,y):
#     return 2*x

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
#     return x**3 + y**3
# def df_y(x,y):
#     return 3 * y**2
# def df_x(x,y):
#     return 3 * x**2
# def df_xx(x,y):
#     return 6*x
# def df_yy(x,y):
#     return 6*y

def f(x,y):
    return np.sin(np.pi*x) * np.cos(np.pi*y)
def df_y(x,y):
    return np.sin(np.pi*x) * (-np.pi*np.sin(np.pi*y))
def df_x(x,y):
    return np.cos(np.pi*y) * (np.pi*np.cos(np.pi*x))
def df_xx(x,y):
    return np.cos(np.pi*y) * (-np.pi**2*np.sin(np.pi*x))
def df_yy(x,y):
    return np.sin(np.pi*x) * (-np.pi**2*np.cos(np.pi*y))

# def f(x,y):    return np.sin(np.pi*x + 0.5) * np.cos(np.pi*y + 0.5)
# def df_x(x,y): return np.pi*np.cos(np.pi*x + 0.5) * np.cos(np.pi*y + 0.5)
# def df_y(x,y): return -np.pi*np.sin(np.pi*x + 0.5) * np.sin(np.pi*y + 0.5)
# def df_xx(x,y): return -np.pi**2 * f(x,y)
# def df_yy(x,y): return -np.pi**2 * f(x,y)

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

# def f(x,y):
#     return x*y
# def df_y(x,y):
#     return x
# def df_x(x,y):
#     return y
# def df_xx(x,y):
#     return 0
# def df_yy(x,y):
#     return 0


# EJECUCIÓN DE SOLVERS ---------------------------------------------------------
err_q4 = Q4(N_test, lc, base, altura, f, df_x, df_y, df_xx, df_yy, h, Tc, Tinf)
err_q8 = Q8(N_test, lc, base, altura, f, df_x, df_y, df_xx, df_yy, h, Tc, Tinf)



# EXTRACCIÓN DE DATOS ---------------------------------------------------------
inv_h_q4, l2_q4, h1_q4 = err_q4[2, :], err_q4[0, :], err_q4[1, :]
inv_h_q8, l2_q8, h1_q8 = err_q8[2, :], err_q8[0, :], err_q8[1, :]

# Ajuste por mínimos cuadrados de las pendientes numéricas
p_l2_q4 = np.polyfit(np.log10(inv_h_q4), np.log10(l2_q4), 1)[0]
p_h1_q4 = np.polyfit(np.log10(inv_h_q4), np.log10(h1_q4), 1)[0]

p_l2_q8 = np.polyfit(np.log10(inv_h_q8), np.log10(l2_q8), 1)[0]
p_h1_q8 = np.polyfit(np.log10(inv_h_q8), np.log10(h1_q8), 1)[0]

# GRAFICACIÓN COMPARATIVA ------------------------------------------------------
plt.rcParams.update({
    "font.size": 10,
    "mathtext.fontset": "cm"
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8), dpi=100)

# --- 1. Subplot Norma L2 ---
ax1.loglog(inv_h_q4, l2_q4, 'o-', color='#1f77b4', linewidth=1.8, markersize=5,
           label=f'$Q_4$ ($m = {p_l2_q4:.2f}$)')
ax1.loglog(inv_h_q8, l2_q8, 's-', color='#d62728', linewidth=1.8, markersize=5,
           label=f'$Q_8$ ($m = {p_l2_q8:.2f}$)')

# Pendientes teóricas de referencia O(h^2) y O(h^3)
ref_l2_q4 = l2_q4[-1] * (inv_h_q4 / inv_h_q4[-1])**(-2.0)
ref_l2_q8 = l2_q8[-1] * (inv_h_q8 / inv_h_q8[-1])**(-3.0)
ax1.loglog(inv_h_q4, ref_l2_q4, '--', color='#666666', linewidth=1.0, label=r'Teórico $O(h^2)$')
ax1.loglog(inv_h_q8, ref_l2_q8, ':', color='#333333', linewidth=1.2, label=r'Teórico $O(h^3)$')

ax1.set_title(r"Convergencia en Norma $L^2$")
ax1.set_xlabel(r"$1/h$")
ax1.set_ylabel(r"$\|u - u_h\|_{L^2}$")
ax1.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax1.legend(frameon=True)

# --- 2. Subplot Norma H1 ---
ax2.loglog(inv_h_q4, h1_q4, 'o-', color='#1f77b4', linewidth=1.8, markersize=5,
           label=f'$Q_4$ ($m = {p_h1_q4:.2f}$)')
ax2.loglog(inv_h_q8, h1_q8, 's-', color='#d62728', linewidth=1.8, markersize=5,
           label=f'$Q_8$ ($m = {p_h1_q8:.2f}$)')

# Pendientes teóricas de referencia O(h) y O(h^2)
ref_h1_q4 = h1_q4[-1] * (inv_h_q4 / inv_h_q4[-1])**(-1.0)
ref_h1_q8 = h1_q8[-1] * (inv_h_q8 / inv_h_q8[-1])**(-2.0)
ax2.loglog(inv_h_q4, ref_h1_q4, '--', color='#666666', linewidth=1.0, label=r'Teórico $O(h)$')
ax2.loglog(inv_h_q8, ref_h1_q8, ':', color='#333333', linewidth=1.2, label=r'Teórico $O(h^2)$')

ax2.set_title(r"Convergencia en Norma $H^1$")
ax2.set_xlabel(r"$1/h$")
ax2.set_ylabel(r"$\|u - u_h\|_{H^1}$")
ax2.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax2.legend(frameon=True)

plt.tight_layout()
plt.savefig("convergencia_comparativa_Q4_Q8.png", dpi=300, bbox_inches="tight")
plt.show()