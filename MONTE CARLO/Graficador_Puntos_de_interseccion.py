import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Cargamos los datos
Datos = pd.read_csv("Puntos.csv")

# Limpiamos los datos para evitar errores de tamaños diferentes o NaNs
# Nota: Asegúrate de que los nombres de las columnas no tengan espacios extra al principio
X = Datos["ValoresX"].dropna()
Y = Datos["ValoresY"].dropna()

# Graficamos la nube de puntos de la intersección (S2/S3)
plt.plot(X, Y, "r.", markersize=1, alpha=0.5, label="Puntos Intersección")

# Graficamos los centros de las partículas originales
# Usamos [0] para tomar solo el primer valor si el CSV repitió el centro en cada fila
plt.scatter(Datos["P_1.X"].iloc[0], Datos["P_1.Y"].iloc[0], 
            color="yellow", edgecolors="black", s=100, label="Centro P1")

plt.scatter(Datos["P_2.X"].iloc[0], Datos["P_2.Y"].iloc[0], 
            color="green", edgecolors="black", s=100, label="Centro P2")

# Graficamos el Centroide calculado por tu función de C++
plt.scatter(Datos[" ValoresCentroideX"].iloc[0], Datos[" ValorCentroideY"].iloc[0], 
            color="blue", marker="x", s=150, zorder=10, label="Centroide Calculado")

# Estética del gráfico
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.title("Visualización de Intersección y Centroide (Monte Carlo)")
plt.xlabel("Coordenada X")
plt.ylabel("Coordenada Y")

# Para que el círculo/elipse no se vea deformado
plt.axis('equal') 

plt.show()