import numpy as np
from mallador_rectangulo_four_node_GMSH import malla
from Integrales_dominio import Generador_K_F_four, Error_L2_H1
from Integrales_contorno import _neumann, _dirichlet, resolver_activos
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import matplotlib.tri as mtri


def T6():
    k = 1  # k
    Tinf = 0  # T infinito
    h = -0.0
    altura = 10
    base = 5
    

    c = 100/np.sinh(np.pi)
    a = 0.1*np.pi
    def f(x,y):    return c*np.sin(a*x)*np.sinh(a*y)
    def df_x(x,y): return c*a*np.cos(a*x)*np.sinh(a*y)
    def df_y(x,y): return c*a*np.sin(a*x)*np.cosh(a*y)
    def df_xx(x,y): return -a**2*c*np.sin(a*x)*np.sinh(a*y)
    def df_yy(x,y): return  a**2*c*np.sin(a*x)*np.sinh(a*y)
    def u(x,y): return 100*np.sin(0.1*np.pi*x)

    # def f(x,y): return np.sin(np.pi*x) * np.cos(np.pi*y)
    # def df_y(x,y): return np.sin(np.pi*x) * (-np.pi*np.sin(np.pi*y))
    # def df_x(x,y): return np.cos(np.pi*y) * (np.pi*np.cos(np.pi*x))
    # def df_xx(x,y): return np.cos(np.pi*y) * (-np.pi**2*np.sin(np.pi*x))
    # def df_yy(x,y): return np.sin(np.pi*x) * (-np.pi**2*np.cos(np.pi*y))

    
    Ns = [1,2, 4, 6, 8, 11, 14, 18, 32, 40]
    h_list, l2_list, h1_list, L_inf_list, L_inf_gauss_list = [], [], [], [], []
    degree = 2
    


    for i, N in enumerate(Ns):
        lc = base / N 
        # Testeo Funcion
        # MALLA , MATRIZ DE RIGIDEZ Y VECTOR DE FUERZAS ---------------------------------------------------------------------------------------
        Cooords_nodos, Matriz_conectividad, nodos_borde_inferior, nodos_borde_derecho, nodos_borde_superior, nodos_borde_izquierdo = malla(base, altura, lc, degree)

        nn = len(Cooords_nodos)
        ne = Matriz_conectividad.shape[0]
        print(f"Numero de nodos = {nn}, Numero de elementos = {ne}")

        print(f"lc pedido={lc:.3f}")

        S = np.zeros((nn, nn))
        R = np.zeros(nn)

        Generador_K_F_four(S, R, Matriz_conectividad, Cooords_nodos, k, df_xx, df_yy, ne)

        # Condiciones de dirichlet y Neumann
        T = np.zeros(nn)
        nodos_activos = np.unique(Matriz_conectividad)
        nodos_activos = _dirichlet(nodos_activos, nodos_borde_inferior, Cooords_nodos, lambda x, y: 0*x, T)
        nodos_activos = _dirichlet(nodos_activos, nodos_borde_superior, Cooords_nodos, lambda x, y: u(x, y), T)
        # nodos_activos = _dirichlet(nodos_activos, nodos_borde_derecho, Cooords_nodos, lambda x, y: 0*x, T)
        nodos_activos = _dirichlet(nodos_activos, nodos_borde_izquierdo, Cooords_nodos, lambda x, y: 0*x, T)

        # _neumann(nodos_borde_izquierdo, Cooords_nodos, lambda x, y: -df_x(x, y), R, k, h, Tinf, S)   # n = -x
        # _neumann(nodos_borde_superior, Cooords_nodos, lambda x, y: df_y(x, y), R, k, h, Tinf, S)    # n = +y
        _neumann(nodos_borde_derecho, Cooords_nodos, lambda x, y: 0*x, R, k, h, Tinf, S)    # n = +y
        # _neumann(nodos_borde_inferior, Cooords_nodos, lambda x, y: -df_y(x, y), R, k, h, Tinf, S)   # n = -y

        # Solver
        T = resolver_activos(S, R, nodos_activos, T)

        print("Temperaturas calculadas con éxito.")

        # ==========================================
        # VERIFICACIÓN DE ERROR FRENTE A LA SOLUCIÓN EXACTA
        # ==========================================

        Error_L2, Error_H1, L_inf_gauss = Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y)
        print(f"T6 Error L2 = {Error_L2}, Error H1 = {Error_H1}, error L-infty {Ns[i]}x{Ns[i]} = {L_inf_gauss}")


        h_real = np.sqrt(base * altura / ne)
        h_inv = 1/h_real

        # L_inf_list.append(L_inf)
        h_list.append(h_inv)
        l2_list.append(Error_L2)
        h1_list.append(Error_H1)

        x, y = Cooords_nodos[:,0], Cooords_nodos[:,1]
        L_inf = np.max(np.abs(T - f(x,y)))
        L_inf_gauss_list.append(L_inf_gauss)
        L_inf_list.append(L_inf)
        print(T.max(), np.abs(T - f(x, y)).max())


        # Gráficos de contorno y superficie para la última malla

        if i == len(Ns) - 1:
            tri = mtri.Triangulation(x, y, Matriz_conectividad[:, :3])   # solo vértices

            # Fig. 9: contornos
            fig, ax = plt.subplots(figsize=(8, 4))
            niveles = np.arange(0, 101, 10)
            cs = ax.tricontourf(tri, T, levels=niveles, cmap='jet')
            ax.clabel(ax.tricontour(tri, T, levels=niveles[1:-1], colors='k', linewidths=0.6))
            plt.colorbar(cs); ax.set_aspect('auto')
            plt.savefig("Grafico_T6_Contour.png", dpi=300, bbox_inches="tight")

            # Fig. 8: superficie
            ax3 = plt.figure().add_subplot(projection='3d')
            ax3.plot_trisurf(tri, T, cmap='jet')
            plt.savefig("Grafico_T6_Surface.png", dpi=300, bbox_inches="tight")
            plt.close()

    return l2_list, h1_list, h_list, L_inf_list, L_inf_gauss_list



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
#     return x**2 * y + y**2 * x
# def df_y(x,y):
#     return 2*y*x + x**2
# def df_x(x,y):
#     return 2*x*y + y**2
# def df_xx(x,y):
#     return 2*y
# def df_yy(x,y):
#     return 2*x




