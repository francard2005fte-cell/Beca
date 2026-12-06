import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from sympy import Symbol, Matrix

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
F = [400 * np.cos(25. * np.pi / 180.), 400 * np.sin(25. * np.pi / 180.)]
M = 400 / 0.15
d = np.sqrt(L1**2 + L2**2)
f = np.sqrt(a**2 + d **2)
gamma = 20 * np.pi / 180
p = 25

#posicicones A, D
x0 = (0,0)
xd = (d, 0)

N = 361
xP = np.zeros((2, N))
xB = np.zeros((2, N))
xC = np.zeros((2, N))
xE = np.zeros((2, N))
theta1 = np.zeros(N)
theta2 = np.zeros(N)
theta3 = np.zeros(N)


Z2 = np.zeros(2) ; Z21 = np.zeros(2,1) ; np.zeros(1,2), U = np.eye(2)
x_bar1 = [a/2, 0]
x_bar2 = [b/2, 0]
x_bar3 = [c/2, 0]



def normalizer(theta):
    e = np.array([np.cos(theta), sp.sin(theta)])
    n = np.array([-np.sin(theta), sp.cos(theta)])
    return e,n

def findpos(A, L, e):
    return A + L * e

def derivada(f, theta):
    r = sp.symbols("r")
    B = sp.symbols("B")
    derivada_phi = sp.diff(f, theta)
    derivada_eq_r = sp.diff(f, r)
    derivada_eq_B = sp.diff(f, B)
    return derivada_phi

def momento(x, F, theta):
    return (x[0] * F[1] - x[1] * F[0])

def prodpunto(A, B):
    return A[0]*B[0] + A[1]*B[1]

def rad(theta):
    return theta * np.pi/180

F = [400 * np.cos(rad(25)), 400 * np.sin(rad(25))]

def LinkGc(a, c, )

def sistem(t1, Ea = 1.e-6):
    # t2 = np.pi ; t3 = 0      #Puntos iniciales
    t2 = np.pi/4; t3 = np.pi/2 ; B = 100
    # B = [100. * np.cos(t2), 100. * np.sin(t2)] #Newtons
    B = 400

    for i in range(N):
        theta1[i] = rad(118) + (i - 1) * (rad(4)) / (N-1)

        # Normaliza el angulo en versores
        (e1, n1) = normalizer(theta1[i])
        (e2, n2) = normalizer(t2)
        (e3, n3) = normalizer(t3)
        (eBP, nBP) = normalizer(t2 + gamma)

        # Define la posicion de los puntos B, C, P

        phi = np.zeros(2)
        for j in range(5):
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

        xB[:, i] = findpos(x0, a, e1)
        xC[:, i] = findpos(xd, d, e3)
        xP[:, i] = findpos(xB[:, i], p, eBP)
        xE[:, i] = findpos(xd, e, e3)

        #Resolucion de estatica del sistema


            
    return xB, xC, xP, xE, r, t1


xB, xC, xP, xE, r, t1= sistem(120. * np.pi / 180.)
iTheta = 120 * np.pi / 180
print(theta1)
print(r)

plt.subplot(3, 2, 4)
plt.plot(xB[0,:], xB[1,:], color="gray")
plt.plot(xC[0,:], xC[1,:], color="g")
plt.plot(xP[0,:], xP[1,:], color="blue")
plt.plot(xE[0,:], xE[1,:], color="y")

plt.axis('equal')
plt.xlabel("x [cm]")
plt.ylabel("y [cm]")
plt.grid(True)


#Grafico theta1 vs r
plt.subplot(1, 2, 1)
plt.plot(r, theta1, color="g")
# plt.plot(xE[0,:], xE[1,:], color="y")


plt.axis('equal')
plt.xlabel("theta 1 [rads]")
plt.ylabel("F / M")
plt.grid(True)
plt.show()


        




