import numpy as np
import matplotlib.pyplot as plt

# definir datos
L1 = 60
L2 = 20
Lab = 20
Lbc = 40
Ldc = 50
Lde = 20
F = 400 
M = 400 / 0.15
Lad = np.sqrt(L1**2 + L2**2)
Lbd = np.sqrt(Lab**2 + Lad **2)
# global th2, th1, th3, r
# definir variables; th1

# resolucion geometrica; encontrar forma de poner th3,2 en variable de th1
def theta(th1):
    # th1 = np.cos(Lbc**2 + Ldc**2 - Lab**2 - Lad**2 - 2 * Lbc * Ldc * np.cos(np.asin(Lbd * np.sin (th2) / Ldc))/ (-1) * 2 * Lab * Lad) + np.arctan(3)
    th2 = np.acos((Lab**2 + Lad**2 - 2 * Lab * Lad * np.cos(th1) - Ldc**2 + Lbc**2)/(2 * Lbd * Lbd)) + (np.pi - np.arctan(3) - np.asin(Lad * np.sin( th1 - np.arctan(1/3)/ Lab)))
    th3 = np.pi - np.arctan(3) - np.asin(Lad * np.sin(th1 - np.arctan(1/3))/Lab) - np.asin(Lbc * np.sin(th2) / Ldc)
    return th2, th3

def relacion(th1):

    r = (Lde * np.sin(25*np.pi/180)*np.sin(th3) + Lde * np.cos(25*np.pi/180) * np.cos(th3)) * (Lab * (np.sin(th1) * np.cos(th2) - np.cos(th1) * np.sin(th2)))/np.sin(th1 + 90 * np.pi/180 - th3)   
    return r

y = []
list_FM = []
list_th1 = []
list_th2 = []
list_th3 = []
for th1 in np.linspace(3.15, 3.17, 10000):
        if abs((Lab**2 + Lad**2 - 2 * Lab * Lad * np.cos(th1) - Ldc**2 + Lbc**2)/(2 * Lbd * Lbd)) <= 1 and abs(Lad * np.sin(th1 - np.arctan(1/3))/Lab) <= 1 and abs(Lad * np.sin( th1 - np.arctan(1/3)/ Lab)) <= 1  :
            th2, th3 = theta(th1)
            list_th1.append(th1)
            list_th2.append(th2)
            list_th3.append(th3)
            r = relacion(th1)
            list_FM.append(1/r)
            y.append(0.15)
            if 0.14 < 1/r < 0.16 :
                print (f"theta 1 = {th1 * 180 / np.pi}, relacion F/M = {1/r}")

print(len(list_FM))
plt.plot(list_th1, list_FM, "g.")
plt.plot(list_th1, y,"b-")
plt.xlabel("Theta 1")
plt.ylabel("relacion F / M")
plt.show()
        







            