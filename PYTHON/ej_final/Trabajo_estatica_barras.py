import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

""""
Resolucion ejercicio fourbars linkage con metodo Newton-Raphson multidimencional space
input;
th1; angulo x, AB
th3; angulo y, CD
F; Fuerza
M; Momento
Lij; longitudes barras
output;
r; relacion
tht; angulo aproximado
"""

L1 = 60
L2 = 20
a = 20   
b = 40        
c = 50  
e = 20      
F = 400 
M = 400 / 0.15
d = np.sqrt(L1**2 + L2**2)
f = np.sqrt(a**2 + d **2)
gamma = 20 * np.pi / 180
p = 25

#posicicones A, D
x0 = (0,0)
v0 = (0,0)
a0 = (0,0)
xd = (d, 0)

N = 361
xP = np.zeros((2, N))
xB = np.zeros((2, N))
xC = np.zeros((2, N))
theta1 = np.zeros(N)
theta2 = np.zeros(N)
theta3 = np.zeros(N)
r = np.zeros(N)

def normalizer(theta):
    e = np.array([np.cos(theta), np.sin(theta)])
    n = np.array([-np.sin(theta), np.cos(theta)])
    return e,n

def findpos(A, L, e):
    return A + L * e

def sistem(t1, Ea = 1.e-6):
    # t2 = np.pi ; t3 = 0      #Puntos iniciales
    t2 = np.pi/4; t3 = np.pi/2
    for i in range(N):
        theta1[i] = (i - 1) * (2 * np.pi) / (N-1)

        # Normaliza el angulo en versores
        (e1, n1) = normalizer(theta1[i])
        (e2, n2) = normalizer(t2)
        (e3, n3) = normalizer(t3)
        (eBP, nBP) = normalizer(t2 + gamma)

        # Define la posicion de los puntos B, C, P

        phi = np.zeros(2)
        for j in range(7):
            phi[0] = a * np.cos(theta1[i]) + b*np.cos(t2) - c*np.cos(t3) - d
            phi[1] = a * np.sin(theta1[i]) + b*np.sin(t2) - c*np.sin(t3)
            if np.linalg.norm(phi) < Ea:
                theta2[i] = t2
                theta3[i] = t3

            J = [
                [-b*np.sin(t2), c*np.sin(t3)],
                [b*np.cos(t2), -c*np.cos(t3)]
            ]

            delta = np.linalg.solve(J, phi)
            t2 = t2 - delta[0]
            t3 = t3 - delta[1]
            
        theta2[i] = t2
        theta3[i] = t3
        r[i] = c*np.sin(np.pi-t3+t2)/(a*np.sin(t1-t2)*e*np.sin(t3-25*np.pi/180+np.tan(L1/L2)))

        xB[:, i] = findpos(x0, a, e1)
        xC[:, i] = findpos(xd, d, e3)
        xP[:, i] = findpos(xB[:, i], p, eBP)
    return xB, xC, xP

xB, xC, xP = sistem(120 * np.pi / 180)
iTheta = 120 * np.pi / 180
plt.plot(xB[0,:], xB[1,:], color="gray")
plt.plot(xC[0,:], xC[1,:], color="g")
plt.plot(xP[0,:], xP[1,:], color="blue")
Y =[0.15]*len(theta1)
plt.plot(theta1,r)
plt.plot(theta1,Y)
plt.axis('equal')
plt.xlabel("x [cm]")
plt.ylabel("y [cm]")
plt.grid(True)
plt.show()


        




