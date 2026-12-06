import numpy as np
import matplotlib.pyplot as plt
"""
estimacion del volumen de un gas a cierta condicion con Vann der Walls
input:
P :presion [kPa]
T: temperatura [K]
R: cte gases ideals [L * kPa/(mol*K)]
V1: volumen inicial [L]
outpur:
V2: volumen final [L]

"""
P = 950
R = 8.3145
V1 = 1
a = 365.4
b = 0.04280
T = 300

list_V1 = []
list_V2 = []
def calc(f, V1, n = 5, E = 1.e-7):
    iter = 0
    for i in range(n):
        list_V1.append(V1)
        list_V2.append(Vol(V1))
        if abs(Vol(V1) - V1 /Vol(V1)) < E:
            iter = i+1
            return V1, Vol(V1)
        print (V1, Vol(V1))
        V1 = Vol(V1)
    iter = i + 1 
    return V1, Vol(V1), iter
            
def Vol(V1):
    return (R * T / (P + a /(V1**2))) + b

res = calc(Vol, V1)
print(res)

plt.plot(list_V1, list_V2, "-.")
plt.show()
