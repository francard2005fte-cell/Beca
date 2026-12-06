import numpy as np

x1 = 3; y1 = 1
x2 = 7; y2 = 4
x3 = 6; y3 = 6

Te = [30.0, 50.0, 85.0]
Tc = 1.5

J = np.array([[x1 - x3, y1 - y3],
            [x2 - x3, y2 - y3]])

B = 1 / np.linalg.det(J) * np.array([[y2-y3, y3-y1, y1-y2],[x3-x2, x1-x3, x2-x1]])

qx = -Tc * (B[0,:] @ Te)
qy = -Tc * (B[1,:] @ Te)

Le = np.sqrt((6-7)**2 + (6-4)**2)
s = np.array([[(6-7)/Le], [(6-4)/Le]])

theta = -np.pi/2
R = np.array([[np.cos(theta), -np.sin(theta)],
            [np.sin(theta), np.cos(theta)]])

n = R @ s

q = np.array([qx, qy]) @ n[:]

print(f"qx = {qx}, qy = {qy}, q = {q}")