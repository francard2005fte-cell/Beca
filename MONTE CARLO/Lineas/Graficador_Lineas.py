import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

Data = pd.read_csv("pi_Lineas.csv")

def Pi_Eliminando():
    x0 = np.array(Data["Punto0_x"])
    y0 = np.array(Data["Punto0_y"])
    x1 = np.array(Data["Punto1_x"])
    y1 = np.array(Data["Punto1_y"])
    i = np.array(Data["Iteracion"])
    I = np.linspace(0,len(i),len(i))

    plt.scatter(x0, y0, color='orange', zorder=1, label='Puntos de origen')
    # Grafica lineas
    for j in range(len(x0)):
        x_coords = [x0[j], x1[j]]
        y_coords = [y0[j], y1[j]]
        
        # Solo le ponemos 'label' a la primera iteración
        if j == 0 and x0[j] != 0 and y0[j] != 0 and x1[j] != 0 and y1[j] != 0 :
            plt.plot(x_coords, y_coords, color='blue', linewidth=1, linestyle='-')
        else:
            plt.plot(x_coords, y_coords, color='blue', linewidth=1, linestyle='-')

    # Cuadrado
    x_cuadrado = [-1,  1, 1, -1, -1]
    y_cuadrado = [-1, -1, 1,  1, -1]
    plt.plot(x_cuadrado, y_cuadrado, color='black', linewidth=2)

    # Circunferencia
    angulos = np.linspace(0, 2 * np.pi, 100)
    x_circulo = np.cos(angulos)
    y_circulo = np.sin(angulos)
    plt.plot(x_circulo, y_circulo, color='red', linewidth=2)

    # plt.plot(i,np.pi*np.ones(len(i)),"r")
    plt.xlabel("Partero de iteracion")
    plt.ylabel("Valor PI")

    return

def Pi_Variando_L():

    Pi = np.array(Data["Valores_PI"])
    L = np.array(Data["Valores_L"])

    plt.plot (L, Pi)
    plt.xlabel("Valores Longitud")
    plt.ylabel("Valores PI")

def Pi_S3():

    Phi = np.array(Data["Valores_PI"])
    Theta = np.array(Data["Valores_L"])

    plt.plot (Theta, Phi)
    plt.xlabel("Valores Theta")
    plt.ylabel("Valores PHI")

Pi_S3()
plt.grid(True)
plt.axis('equal')
# plt.legend()
plt.show()

# plt.plot(I,T0)#Label = "0.2")
# plt.plot(I,T1)#Label = "0.2")
# plt.plot(I,T2)#Label = "0.2")
# plt.plot(I,T3)#Label = "0.2")


