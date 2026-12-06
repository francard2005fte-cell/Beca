# %%
import matplotlib.pyplot as plt
import numpy as np

def Normal(x, mu, sigma):
    p = 1/np.sqrt(2 * np.pi * sigma**2)
    return p * np.exp(-0.5 * (x - mu)**2 / sigma**2)

x = np.arange(-7, 7, 0.01)

params = [(0,1), (0,2), (3,1)]
# Configuramos el tamaño de la figura primero
plt.figure(figsize=(4.5, 2.5))

# Graficamos cada curva en un bucle asignándole su etiqueta
for mu, sigma in params:
    plt.plot(x, Normal(x, mu, sigma), label=f'mean {mu}, std {sigma}')

# Configuramos los ejes y la leyenda por separado
plt.xlabel("x")
plt.ylabel("p(x)")
plt.legend()
plt.grid(True) # Opcional, ayuda a ver los mínimos y medias
plt.show()