import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

info = pd.read_csv("DiferenciasFinitas.csv")

x = info["Funcion"]
t = info["Tiempo"]

C1 = 0.4860896526
C2 = -1.25
yp = -t**2 + 2*t*np.arctan(t) + 0.5*(t**2 - 1)*np.log(1 + t**2)
y = C1*t + C2*(t**2 - 1) + yp

plt.plot(t,x,label="Aproximacion")
plt.plot(t,y,label="Funcion exacta")
plt.grid()
plt.legend()
plt.xlabel("Tiempo")
plt.ylabel("X")
plt.show()