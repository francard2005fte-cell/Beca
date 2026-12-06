import numpy as np
from Mallador_rectangulo_four_node import mallador_rectangulo
import matplotlib.pyplot as plt

# Determino entorno, altura , base, nodos
altura = 1
base = 1

N_nodos_b = 5
N_nodos_h = 5

Tc = 1  # k
Tinf = 0  # T infinito
h = 0
qout = -0.0

# Condiciones de Contorno
Ndivx = N_nodos_b - 1
Ndivy = N_nodos_h - 1

# Longitud de arista según la dirección
Le_y = altura / Ndivy   # Para bordes verticales (izq / der)
Le_x = base / Ndivx     # Para bordes horizontales (arriba / abajo)

# Genero Cooords_nodos
Cooords_nodos, Matriz_conectividad = mallador_rectangulo(base, altura, N_nodos_b, N_nodos_h)

# Numero de nodos y de elementos
nn = N_nodos_h * N_nodos_b
ne = (N_nodos_h-1)*(N_nodos_b-1)

S = np.zeros((nn, nn))
R = np.zeros(nn)

# Generador K y F
nen = 4
cc = 1/np.sqrt(3)

xip = np.array([
    [-cc, -cc],
    [ cc, -cc],
    [ cc,  cc],
    [-cc,  cc]
])

for k in range(ne):
    se = np.zeros((nen,nen))

    # extraigo posiciones de los nodos del elemento
    p1, p2, p3, p4 = Matriz_conectividad[k,:]
    xe = np.array([Cooords_nodos[int(p1),0], Cooords_nodos[int(p2),0], Cooords_nodos[int(p3),0], Cooords_nodos[int(p4),0]])
    ye = np.array([Cooords_nodos[int(p1),1], Cooords_nodos[int(p2),1], Cooords_nodos[int(p3),1], Cooords_nodos[int(p4),1]])
    # print(xe, ye)

    for IP in range(4):
        psi = xip[IP, 0]; eta = xip[IP, 1]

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
        
        Jinv = np.linalg.inv(J)

        G = np.array([[dN1_dpsi, dN2_dpsi, dN3_dpsi, dN4_dpsi],
                    [dN1_deta, dN2_deta, dN3_deta, dN4_deta ]])
        B = Jinv@G

        se += Tc * (B.T @ B) * np.linalg.det(J)

    # Guardado en matriz S
    dof = np.array([p1, p2, p3, p4], dtype=int)
    S[np.ix_(dof, dof)] += se


def f(x,y):
    return x**2 + y**2
def df_y(y):
    return 2*y

# # Conveccion a la izquierda
# for j in range(Ndivy):
#     # Calculo del elemento que tiene la cara izquierda
#     n = int(j * Ndivx)
#     p1, _, _, p4 = Matriz_conectividad[n,:]
#     dof = np.array([p1, p4], dtype=int) 

#     # Calculo de la contribucion de conveccion
#     hmat = Le_y*h / 6 * np.array([[2, 1], [1, 2]])
#     rinf = h*Tinf *Le_y/2 * np.array([1,1])

#     # Guardado en matriz S y R
#     S[np.ix_(dof, dof)] += hmat
#     R[dof] += rinf

qout = df_y(altura)

# Flujo encima
for i in range(Ndivx):
    # Se obtiene el elemento que tiene la cara superior
    n =  int(Ndivx*(Ndivy-1) + i)
    _, _, p3, p4 = Matriz_conectividad[n,:]
    dof = np.array([p3, p4], dtype=int) 

    # Calculo de la contribucion de flujo
    rq = qout * Le_x/2 * np.array([1,1])

    R[dof] += rq

# ==========================================
# DEFINICIÓN DE SPCs (Temperaturas fijas)
# ==========================================
tol = 1e-6

# Identificamos los nodos de cada borde
nodos_derecha = np.where(np.abs(Cooords_nodos[:, 0] - base) <= tol)[0]
nodos_abajo = np.where(np.abs(Cooords_nodos[:, 1] - 0.0) <= tol)[0]

# Temperaturas de frontera
T_derecha = f(nodos_derecha, base)
T_abajo = f(nodos_abajo, 0.0)
print(T_abajo)

# Unimos los nodos asegurando que no haya duplicados (por la esquina inferior derecha)
NU = np.unique(np.concatenate((nodos_derecha, nodos_abajo)))


# Inicializamos el vector de temperaturas prescritas
U = np.zeros(len(NU))
U[:len(nodos_derecha)-1] = T_derecha[:-1]
U[len(nodos_derecha)-1:] = T_abajo

# # Asignamos el valor correspondiente a cada nodo fijo
# for i, nodo in enumerate(NU):
#     if nodo in nodos_abajo:
#         U[i] = T_abajo
    
#     # Colocamos el 'if' de la derecha después. 
#     # Si hay un nodo en la esquina compartida, prevalecerá este valor.
#     if nodo in nodos_derecha:
#         U[i] = T_derecha

# El número total de nodos fijos debe ser: N_nodos_b + N_nodos_h - 1 (por la esquina compartida)
esperados = N_nodos_b + N_nodos_h - 1
print(f"Nodos restringidos encontrados: {len(NU)} | Esperados: {esperados}")
# print(f"valor Nodos restringidos: {U}")

# ==========================================
# SOLVER (Partición y Resolución)
# ==========================================
# 1. Separar grados de libertad libres y prescritos
dof_all = np.arange(nn)
dof_free = np.setdiff1d(dof_all, NU)

# 2. Partición de la matriz S y el vector R
S1 = S[np.ix_(dof_free, dof_free)]
R1 = R[dof_free].copy()

# 3. Transferir el efecto de las temperaturas conocidas al vector de cargas
R1 -= S[np.ix_(dof_free, NU)] @ U

# 4. Resolver el sistema reducido
T1 = np.linalg.solve(S1, R1)

# 5. Ensamblar el vector de temperaturas global final
T = np.zeros(nn)
T[NU] = U
T[dof_free] = T1

T = np.linalg.solve(S,R)

print("Temperaturas calculadas con éxito.")
# ==========================================
# GRAFICACIÓN (Heatmap / Contour Plot)
# ==========================================
# Reformatear el vector 1D de temperaturas a una matriz 2D
# El reshape asume que el mallador enumera los nodos de izq a der, y de abajo hacia arriba.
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
print(T)    