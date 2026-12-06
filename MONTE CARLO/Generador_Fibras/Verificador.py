import numpy as np
import matplotlib.pyplot as plt
import os

# # Configuracion
# N = 1000
# archivo = 'Fibras.bin'

# # Leer el binario
# # Usamos int32 porque detectamos que cada elemento pesa 4 bytes
# data = np.fromfile(archivo, dtype=np.int32).reshape(N, N)

# # Mostrar estadisticas basicas
# print(f"Matriz cargada de {N}x{N}")
# print(f"Fraccion de area de fibra: {np.mean(data) * 100:.5f}%")

# # Graficar
# plt.figure(figsize=(8, 8))
# plt.imshow(data, cmap='magma', origin='lower') 
# plt.title("Corte Perpendicular de Material Compuesto")
# plt.colorbar(label='Fase (1=Fibra, 0=Matriz)')
# # plt.savefig("grafica.pdf")
# plt.show()

# Repeticion
# --- CONFIGURACIÓN ---
N_original = 1000  # Resolución de la matriz C++ original
archivo = 'Fibras.bin'

# Definir cuántas veces repetir la imagen en cada dirección
# Ejemplo: (3, 3) creará un mosaico de 3x3 bloques (el original en el centro)
repeticiones = (3, 3) 

# --- LEER EL BINARIO ORIGINAL ---
if not os.path.exists(archivo):
    print(f"Error: El archivo {archivo} no existe.")
    exit()

try:
    # Leemos la matriz base
    data_base = np.fromfile(archivo, dtype=np.int32).reshape(N_original, N_original)
    print(f"Matriz base cargada de {N_original}x{N_original}")
except ValueError as e:
    print(f"Error de dimensiones al leer el binario: {e}")
    print("Asegúrate de que N_original coincida con el N_pixels de C++ y que el binario sea correcto.")
    exit()

# --- APLICAR EFECTO MOSAICO (TILING) ---
# np.tile toma la matriz base y la repite según la tupla 'repeticiones'
# Resultado será una matriz de (N*rep[0]) x (N*rep[1])
data_mosaico = np.tile(data_base, repeticiones)

N_final_filas, N_final_cols = data_mosaico.shape
print(f"Matriz expandida (mosaico) de {N_final_filas}x{N_final_cols}")

# --- ESTADÍSTICAS ---
# La fracción de área no cambia al repetir el patrón
fraccion_area = np.mean(data_base) * 100
print(f"Fracción de área de fibra (del patrón base): {fraccion_area:.5f}%")

# --- GRAFICAR LA IMAGEN EXPANDIDA ---
plt.figure(figsize=(12, 12)) # Aumentamos el tamaño de la figura para ver el mosaico

# Usamos 'data_mosaico' en lugar de 'data_base'
plt.imshow(data_mosaico, cmap='magma', origin='lower', interpolation='nearest') 

# Añadir líneas guía opcionales para marcar las divisiones del mosaico original
# (Ayuda a visualizar que es una repetición exacta)
for i in range(1, repeticiones[0]):
    plt.axhline(i * N_original - 0.5, color='white', linestyle='--', linewidth=0.5, alpha=0.5)
for j in range(1, repeticiones[1]):
    plt.axvline(j * N_original - 0.5, color='white', linestyle='--', linewidth=0.5, alpha=0.5)

plt.title(f"Mosaico Periódico de Material Compuesto ({repeticiones[0]}x{repeticiones[1]} repeticiones)")
plt.colorbar(label='Fase (1=Fibra, 0=Matriz)')
plt.xlabel("Píxeles (Expandido)")
plt.ylabel("Píxeles (Expandido)")

# Ajustar los límites para quitar espacios en blanco innecesarios
plt.tight_layout()

plt.savefig("grafica_mosaico2.png", dpi=300) # Recomendado PNG para alta resolución
# plt.show()