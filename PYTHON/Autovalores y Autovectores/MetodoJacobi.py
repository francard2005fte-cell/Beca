import numpy as np

def Jacobi(A, epsilon = 1.e-7, maxit = 100):
    """
    Resolucion numerica de autovalores y autovectores mediante metodo de Jacobi
    
    Input
    :param A: Matriz a resolver (n x n)
    :param epsilon: Tolerancia
    
    Output:
    :param D: Matriz diagonal (n x n)
    :param V: Matriz de autovectores (n x n)
    """
    n = len(A[0,:])
    D = A.copy()
    V = np.identity(n)
    
    iter = 0
    # Restringe iteraciones
    while iter <= maxit:
        iter += 1
        # Seleccion de a(pq) siendo el maximo por debajo de la diagonal para reducir a 0
        p = 0 ; q = 0 ; a_max = 0
        for i in range(n-1):
            for j in range(i+1,n):
                if abs(D[j,i]) >= a_max:
                    p = i ; q = j ; a_max = abs(D[j,i])
                    
        # Condicion para finalizar
        if a_max <= epsilon:
            break
        
        theta = (-D[p,p] + D[q,q])/(2*D[q,p])
        t = np.sign(theta)/(abs(theta)+(theta**2+1)**(1/2))
        c = 1/(t**2+1)**(1/2)
        s = c*t
        
        # Matriz de rotacion
        R = np.identity(n) ; R[p,p] = c ; R[q,q] = c ; R[q,p] = -s ; R[p,q] = s
        
        #Primera rotacion B = R'*A
        for k in range(n):
            if k != p and k != q:
                dkp = D[k,p]
                dkq = D[k,q]

                D[k,p] = c*dkp - s*dkq
                D[p,k] = D[k,p] 
                
                D[k,q] = s*dkp + c*dkq
                D[q,k] = D[k,q]
        
        # Actualiza diagonal
        app = D[p,p]
        aqq = D[q,q]
        apq = D[p,q]
        
        # Multiplicacion B * R
        D[p,p] = c**2*app - 2*c*s*apq + s**2*aqq
        D[q,q] = s**2*app + 2*c*s*apq + c**2*aqq
        D[q,p] = 0
        D[p,q] = 0   
        
        for k in range(n):
            vkp = V[k,p]
            vkq = V[k,q]
            
            V[p,k] = c*vkp - s*vkq
            V[q,k] = s*vkp + c*vkq
    Autovalores = np.zeros(n)
    for i in range(n):
        Autovalores[i] = D[i,i]
    return Autovalores, V
        
# Ejercicios 1 a,b,c,d
# A = np.array([[4,3,2,1],
#               [3,4,3,2],
#               [2,3,4,3],
#               [1,2,3,4]], dtype=float)  
N = 40
A = np.zeros((N,N))
for j in range(N):
    for i in range(N):
        if i == j:  A[j,i] =np.cos(np.sin(i+j)) 
            #A[j,i] = i+j
        else: A[j,i] = i+i*j+j
        #i*j        
    
AutoValores, AutoVectores = Jacobi(A)

N = len(AutoValores)
for i in range(N):
    print(f"Autovalor {i+1} = {AutoValores[i]}, AutoVector {i+1} = {AutoVectores[i]} \n")
    
                
    