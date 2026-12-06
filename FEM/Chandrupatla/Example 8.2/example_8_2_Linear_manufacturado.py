import numpy as np
from Mallador_rectangulo_four_node import mallador_rectangulo
from Integrator_four_node_linear import Generador_K_F
from BConditions import Contorno
import matplotlib.pyplot as plt

# CONDICONES DEL PROBLEMA   --------------------------------------------------------------------------------
altura = 10
base = 10
N_nodos_b = 50
N_nodos_h = 50

# Numero de nodos y de elementos
nn = N_nodos_h * N_nodos_b
ne = (N_nodos_h-1)*(N_nodos_b-1)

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
#     return np.sin(np.pi*x) * np.cos(np.pi*y) - 10
# def df_y(x,y):
#     return np.sin(np.pi*x) * (-np.pi*np.sin(np.pi*y))
# def df_x(x,y):
#     return np.cos(np.pi*y) * (np.pi*np.cos(np.pi*x))
# def df_xx(x,y):
#     return np.cos(np.pi*y) * (-np.pi**2*np.sin(np.pi*x))
# def df_yy(x,y):
#     return np.sin(np.pi*x) * (-np.pi**2*np.cos(np.pi*y))

x, y = np.meshgrid(np.linspace(0, base, N_nodos_b), np.linspace(0, altura, N_nodos_h))
X = df_xx(x, y)
Y = df_yy(x, y)
Q = (-(X + Y)).flatten() 
# Q = np.ones(x.size) * -4
print(Q)


# MALLA , MATRIZ DE RIGIDEZ Y VECTOR DE FUERZAS ---------------------------------------------------------------------------------------
Cooords_nodos, Matriz_conectividad = mallador_rectangulo(base, altura, N_nodos_b, N_nodos_h)

 
S = np.zeros((nn, nn))
R = np.zeros(nn)

Generador_K_F(S, R, Matriz_conectividad, Cooords_nodos, Tc, Q, ne)


# CONDICIONES DE CONTORNO ----------------------------------------------------------------------------------

# Condiciones de Contorno
Ndivx = N_nodos_b - 1
Ndivy = N_nodos_h - 1

T = Contorno(Ndivx, Ndivy, base, altura, Matriz_conectividad, S, R, h, Tinf, df_x, df_y, Cooords_nodos, f, nn)
print("Temperaturas calculadas con éxito.")



# ==========================================
# VERIFICACIÓN DE ERROR FRENTE A LA SOLUCIÓN EXACTA
# ==========================================
T_analitica = f(Cooords_nodos[:, 0], Cooords_nodos[:, 1])
error_L2 = np.linalg.norm(T - T_analitica) / np.linalg.norm(T_analitica)
print(f"Error relativo L2: {error_L2:.4e}")



# ==========================================
# GRAFICACIÓN (Heatmap / Contour Plot)
# ==========================================
# Reformatear el vector 1D de temperaturas a una matriz 2D
Z = T.reshape((N_nodos_h, N_nodos_b))

# Reconstruir las coordenadas X e Y para la grilla
# (Uso 'b' para la base y 'h_altura' asumiendo que le cambiaste el nombre para no chocar con h de convección)
x = np.linspace(0, base, N_nodos_b)
y = np.linspace(0, altura, N_nodos_h)  # Cambia 'h' por tu variable de altura si la renombraste
X, Y = np.meshgrid(x, y)

# Crear la figura
plt.figure(figsize=(8, 6))

# Gráfico de contornos rellenos (mapa de calor)
# 'jet' o 'inferno' son excelentes mapas de color para temperaturas
contour_filled = plt.contourf(X, Y, Z, levels=50, cmap='jet') 

# Agregar barra de colores
cbar = plt.colorbar(contour_filled)
cbar.set_label('Temperatura', fontsize=12)

# Opcional: Agregar las líneas de contorno negras encima para marcar niveles
contour_lines = plt.contour(X, Y, Z, levels=10, colors='black', linewidths=0.5, alpha=0.5)

# Calcular gradiente numérico a partir de la grilla 2D Z
# (np.gradient devuelve derivadas parciales respecto a filas (y) y columnas (x))
dT_dy, dT_dx = np.gradient(Z, y, x)

# Flujo de calor según Fourier: q = -k * grad(T)
qx = -Tc * dT_dx
qy = -Tc * dT_dy

# Superponer flechas de flujo sobre el mapa de calor
# Se toma un paso (submuestreo) para no saturar la imagen de flechas
salto = 3
plt.quiver(X[::salto, ::salto], Y[::salto, ::salto], 
           qx[::salto, ::salto], qy[::salto, ::salto], 
           color='white', scale=50, width=0.003)

# Configuraciones estéticas
plt.title('Distribución de Temperaturas en el Dominio', fontsize=14)
plt.xlabel('Eje X', fontsize=12)
plt.ylabel('Eje Y', fontsize=12)
plt.axis('equal') # Fuerza a que la escala X e Y sea idéntica (cuadrícula real)
plt.tight_layout()

# Mostrar gráfico
# plt.show()
plt.savefig("example_8_2.png")

print("Gráfico de distribución de temperaturas generado con éxito.")
# print(T)    