l2_list, h1_list, h_list, L_inf_list, L_inf_gauss_list = T6()

# GRAFICO ----------------------------------------------------------------

# Ajuste por mínimos cuadrados para pendientes
inv_h = np.array(h_list)
err_l2 = np.array(l2_list)
err_h1 = np.array(h1_list)
err_inf = np.array(L_inf_list)
err_inf_gauss = np.array(L_inf_gauss_list)
s = 2
p_l2 = np.polyfit(np.log10(inv_h[-s:]), np.log10(err_l2[-s:]), 1)[0]
p_h1 = np.polyfit(np.log10(inv_h[-s:]), np.log10(err_h1[-s:]), 1)[0]
p_inf = np.polyfit(np.log10(inv_h[-s:]), np.log10(err_inf[-s:]), 1)[0]
p_inf_gauss = np.polyfit(np.log10(inv_h[-s:]), np.log10(err_inf_gauss[-s:]), 1)[0]

# Estilo tipográfico compacto
plt.rcParams.update({
    "font.size": 10,
    "mathtext.fontset": "cm"
})

# figsize=(9.5, 4.2) y dpi=100 entra cómodo en cualquier resolución
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 4.2), dpi=100)
fig, (ax3, ax4) = plt.subplots(1, 2, figsize=(15, 4.2), dpi=100)

# 1. Subplot L2
ax1.loglog(inv_h, err_l2, 'o-', color='#1f77b4', linewidth=1.8, markersize=5, 
        label=f'FEM $T_6$ ($m = {p_l2:.2f}$)')
ref_l2 = err_l2[-1] * (inv_h / inv_h[-1])**(-3.0)
ax1.loglog(inv_h, ref_l2, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^3)$')

ax1.set_title(r"Convergencia en Norma $L^2$")
ax1.set_xlabel(r"$1/h$")
ax1.set_ylabel(r"$\|u - u_h\|_{L^2}$")
ax1.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax1.legend(frameon=True)

# 2. Subplot H1
ax2.loglog(inv_h, err_h1, 's-', color='#d62728', linewidth=1.8, markersize=5, 
        label=f'FEM $T_6$ ($m = {p_h1:.2f}$)')
ref_h1 = err_h1[-1] * (inv_h / inv_h[-1])**(-2.0)
ax2.loglog(inv_h, ref_h1, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^2)$')

ax2.set_title(r"Convergencia en Norma $H^1$")
ax2.set_xlabel(r"$1/h$")
ax2.set_ylabel(r"$\|u - u_h\|_{H^1}$")
ax2.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax2.legend(frameon=True)

# Sublot Linf
ax3.loglog(inv_h, err_inf, 'o-', color='#1f77b4', linewidth=1.8, markersize=5, 
        label=f'FEM $T_6$ ($m = {p_inf:.2f}$)')
ref_linf = err_inf[-1] * (inv_h / inv_h[-1])**(-4.0)
ax3.loglog(inv_h, ref_linf, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^4)$')

ax3.set_title(r"Convergencia en Norma $Linf$")
ax3.set_xlabel(r"$1/h$")
ax3.set_ylabel(r"$\|u - u_h\|_{L^inf}$")
ax3.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax3.legend(frameon=True)

# Sublot Linf gauss
ax4.loglog(inv_h, err_inf_gauss, 'o-', color='#1f77b4', linewidth=1.8, markersize=5, 
        label=f'FEM $T_6$ ($m = {p_inf_gauss:.2f}$)')
ref_linf = err_inf_gauss[-1] * (inv_h / inv_h[-1])**(-3.0)
ax4.loglog(inv_h, ref_linf, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^3)$')

ax4.set_title(r"Convergencia en Norma $Linf_gauss$")
ax4.set_xlabel(r"$1/h$")
ax4.set_ylabel(r"$\|u - u_h\|_{L^inf}$")
ax4.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
ax4.legend(frameon=True)

plt.tight_layout()

# Si quieres guardarlo en alta resolución para informes, el dpi se define acá sin afectar la pantalla:
plt.savefig("convergencia.png", dpi=300, bbox_inches="tight")
plt.show()