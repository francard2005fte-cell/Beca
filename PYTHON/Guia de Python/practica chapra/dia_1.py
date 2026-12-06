# # Programá una función que devuelva la hipotenusa entre dos puntos.
import numpy as np

def hipotenusa(x,y):
    h = np.sqrt(x**2 + y**2) 
    return h   
x = float(input("cargue un cateto"))
y = float(input("cargue el otro cateto"))
print(f"hipotenusa = {hipotenusa(x,y)}")


# Programá una función que convierta grados ↔ radianes.
def grad_to_rad(a):
    return a*np.pi/180
a = float(input("ingrese angulo en grados: "))
print(f"hupotenusa = {grad_to_rad(a)}")


# Graficá el coseno entre 0 y 180°.
import matplotlib.pyplot as plt
x = np.arange(0, np.pi, 0.001)
a = np.cos(x)
plt.plot(x, a, ".")
plt.show()