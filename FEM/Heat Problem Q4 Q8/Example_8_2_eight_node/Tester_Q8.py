import numpy as np
from Example_8_2_eight_node.mallador_rectangulo_eight_node_GMSH import malla
from Example_8_2_eight_node.Integral_dominio_Q8 import Generador_K_F_eight, Error_L2_H1
from Example_8_2_eight_node.Integral_contorno_Q8 import BC_sup,BC_izq, T_fija_der_aba_SOLVER
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

def Q8(N_test, Lc, base, altura, f, df_x, df_y, df_xx, df_yy, h, Tc, Tinf):
    # Testeo Funcion
    Error = np.zeros((3, len(Lc)))
    for i, lc in enumerate(Lc):

        # MALLA , MATRIZ DE RIGIDEZ Y VECTOR DE FUERZAS ---------------------------------------------------------------------------------------
        # Cooords_nodos, Matriz_conectividad = mallador_rectangulo(base, altura, int(N_nodos), int(N_nodos))
        Cooords_nodos, Matriz_conectividad, nodos_borde_inferior, nodos_borde_derecho, nodos_borde_superior, nodos_borde_izquierdo = malla(base, altura, lc, orden=2)
        
        nn = len(Cooords_nodos)
        ne = len(Matriz_conectividad)
        print(f"lc pedido={lc:.3f}  ->  ne real={ne}")

        # X_coords = Cooords_nodos[:, 0]
        # Y_coords = Cooords_nodos[:, 1]
        
        # X_f = df_xx(X_coords, Y_coords)
        # Y_f = df_yy(X_coords, Y_coords)
        
        # Q = -(X_f + Y_f)
        
        S = np.zeros((nn, nn))
        R = np.zeros(nn)

        Generador_K_F_eight(S, R, Matriz_conectividad, Cooords_nodos, Tc, ne, df_xx, df_yy)


        # CONDICIONES DE CONTORNO ----------------------------------------------------------------------------------

        BC_izq(nodos_borde_izquierdo, Cooords_nodos, df_x, R, S, h, Tinf, Tc)
        
        BC_sup(nodos_borde_superior, Cooords_nodos, df_y, R, S, h, Tinf, Tc)

        T = T_fija_der_aba_SOLVER(nodos_borde_inferior, nodos_borde_derecho, Cooords_nodos, Matriz_conectividad, f, R, S, nn)

        print("Temperaturas calculadas con éxito.")
        

        # ==========================================    
        # VERIFICACIÓN DE ERROR FRENTE A LA SOLUCIÓN EXACTA
        # ==========================================

        Error_L2, Error_H1 = Error_L2_H1(T, Matriz_conectividad, Cooords_nodos, ne, f, df_x, df_y)
        print(f"Error L2 = {Error_L2}, Error H1 = {Error_H1}")
        
        # h_real = np.sqrt(base * altura / ne)
        h_real = np.sqrt(base * altura / ne)
        Error[0, i] = Error_L2
        Error[1, i] = Error_H1
        Error[2, i] = 1/h_real


        # ==========================================
        # GRAFICACIÓN (Heatmap / Contour Plot)
        # ==========================================
        # ==========================================
        # GRAFICACIÓN (Heatmap / Contour Plot)
        # ==========================================
        plt.figure(figsize=(8, 6))
        ax = plt.gca()

        # Extraer solo X e Y de las coordenadas
        coords_2d = Cooords_nodos[:, :2]

        # Extraer SOLO LAS 4 ESQUINAS de cada elemento Q8 para trazar el polígono
        poligonos = [coords_2d[elemento[:4]] for elemento in Matriz_conectividad]

        # Para el color, promediar los 8 nodos completos es perfectamente válido
        T_elementos = np.mean(T[Matriz_conectividad], axis=1)

        coleccion = PolyCollection(
            poligonos, 
            array=T_elementos, 
            cmap='jet', 
            edgecolors='black', 
            linewidths=0.5
        )

        ax.add_collection(coleccion)
        ax.autoscale_view()

        cbar = plt.colorbar(coleccion)
        cbar.set_label('Temperatura', fontsize=12)

        plt.title('Distribución de Temperaturas (Malla Q8)', fontsize=14)
        plt.xlabel('Eje X')
        plt.ylabel('Eje Y')
        plt.axis('equal')
        plt.tight_layout()

        plt.savefig("Grafico_Q8_Poly.png", dpi=300, bbox_inches="tight")
        plt.close()

    return Error
    # GRAFICO ----------------------------------------------------------------

    # inv_h = Error[2, :]
    # err_l2 = Error[0, :]
    # err_h1 = Error[1, :]

    # # Ajuste por mínimos cuadrados para pendientes
    # p_l2 = np.polyfit(np.log10(inv_h), np.log10(err_l2), 1)[0]
    # p_h1 = np.polyfit(np.log10(inv_h), np.log10(err_h1), 1)[0]
    # # p_l2 = (np.log10(err_l2[-2]) - np.log10(err_l2[-1]))/(np.log10(1/inv_h[-2]) - np.log10(1/inv_h[-1]))
    # # p_h1 = (np.log10(err_h1[-2]) - np.log10(err_h1[-1]))/(np.log10(1/inv_h[-2]) - np.log10(1/inv_h[-1]))

    # # Estilo tipográfico compacto
    # plt.rcParams.update({
    #     "font.size": 10,
    #     "mathtext.fontset": "cm"
    # })

    # # figsize=(9.5, 4.2) y dpi=100 entra cómodo en cualquier resolución
    # fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.2), dpi=100)

    # # 1. Subplot L2
    # ax1.loglog(inv_h, err_l2, 'o-', color='#1f77b4', linewidth=1.8, markersize=5, 
    #         label=f'FEM $Q_8$ ($m = {p_l2:.2f}$)')
    # ref_l2 = err_l2[0] * (inv_h / inv_h[0])**(-3.0)
    # ax1.loglog(inv_h, ref_l2, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^3)$')

    # ax1.set_title(r"Convergencia en Norma $L^2$")
    # ax1.set_xlabel(r"$1/h$")
    # ax1.set_ylabel(r"$\|u - u_h\|_{L^2}$")
    # ax1.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
    # ax1.legend(frameon=True)

    # # 2. Subplot H1
    # ax2.loglog(inv_h, err_h1, 's-', color='#d62728', linewidth=1.8, markersize=5, 
    #         label=f'FEM $Q_8$ ($m = {p_h1:.2f}$)')
    # ref_h1 = err_h1[0] * (inv_h / inv_h[0])**(-2.0)
    # ax2.loglog(inv_h, ref_h1, '--', color='#666666', linewidth=1.2, label=r'Teórico $O(h^2)$')

    # ax2.set_title(r"Convergencia en Norma $H^1$")
    # ax2.set_xlabel(r"$1/h$")
    # ax2.set_ylabel(r"$\|u - u_h\|_{H^1}$")
    # ax2.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.6)
    # ax2.legend(frameon=True)

    # plt.tight_layout()

    # # Si quieres guardarlo en alta resolución para informes, el dpi se define acá sin afectar la pantalla:
    # # plt.savefig("convergencia.png", dpi=300, bbox_inches="tight")