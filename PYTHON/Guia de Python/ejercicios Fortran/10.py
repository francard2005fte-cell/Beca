import random
import numpy as np
i = int(input("ingresa el numero de filas"))
j = int(input("ingresa el numero de columnas"))
def C(i,j):
    C = np.zeros((i,j))
    A = np.zeros(i)
    B = np.zeros(j) 
    for m in range(i):
        A[m] = random.randint(1,1000)
    for n in range(j):
            B[n] = random.randint(1,1000)
    for m in range(i):
        for n in range(j):
                C[m, n] = A[m] * B[n]
    print (C)
C(i,j)