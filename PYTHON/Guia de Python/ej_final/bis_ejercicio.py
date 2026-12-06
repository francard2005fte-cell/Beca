import numpy as np
import matplotlib.pyplot as plt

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
def bis(f,x1,x2,n=220):
    xmid = 0.
    print(f"function {f(x1)}")
    print(type (f(x1)))
    if f(x1) * f(x2) > 0:
        print("error, dos positivos o negativos")
    for i in range(n):
        xmid = (x1 + x2)/2
        if f(xmid) * f(x1) < 0:
            x1 = xmid
            print("x1")
        else:
            x2 = xmid  
            print("x2")
        
    return xmid

def f(x):
    print(x)
    th2 = np.acos((Lab**2 + Lad**2 - 2 * Lab * Lad * np.cos(x) - Ldc**2 + Lbc**2)/(2 * Lbd * Lbd)) + (np.pi - np.arctan(3.) - np.asin(Lad * np.sin( x - np.arctan(1/3)/ Lab)))
    th3 = np.pi - np.arctan(3) - np.asin(Lad * np.sin(x- np.arctan(1/3))/Lab) - np.asin(Lbc * np.sin(th2) / Ldc)
    print (th2)
    return (((Lde * np.sin(25*np.pi/180)*np.sin(th3) + Lde * np.cos(25*np.pi/180) * np.cos(th3)) * (Lab * (np.sin(x) * np.cos(th2) - np.cos(x) * np.sin(th2)))/np.sin(x + 90 * np.pi/180 - th3))**(-1)) - 1/ 0.15

# ((Lab * np.cos(x - Lbc * np.cos (th2) + L1)/Ldc)**2) + ((Lab * np.sin(x + Lbc * np.sin (th2) - L2)/Ldc)**2.) - 1. + ((Lde * np.sin(25*np.pi/180)*np.sin(th3) + Lde * np.cos(25*np.pi/180) * np.cos(th3)) * (Lab * (np.sin(x) * np.cos(th2) - np.cos(x) * np.sin(th2)))/np.sin(x + 90 * np.pi/180 - th3) - 1/0.15)


x1 = 3.164645 ; x2 = 3.165
theta = bis(f,x1,x2)


list_f = []
list_x = []
for x in np.linspace(x1, x2, 10000):
    list_f.append(f(x))
    list_x.append(x)

plt.plot(list_x, list_f, ".")
plt.show()

print(f"theta 1 = {theta * 180. / np.pi}")

