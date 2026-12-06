import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("EcuacionEliptica.csv", header = None)
Solucion = df.values
x1 = 0; x2=1.5; y1 = 0; y2 = 1.5;

# 'origin=upper' para que coincida con la matriz (fila 0 arriba)
plt.imshow(Solucion, extent=[x1, x2, y2, y1], cmap='inferno', interpolation='bilinear')
plt.colorbar(label='Temperatura U(x,y)')
plt.title(f"Solución Ecuación de Laplace (SOR)")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")

# Agregamos curvas de nivel (contour) para ver mejor
plt.contour(np.linspace(x1, x2, Solucion.shape[1]), 
            np.linspace(y1, y2, Solucion.shape[0])[::-1], # Invertimos Y para plot
            Solucion, colors='white', alpha=0.3)

plt.show()