import numpy as np
import matplotlib.pyplot as plt

# Configuracion
N = 1000
archivo = 'Fibras.bin'

# Leer el binario
# Usamos int32 porque detectamos que cada elemento pesa 4 bytes
data = np.fromfile(archivo, dtype=np.int32).reshape(N, N)

# Mostrar estadisticas basicas
print(f"Matriz cargada de {N}x{N}")
print(f"Fraccion de area de fibra: {np.mean(data) * 100:.5f}%")

# Graficar
plt.figure(figsize=(8, 8))
plt.imshow(data, cmap='magma', origin='lower') 
plt.title("Corte Perpendicular de Material Compuesto")
plt.colorbar(label='Fase (1=Fibra, 0=Matriz)')
# plt.savefig("grafica.pdf")
plt.show()