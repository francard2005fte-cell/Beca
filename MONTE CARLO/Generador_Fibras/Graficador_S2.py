import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Carga de datos
datos = pd.read_csv("Datos2.csv")

# Extracción de columnas
longitudes = datos["Longitudes"].values
phi = datos["Phi_Cuadrado"].values

# Configuración del gráfico
plt.figure(figsize=(8, 5))
plt.plot(longitudes, phi, marker='o', linestyle='-', color='b', label='$\Phi^2$')

# Etiquetas y Estilo
plt.title("Relación entre Longitudes y $\Phi^2$")
plt.xlabel("Longitudes")
plt.ylabel("$\Phi^2$")
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

plt.show()
# plt.savefig("grafica2.pdf")