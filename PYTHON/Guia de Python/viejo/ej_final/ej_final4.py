import numpy as np
import matplotlib as plt

# definir datos
L1 = 60
L2 = 20
Lab = 20
Lbc = 40
Ldc = 50
Lde = 20
F = 400 
M = 400 / 0.15
global th2, th3
# definir variables; th1

# resolucion geometrica; encontrar forma de poner th3,2 en variable de th1
def theta(th2, th3):
    th1 = (np.asin(L2 + Ldc * np.cos(th3) - Lbc * np.sin (th2)) + np.acos(Lbc * np.cos(th2) - L1 + Ldc * np.sin(th3)))/2
    return th1

f = open("th1.txt", "w")
g = open("th2.txt", "w")
h = open("th3.txt", "w")
for th2 in np.linspace(0.01, np.pi, 1000):
    for th3 in np.linspace(0.01, np.pi/2, 1000):
        print(f" {th2}, {th3}")
        if abs(L2 + Ldc * np.cos(th3) - Lbc * np.sin (th2)) <= 1 and abs(Lbc * np.cos(th2) - L1 + Ldc * np.sin(th3)) <= 1:
            theta(th2, th3)
            f.write(f"{theta(th2, th3)}\n")
            g.write(f" {th2}\n")
            h.write(f" {th3}\n")
            
f.close()
h.close()
g.close()


# resolucion sistema ecuaciones de estatica


def static(th1, th2, th3):

    # B = np.sqrt(Bx**2 + By**2)
    # R = np.array([Bx, By], [Dx, Dy], [fx, fy])
    fx = 400*np.cos(25*np.pi/180)
    fy = 400*np.sin(25*np.pi/180)



    # Ecuaciones D

    B = (fx * Lde * np.cos(th3) + fy * Lde * np.sin(th3)) / (np.sin(th1 + np.pi/2 + th3) * Ldc)
    Bx = B * np.cos(th2)
    By = B * np.sin(th2)
    Dx = Bx + fx
    Dy = - By + fy
    # Ecuaciones A:
    M = B * np.sin(th2) * Lab
    return M, Dx, Dy, B, th1, th2, th3



# tanteo    
f = open("th1.txt", "r")
g = open("th2.txt", "r")
h = open("th3.txt", "r")

for th1 in f.readlines():
    for th2 in g.readlines():
        for th3 in h.readlines():
            static(th1, th2, th3)
            if M == 0.15:
                print (f"th1 = {th1}, th2 = {th2}, th3 = {th3}")
f.close()
h.close()
g.close()

            

                

