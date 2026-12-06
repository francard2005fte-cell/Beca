import numpy as np
import matplotlib.pyplot as plt
"""
Metodo de resolucion de ecuaciones diferenciales de la forma y" = p(t)x' + q(t)x + r(t) por metodo de disparo lineal aplocando RK4
x = x(t) 
y = dx/dt
"""
def p(t):
    return (2*t)/(1+t**2)
def q(t):
    return -2/(1+t**2)
def r(t):
    return 1

#sistema para cada sistema de ecuaciones u,v donde du/dt = dv/dt = y
def Derivada_uv_t(t,x,y):
    return y

def Derivada2_u_t(t,x,y):
    return p(t)*y+q(t)*x+r(t)

def Derivada2_v_t(t,x,y):
    return p(t)*y+q(t)*x


def DisparoLineal(f,g,a,b,x0,y0,M):
    h = (b-a)/M
    F = np.zeros(M+1)     ; F[0] = x0    #Conjunto dx/dt
    G = np.zeros(M+1)     ; G[0] = y0          #Conjunto dy/dt con cond iniciales
    T = np.linspace(a,b,M+1)                                #Subintervalos de tiempo
    for i in range(M):
        f1 = h*f(T[i],F[i],G[i])
        g1 = h*g(T[i],F[i],G[i])
        f2 = h*f(T[i]+h/2, F[i]+f1/2, G[i]+g1/2)
        g2 = h*g(T[i]+h/2, F[i]+f1/2, G[i]+g1/2)
        f3 = h*f(T[i]+h/2, F[i]+f2/2, G[i]+g2/2)
        g3 = h*g(T[i]+h/2, F[i]+f2/2, G[i]+g2/2)
        f4 = h*f(T[i]+h, F[i]+f3, G[i]+g3)
        g4 = h*g(T[i]+h, F[i]+f3, G[i]+g3)
        F[i+1] = F[i]+(f1+2*f2+2*f3+f4)/6
        G[i+1] = G[i]+(g1+2*g2+2*g3+g4)/6
    
    return T, F, G

a = 0
b = 4
alpha = 1.25
beta = -0.95
M=40

t, u, up = DisparoLineal(Derivada_uv_t, Derivada2_u_t,a,b,alpha,0,M)    
t, v, vp = DisparoLineal(Derivada_uv_t, Derivada2_v_t,a,b,0,1,M) 

C = (beta - u[-1])/v[-1]

x = u + C*v

plt.plot(t,x,label=("x(t)"))
plt.plot(t,u,"g",label=("u"))
plt.plot(t,C*v,"r",label=("v"))
plt.xlabel("Tiempo")
plt.ylabel("X")
plt.legend()
plt.grid()
plt.show()

