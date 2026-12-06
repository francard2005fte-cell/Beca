# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib import cm
# import pandas as pd
# import os

# # --- 1. CONFIGURACIÓN DE DATOS ---
# N_original = 1000  # Resolución Fibras.bin
# repeticiones = (3, 3) 

# r1, r2, step = 2000, 2000, 50 # Configuración S3
# n_l1, n_l2 = r1 // step, r2 // step

# # --- 2. CARGA DE ARCHIVOS ---
# try:
#     # Carga Fibras (2D)
#     data_fibra = np.fromfile('Fibras.bin', dtype=np.int32).reshape(N_original, N_original)
#     data_mosaico = np.tile(data_fibra, repeticiones)
    
#     # Carga S3 (3D)
#     data_s3 = np.fromfile('Resultados_Superficie.bin', dtype=np.float64).reshape(n_l1, n_l2)
#     x_s3 = np.arange(0, r2, step)
#     y_s3 = np.arange(0, r1, step)
#     X_s3, Y_s3 = np.meshgrid(x_s3, y_s3)
    
#     # Carga S2 (CSV)
#     datos_s2 = pd.read_csv("Datos2.csv")
# except Exception as e:
#     print(f"Error cargando datos: {e}")
#     exit()

# # --- 3. CREACIÓN DE SUBPLOTS ---
# fig = plt.figure(figsize=(18, 12))
# plt.suptitle("Análisis Estadístico de Material Compuesto", fontsize=20, fontweight='bold')

# # Subplot 1: Mosaico de Fibras (Arriba Izquierda)
# ax1 = fig.add_subplot(2, 2, 1)
# im1 = ax1.imshow(data_mosaico, cmap='magma', origin='lower', interpolation='nearest')
# # Líneas de división del mosaico
# for i in range(1, repeticiones[0]):
#     ax1.axhline(i * N_original - 0.5, color='white', linestyle='--', linewidth=0.5, alpha=0.5)
# for j in range(1, repeticiones[1]):
#     ax1.axvline(j * N_original - 0.5, color='white', linestyle='--', linewidth=0.5, alpha=0.5)
# ax1.set_title(f"Distribución de Fibras (Mosaico {repeticiones[0]}x{repeticiones[1]})")
# fig.colorbar(im1, ax=ax1, label='Fase')

# # Subplot 2: Superficie S3 (Arriba Derecha - PROYECCIÓN 3D)
# ax2 = fig.add_subplot(2, 2, 2, projection='3d')
# surf = ax2.plot_surface(X_s3, Y_s3, data_s3, cmap=cm.viridis, linewidth=0.1, antialiased=True, edgecolors='gray')
# ax2.set_title('Correlación de 3 Puntos ($S_3$)')
# ax2.set_xlabel('$l_2$')
# ax2.set_ylabel('$l_1$')
# ax2.set_zlabel('$\Phi_3$')
# ax2.view_init(elev=30, azim=45)
# fig.colorbar(surf, ax=ax2, shrink=0.5, aspect=10, pad=0.1)

# # Subplot 3: Correlación S2 (Abajo - Centrado)
# # Usamos subplot2grid para que esta gráfica ocupe todo el ancho inferior
# ax3 = plt.subplot2grid((2, 2), (1, 0), colspan=2)
# ax3.plot(datos_s2["Longitudes"], datos_s2["Phi_Cuadrado"], marker='o', linestyle='-', color='b', label='$\Phi^2$')
# ax3.set_title("Correlación de 2 Puntos ($S_2$)")
# ax3.set_xlabel("Distancia $r$ (píxeles)")
# ax3.set_ylabel("Probabilidad $S_2$")
# ax3.grid(True, linestyle='--', alpha=0.6)
# ax3.legend()

# # Ajuste final
# plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Deja espacio para el título principal
# plt.show()
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
import pandas as pd
import os

# --- 1. CONFIGURACIÓN ---
N_original = 1000 
r1, r2, step = 500, 500, 25
n_l1, n_l2 = r1 // step, r2 // step

# --- 2. CARGA Y PROCESAMIENTO ---
try:
    # Carga Fibras y cálculo de Phi (Fracción de volumen)
    data_fibra = np.fromfile('Fibras.bin', dtype=np.int32).reshape(N_original, N_original)
    phi = np.mean(data_fibra)
    data_mosaico = np.tile(data_fibra, (3, 3))
    
    # Carga S3 y Normalización
    # S3 tiende a phi^3 cuando l1, l2 -> inf. 
    data_s3 = np.fromfile('Resultados_Superficie.bin', dtype=np.float64).reshape(n_l1, n_l2)
    s3_inf = phi**3
    
    # Carga S2
    datos_s2 = pd.read_csv("Datos2.csv")
    s2_inf = phi**2
except Exception as e:
    print(f"Error: {e}")
    exit()

# --- 3. DISEÑO DEL DASHBOARD ---
fig = plt.figure(figsize=(20, 12))
gs = fig.add_gridspec(2, 2, height_ratios=[1.2, 1])
fig.suptitle(f"Caracterización Microestructural Completa\n$\phi = {phi:.4f}$", fontsize=22, y=0.98)

# A. Visualización Espacial (Mosaico)
ax1 = fig.add_subplot(gs[0, 0])
im1 = ax1.imshow(data_mosaico, cmap='magma', origin='lower')
ax1.set_title("Campo Indicador $I(x)$ (Efecto Periódico)", fontsize=14)
ax1.set_xlabel("x (píxeles)")
ax1.set_ylabel("y (píxeles)")
plt.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04).set_label('Fase (1=Fibra)')

# B. Análisis de Orden Superior (S3 3D)
ax2 = fig.add_subplot(gs[0, 1], projection='3d')
x_s3 = np.arange(0, r2, step)
y_s3 = np.arange(0, r1, step)
X, Y = np.meshgrid(x_s3, y_s3)

surf = ax2.plot_surface(X, Y, data_s3, cmap='viridis', antialiased=True, edgecolor='none', alpha=0.9)
# Añadir plano de la asíntota phi^3
ax2.plot_surface(X, Y, np.full_like(data_s3, s3_inf), color='red', alpha=0.2) 

ax2.set_title("Función de Correlación de 3 Puntos $S_3$", fontsize=14)
ax2.set_zlabel("$S_3(l_1, l_2)$")
ax2.view_init(elev=25, azim=135)
fig.colorbar(surf, ax=ax2, shrink=0.5, aspect=10)

# C. Análisis de Correlación de 2 Puntos (S2)
ax3 = fig.add_subplot(gs[1, :])
ax3.plot(datos_s2["Longitudes"], datos_s2["Phi_Cuadrado"], 'b-', markersize=4, label='Datos Simulados $S_2(r)$')
ax3.axhline(y=s2_inf, color='r', linestyle='--', label=f'Límite Independiente $\phi^2 = {s2_inf:.4f}$')

# Anotaciones de info extra
ax3.annotate('Estructura Ordenada', xy=(datos_s2["Longitudes"].iloc[2], datos_s2["Phi_Cuadrado"].iloc[2]), 
             xytext=(50, 0.1), textcoords='offset points', arrowprops=dict(arrowstyle='->'))

ax3.set_title("Probabilidad de Correlación de 2 Puntos", fontsize=14)
ax3.set_xlabel("Distancia Radial $r$ (píxeles)")
ax3.set_ylabel("$S_2(r)$")
ax3.legend(loc='upper right')
ax3.grid(True, alpha=0.3)

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
# plt.show()
plt.savefig("grafica_mosaico.png", dpi=300) # Recomendado PNG para alta resolución