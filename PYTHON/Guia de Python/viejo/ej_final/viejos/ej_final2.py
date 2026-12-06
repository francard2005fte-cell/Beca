import math
import numpy as np
L1 = 60.0
L2 = 20.0
Lab = 20.0
Lbc = 40.0
Ldc = 50.0
Lde = 20.0

def theta(F, r):
    """
    Calculo del sistema en equilibrio a cierto theta con F y F/M definidos
    """
    # tht1 = int
    # tht2 = int
    # tht3 = int
    a = F // r
    # while con condicion necesaria de equilibrio (hay que resolver el sistema y dejar todo en variable tht1)
    while M != a:
        math.sin(tht2) == (L1 - Ldc* math.sin (tht3*math.pi/180) + Lab* math.cos(tht1*math.pi/180))/Lbc
        math.cos(tht2) == (L2 + Ldc* math.cos (tht3*math.pi/180) - Lab* math.sin(tht1*math.pi/180))/Lbc
        for tht1 in np.arange(0.001, math.pi, 0.01):
                    print(f"tht1¨{tht1}; \n theta2{tht2};\n theta3{tht3}")
                    M == (Lde*F*(math.sin(25*math.pi/180)*math.sin(tht3*math.pi/180)+ math.cos(25*math.pi/180)* math.sin(tht3*math.pi/180))* Lab * (math.sin(tht1*math.pi/180)*math.cos(tht2*math.pi/180))- math.cos(tht1*math.pi/180) * math.sin(tht2*math.pi/180))/(math.sin((tht1 + (math.pi/2)- tht3)*math.pi/180))
    return tht1, tht2, tht3

F = float(input("Ingrese el valor de F: "))
r = float(input("Ingrese relacion de F/M: ")) 
print(theta(F, r))
    #  a = np.array([Lab,tht1])
    #  b = np.array([Lbc,tht2])
    #  c = np.array([Ldc,tht3])
    #  l = np.array([math.sqrt((L1**2)+(L2**2)),18.73])
    #  a + b = c + l
    # for tht1 in 0 : math.pi:
    # a + b == c + l
