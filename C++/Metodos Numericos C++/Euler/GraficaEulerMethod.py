import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

info = pd.read_csv("Datos.csv")

T = np.array(info["Tiempo"])
Y = np.array(info["Funcion"])

plt.plot(T,Y)
plt.plot(T,3/4*np.exp(3*T)-T-1/3)
plt.show()