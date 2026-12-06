import torch
import numpy as np
import matplotlib.pyplot as plt
if torch.cuda.is_available():
    device = "cuda"
else: 
    device = "cpu"
dtype = torch.float64
print(f"Device = {device}, dtype = {dtype}")

# Datos del Problema (Ajustados a un caso real de acero)
grad_lib = 2
n_nodos = 200  # Aumentamos los nodos para mejor resolución de la carga distribuida
n = n_nodos * grad_lib
n_elementos = n_nodos - 1

f = -5000.0       # Carga distribuida [N/m] (hacia abajo)
F0 = -1000.0     # Fuerza puntual en el extremo libre [N] (hacia abajo)
M0 = 500.0         # Momento flector en el extremo libre [Nm]

E = 200e9        # Modulo de Young del Acero [Pa]
I = 4.16e-6      # Momento de Inercia [m^4]
alpha = E * I    # Rigidez flexional EI

longitud = 3.0   # Longitud de la viga [m]
n_steps = 100    # Pasos para la integración numérica de Ke

# Inicializo las Variables
K = torch.zeros((n,n), device=device, dtype=dtype)
F = torch.zeros(n, device=device, dtype=dtype)

# Funciones de Forma
def FormaFunc(s,he):
    # Nodo 1
    N1 = 1/4 * (2 - 3*s + s**3)
    N2 = he/8 * (1 - s - s**2 + s**3)
    # d_N1 = 1/4 * (-3 + 3*s**2)
    # d_N2 = he/8 * (-1 - 2*s + 3 * s**2)
    d2_N1 = 1/2 * (3 * s)
    d2_N2 = he/4 * (-1 + 3 * s)

    # Nodo 2
    N3 = 1/4 * (2 + 3*s - s**3)
    N4 = he/8 * (-1 - s + s**2 + s**3)
    # d_N3 = 1/4 * (3 - 3*s**2)
    # d_N4 = he/8 * (-1 + 2*s + 3 * s**2)
    d2_N3 = 1/2 * (-3 * s)
    d2_N4 = he/4 * (+1 + 3 * s)

    return N1, N2, d2_N1, d2_N2, N3, N4, d2_N3, d2_N4

# Resolucion elemento por elemento
ds = 2 / n_steps
for e in range(n_elementos):
    x1 = e * (longitud / n_elementos) # Nodo izquierdo
    x2 = (e + 1) * (longitud / n_elementos) # Nodo derecho
    he = x2 - x1

    # Integracion por metodo trapezoidal
    Ke = torch.zeros((4,4))
    Fe = torch.zeros(4)
    for step in range(n_steps):
        s = step * ds - 1
        s_next = (step+1) * ds - 1

        N1, N2, d2_N1, d2_N2, N3, N4, d2_N3, d2_N4 = FormaFunc(s, he)
        N1_next, N2_next, d2_N1_next, d2_N2_next, N3_next, N4_next, d2_N3_next, d2_N4_next = FormaFunc(s_next, he)

        # Valores Matriz Ke
        Ke[0,0] += ds * alpha * 8/he**3 * (d2_N1**2 + d2_N1_next**2) / 2
        Ke[0,1] += ds * alpha * 8/he**3 * (d2_N1*d2_N2 + d2_N1_next*d2_N2_next) / 2
        Ke[0,2] += ds * alpha * 8/he**3 * (d2_N1*d2_N3 + d2_N1_next*d2_N3_next) / 2
        Ke[0,3] += ds * alpha * 8/he**3 * (d2_N1*d2_N4 + d2_N1_next*d2_N4_next) / 2
        Ke[1,1] += ds * alpha * 8/he**3 * (d2_N2**2 + d2_N2_next**2) / 2
        Ke[1,2] += ds * alpha * 8/he**3 * (d2_N2*d2_N3 + d2_N2_next*d2_N3_next) / 2
        Ke[1,3] += ds * alpha * 8/he**3 * (d2_N2*d2_N4 + d2_N2_next*d2_N4_next) / 2
        Ke[2,2] += ds * alpha * 8/he**3 * (d2_N3**2 + d2_N3_next**2) / 2
        Ke[2,3] += ds * alpha * 8/he**3 * (d2_N3*d2_N4 + d2_N3_next*d2_N4_next) / 2
        Ke[3,3] += ds * alpha * 8/he**3 * (d2_N4**2 + d2_N4_next**2) / 2

        # Valores de F
        Fe[0] += ds * f * he/2 * (N1 + N1_next)/2
        Fe[1] += ds * f * he/2 * (N2 + N2_next)/2
        Fe[2] += ds * f * he/2 * (N3 + N3_next)/2
        Fe[3] += ds * f * he/2 * (N4 + N4_next)/2

    # Relleno simetria matriz
    Ke[1,0] = Ke[0,1]
    Ke[2,0] = Ke[0,2]
    Ke[3,0] = Ke[0,3]
    Ke[2,1] = Ke[1,2] 
    Ke[3,1] = Ke[1,3]
    Ke[3,2] = Ke[2,3]

    # Relleno Matriz Global
    e_pos = e * grad_lib
    e_pos_next = e_pos + 4
    K[e_pos:e_pos_next, e_pos:e_pos_next] += Ke
    F[e_pos:e_pos_next] += Fe

# Condiciones de contorno
# F[-1] += 0
# F[-2] += 0
F[-1] += M0
F[-2] += F0

