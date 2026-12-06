import numpy as np
import torch
import matplotlib.pyplot as plt
import pyvista as pv
import os

# =======================================================
# CONFIGURACIÓN (Asegúrate de que coincida con tu archivo .bin)
# =======================================================
PIXELES = 100
n_test = 500
tamano_test = PIXELES * PIXELES * PIXELES

# 1. Cargar el binario completo de un solo golpe
datos_completos = np.fromfile("Data/Esferas_100_tests.bin", dtype=np.uint8)

# 2. Reestructurar la matriz en (Filas: tamaño del test, Columnas: número de tests)
Data = datos_completos.reshape((n_test, tamano_test)).T  # Forma final: (1000000, 200)

# 3. Convertir a PyTorch en precisión media (float16) para ahorrar espacio inicial
tensor_data = torch.tensor(Data[:,:-1], dtype=torch.float16)
# tensor_data = torch.tensor(Data, dtype=torch.float16)

# Calculamos la media manteniendo las dimensiones (dim=1, keepdim=True)
tensor_data_avg = torch.mean(tensor_data, dim=1, keepdim=True)

# =======================================================
# 4. CÁLCULO DE LA SVD (Solución a errores de memoria y tipos)
# =======================================================
print("Preparando datos para SVD...")

# Centramos los datos usando broadcasting eficiente en float16
X = tensor_data - tensor_data_avg  

# Pasamos a float32 justo antes de la SVD porque CUDA exige float32 de forma nativa
X = X.to(dtype=torch.float32)

device = "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float32
print(f"Calculando SVD en: {device} (Precisión: Float32)...")

if device == "cuda":
    X = X.to(device)
    U, S, VT = torch.linalg.svd(X, full_matrices=False)
else:
    U, S, VT = torch.linalg.svd(X, full_matrices=False)

print("¡SVD Calculada con éxito!")

# =======================================================
# GRÁFICOS DE VALORES SINGULARES (Pasados correctamente a CPU)
# =======================================================
# Bajamos los valores singulares a la CPU y a NumPy ANTES de graficar
S_np = S.cpu().numpy()

fig1 = plt.figure(figsize=(10, 4))
ax1 = fig1.add_subplot(121)
ax1.semilogy(S_np, "k-o", label="S")
ax1.set_title("Valores Singulares (S)")
ax1.grid(True)

ax2 = fig1.add_subplot(122)
ax2.plot(np.cumsum(S_np) / (np.sum(S_np)), "k-o", label="Acumulado")
ax2.set_title("Energía Acumulada")
ax2.grid(True)
plt.legend()
plt.show()

# =======================================================
# RECONSTRUCCIÓN CON R MODOS PROPIOS
# =======================================================
r = 500  # Modos a utilizar para la aproximación

# CORRECCIÓN DE DISPOSITIVO: Descargamos los tensores de la GPU a la CPU/NumPy
U_np = U.cpu().numpy()
avg_np = tensor_data_avg.cpu().numpy()  # Mantiene forma (1000000, 1)

indice_test = -1
test_real = Data[:, indice_test].reshape(-1, 1) # Forma: (1000000, 1) 

test_centrado = test_real - avg_np

# Creamos exactamente 'r' coeficientes como vector columna (r, 1)
# Puedes cambiar este valor de 15.0 para alterar el tamaño/presencia de las esferas
# coeficientes = np.ones((r, 1)) * 15.0  
coeficientes = U_np[:,:r].T @ test_real

# Reconstrucción: (1000000, 1) + ((1000000, r) @ (r, 1))
reconmicro_plano = avg_np + U_np[:, :r] @ coeficientes

# Binarización basada en un umbral (0.5 es el punto de corte ideal)
reconmicro_binario = (reconmicro_plano >= 0.5).astype(np.uint8)

# Redimensionar al espacio 3D real de la simulación
PIXELES_REALES = PIXELES 
cubo = reconmicro_binario.reshape((PIXELES_REALES, PIXELES_REALES, PIXELES_REALES))

Fraccion = torch.mean(torch.tensor(reconmicro_binario, device=device, dtype=torch.float16))
print(f"Fraccion Reconstruido: {Fraccion}")

# =======================================================
# CONFIGURACIÓN Y RENDERIZADO EN PYVISTA
# =======================================================
print("Preparando visualización 3D...")
grid = pv.ImageData()
grid.dimensions = np.array(cubo.shape) + 1  # Dimensiones de nodos de la malla
grid.spacing = (1, 1, 1)
grid.origin = (0, 0, 0)

# Asignar datos ordenados en Fortran ("F") indispensable para la memoria interna de VTK
grid.cell_data["values"] = cubo.flatten(order="F")

# Extraemos solo los voxels que pertenecen a las esferas (valor activo = 1)
voxels_activos = grid.threshold([0.9, 1.1], scalars="values")

# Dibujar la estructura tridimensional final
plotter = pv.Plotter(title="Microestructura Reconstruida mediante SVD")
plotter.add_mesh(
    voxels_activos, 
    color="cyan", 
    show_edges=True,  
    edge_color="black",
    line_width=0.3
)

plotter.add_axes()
plotter.show_grid()
plotter.show()

