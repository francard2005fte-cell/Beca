import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from sympy import symbols, Matrix

L1 = 60
L2 = 20
a = 20   
b = 40        
c = 50  
e = 20      
F = Matrix([400 * np.cos(25. * np.pi / 180.), 400 * np.sin(25. * np.pi / 180.), 0])
M = 400 / 0.15
d = np.sqrt(L1**2 + L2**2)
f = np.sqrt(a**2 + d **2)
gamma = 20 * np.pi / 180
p = 25
t3 = np.pi

def momento(theta, L):
    l = Matrix([L * np.cos(theta),L * np.sin(theta), 0])
    r = F.cross(l)[2]
    print (r)
    return  r
res = momento(t3 - 25 * np.pi/ 180, e)
print(res)