# Grado de libertad 0 (Desplazamiento w del nodo 1)
K[0, :] = 0.0
K[:, 0] = 0.0
K[0, 0] = 1.0
F[0] = 0.0

# Grado de libertad 1 (Rotación w' del nodo 1)
K[1, :] = 0.0
K[:, 1] = 0.0
K[1, 1] = 1.0
# F[1] = 0.0

# Empotramientos agregados
# K[int(n/2), :] = 0.0
# K[int(n/2), int(n/2)] = 1.0
# F[int(n/2)] = F0 # Al medio
# F[int(n/2)] = M0 # Al medio


# K[int(n/4), :] = 0.0
# K[int(n/4), int(n*3/4)] = 1.0
# K[int(n*3/4), :] = 0.0
# K[int(n*3/4), int(n*3/4)] = 1.0
K[int(n-1), :] = 0.0
K[int(n-1), int(n-1)] = 1.0
K[int(n-2), :] = 0.0
K[int(n-2), int(n-2)] = 1.0

# F[int(n*3/4)] = 0.0
# F[int(n/4)] = 0.0
F[int(n-1)] = 0.0
F[int(n-2)] = 0.0


d = torch.linalg.solve(K,F)
print(d)

# 1. Extraer los datos del tensor a numpy
d_np = d.cpu().numpy()

# 2. Coordenadas reales de los 10 nodos
X_nodos = np.linspace(0, longitud, n_nodos)

# 3. Extraer solo los desplazamientos w (índices pares: 0, 2, 4...)
w_nodos = d_np[0::2] 

# 4. Extraer las rotaciones theta (índices impares: 1, 3, 5...) - Solo por si querés verlas
theta_nodos = d_np[1::2]

# Graficar
plt.figure(figsize=(10, 5))
plt.plot(X_nodos, w_nodos, 'b-o', linewidth=2, label="Desplazamiento Nodal")
plt.plot([0, longitud], [0, 0], 'k--', alpha=0.5, label="Viga sin deformar")

plt.title("Deformación de la Viga de Acero")
plt.xlabel("Posición X [m]")
plt.ylabel("Desplazamiento vertical w [m]")
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.show()
# --- Cálculo y Gráfico de Momento Flector y Esfuerzo de Corte ---

M_plot = []
V_plot = []
X_plot_MV = [] 

pts_por_elemento = 20 # Puntos de muestreo por cada elemento

for e in range(n_elementos):
    x1 = e * (longitud / n_elementos)
    x2 = (e + 1) * (longitud / n_elementos)
    he = x2 - x1
    
    e_pos = e * grad_lib
    de = d[e_pos:e_pos+4]
    
    s_vals = torch.linspace(-1, 1, pts_por_elemento, device=device, dtype=dtype)
    
    for s in s_vals:
        # 1. Derivadas segundas (Curvatura) - Respecto a 's'
        d2_N1 = 1/2 * (3 * s)
        d2_N2 = he/4 * (-1 + 3 * s)
        d2_N3 = 1/2 * (-3 * s)
        d2_N4 = he/4 * (1 + 3 * s)  # ¡Con el signo corregido!
        
        # 2. Derivadas terceras (Corte) - Respecto a 's'
        # Al derivar d2 respecto a 's', las variables desaparecen y quedan constantes
        d3_N1 = 1.5
        d3_N2 = 3 * he / 4
        d3_N3 = -1.5
        d3_N4 = 3 * he / 4
        
        # 3. Factor del Jacobiano (Regla de la Cadena de 's' a 'x')
        factor_M = (2 / he)**2
        factor_V = (2 / he)**3
        
        # 4. Acople numérico con los desplazamientos nodales
        curvatura_s = d2_N1*de[0] + d2_N2*de[1] + d2_N3*de[2] + d2_N4*de[3]
        corte_s = d3_N1*de[0] + d3_N2*de[1] + d3_N3*de[2] + d3_N4*de[3]
        
        # 5. Aplicación de las leyes constitutivas (Hooke)
        M_val = alpha * factor_M * curvatura_s
        V_val = -alpha * factor_V * corte_s
        
        x_global = x1 + (s + 1) * he / 2
        
        X_plot_MV.append(x_global.item())
        M_plot.append(M_val.item())
        V_plot.append(V_val.item())

# --- Configuración de Matplotlib ---
fig, (ax2, ax1) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

# Diagrama de Momento Flector
ax1.plot(X_plot_MV, M_plot, 'r-', linewidth=2)
ax1.fill_between(X_plot_MV, M_plot, 0, color='red', alpha=0.2)
ax1.set_title("Diagrama de Momento Flector (M)")
ax1.set_ylabel("Momento [Nm]")
ax1.grid(True, linestyle=':')
ax1.invert_yaxis() # Convención estructural: Trazar momento positivo hacia abajo

# Diagrama de Esfuerzo de Corte
ax2.plot(X_plot_MV, V_plot, 'g-', linewidth=2)
ax2.fill_between(X_plot_MV, V_plot, 0, color='green', alpha=0.2)
ax2.set_title("Diagrama de Esfuerzo de Corte (V)")
ax2.set_xlabel("Posición X [m]")
ax2.set_ylabel("Corte [N]")
ax2.grid(True, linestyle=':')

plt.tight_layout()
plt.show()