# Calculo para Fracciones
Fracciones = torch.tensor(np.loadtxt(os.path.join("DATA",'Fracciones.csv'), delimiter=','), device=device, dtype=dtype)

Coeficientes_Entrenamiento = (U[:, :r].T @ X).T

# 2. Definimos las incógnitas de la regresión (Los pesos Beta y el sesgo Beta0)
beta = torch.zeros(r, device=device, requires_grad=True)
beta0 = torch.tensor(0.0, device=device, requires_grad=True)

# Configurar el optimizador para encontrar BETA
optimizer = torch.optim.Adam([beta, beta0], lr=0.01)
lam = 0.1
for step in range(1,501):
    # Ecuación lineal: Y_pred = C @ beta + beta0 (Tamaño: 500)
    Prediccion_Fraccion = torch.matmul(Coeficientes_Entrenamiento, beta) + beta0

    # El error es la diferencia con el vector REAL de fracciones del CSV
    loss = torch.mean((Prediccion_Fraccion - Fracciones) ** 2) + lam*torch.sum(torch.abs(beta))

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 200 == 0:
        print(f"Regresión Paso {step} | Pérdida (MSE): {loss.item():.6f}")


Fraccion_deseada = torch.tensor(0.126666,device=device)
c_nuevo = torch.zeros(r, device=device, requires_grad=True)

optimizer2 = torch.optim.Adam([c_nuevo], lr=0.1)


for step in range(1,201):

    Prediccion_Inversa = torch.dot(beta, c_nuevo) + beta0
    
    # Queremos que la predicción sea igual a la fracción deseada (0.50)
    loss2 = (Prediccion_Inversa - Fraccion_deseada) ** 2 

    optimizer2.zero_grad()
    loss2.backward()
    optimizer2.step()

    if step % 50 == 0:
        print(f"Diseño Inverso Paso {step} | Fracción Predicha: {Prediccion_Inversa.item():.4f} | Pérdida: {loss2.item():.6f}")

# Reconstrucción final usando los coeficientes óptimos que encontró el optimizador 2
reconmicro_reconstruida = avg_np + U_np[:, :r] @ c_nuevo.detach().cpu().numpy().reshape(-1, 1)

# 2. En lugar de un corte fijo en 0.5, busca el punto medio real de los datos reconstruidos:
min_val = reconmicro_reconstruida.min()
max_val = reconmicro_reconstruida.max()

recon_continua = avg_np + U_np[:, :r] @ c_nuevo.detach().cpu().numpy().reshape(-1, 1)

# Escalamos la matriz para que su mínimo sea 0 y su máximo sea 1
recon_normalizada = (recon_continua - recon_continua.min()) / (recon_continua.max() - recon_continua.min() + 1e-8)

# Ahora sí, el corte en 0.5 funcionará perfectamente porque la escala está garantizada
reconmicro_binario = (recon_normalizada >= 0.5).astype(np.uint8)


# Redimensionar al espacio 3D real
PIXELES_REALES = PIXELES 
cubo2 = reconmicro_binario.reshape((PIXELES_REALES, PIXELES_REALES, PIXELES_REALES), order="F")

# Imprimir la fracción real obtenida final
Fraccion_final2 = np.mean(reconmicro_binario)
print(f"\n--> Fracción de volumen final real del objeto: {Fraccion_final2:.4f}")

# =======================================================
# CONFIGURACIÓN Y RENDERIZADO EN PYVISTA (CORREGIDO)
# =======================================================
print("Preparando visualización 3D...")

# Crear la grilla de PyVista basada en las dimensiones del cubo
grid = pv.ImageData()
grid.dimensions = np.array(cubo2.shape) + 1  # VTK requiere dimensiones de nodos (+1)
grid.spacing = (1, 1, 1)
grid.origin = (0, 0, 0)

# CORRECCIÓN 3: VTK necesita el aplanamiento estricto en orden Fortran 'F' alineado al reshape
grid.cell_data["values"] = cubo2.flatten(order="F")

# Extraemos los voxels sólidos (valor = 1). Usamos un rango seguro [0.5, 1.5] para enteros de 8 bits
voxels_activos = grid.threshold([0.5, 1.5], scalars="values")

# Validamos que el umbral haya encontrado voxels activos antes de abrir la ventana
if voxels_activos.n_cells == 0:
    print("⚠️ ¡ERROR! No se encontraron voxels con valor 1. Revisa tu umbralización o la binarización.")
else:
    # Configuración estética del Plotter
    plotter = pv.Plotter(title="Microestructura Reconstruida mediante SVD")
    plotter.background_color = "white"  # Fondo blanco para que contraste mejor el cian
    
    # Añadir el volumen binarizado
    plotter.add_mesh(
        voxels_activos, 
        color="cyan", 
        show_edges=True,  
        edge_color="black",
        line_width=0.5,
        ambient=0.3,   # Un toque de luz ambiental para que no se vea plano
        smooth_shading=False  # Los voxels deben mantener sus bordes cúbicos definidos
    )

    # Decoraciones de la escena
    plotter.add_axes()
    plotter.show_grid(color="gray")
    
    print("Abriendo ventana gráfica...")
    plotter.show()