import numpy as np
import matplotlib.pyplot as np

d = {"L1": 60, "L2":20, "Lab":20, "Lbc":40, "Ldc":50, "Lde":20, "F":400, "r":0.15}
# (tht1, tht2, tht3, M, B, Dx, Dy) = (float, float, float, float, float, float)
global tht3, M, B, Dx, Dy, tht1, tht2

# def theta(tht1, tht2, tht3):

B = np.sqrt(Bx**2 + By**2)
R = np.array([Bx, By], [Dx, Dy], [fx, fy])
fx = 400*np.cos(25*np.pi/180)
fy = 400*np.sin(25*np.pi/180)
Bx = B * np.cos(tht2)
By = B * np.sin(tht2)


# Ecuaciones D
Dx - Bx - fx == 0
Dy + By - fy == 0
fx * d["Lde"] * np.cos(tht3) + fy * d["Lde"] * np.sin(tht3) - B * np.sin(tht1 + np.pi/2 + tht3) * d["Ldc"] == 0
# Ecuaciones A:
B * np.sin(tht2) * d["Lab"] - M == 0
M != d["F"]/d["r"]
    
print(f"tht1: {tht1}; tht2: {tht2}; tht3: {tht3}; M: {M}; B: {B}; Dx: {Dx}; Dy: {Dy}")







# def static(tht1, M):
#     while M != d["F"]/d["r"]:
#         for tht1 in (0.1,math.pi):
#             M == (Lde*F*(math.sin(25*math.pi/180)*math.sin(tht3*math.pi/180)+ math.cos(25*math.pi/180)* math.sin(tht3*math.pi/180))* Lab * (math.sin(tht1*math.pi/180)*math.cos(tht2*math.pi/180))- math.cos(tht1*math.pi/180) * math.sin(tht2*math.pi/180))/(math.sin((tht1 + (math.pi/2)- tht3)*math.pi/180))
#     return tht1, M
# print(static(tht1, M))





    # a = np.array(d["Lab"], tht1)
    # b = np.array(d["Lbc"], tht2)
    # c = np.array(d["Ldc"], tht3)
    # l_mod = math.sqrt(d["L1"]**2)+(d["L2"]**2)
    # l = np.array(l_mod,18.73)


# ecuaciones por suma vectores
    # (-d["Lab"] * np.cos(tht1)) + (d["Lbc"]*np.cos(tht2)) == (d["Ldc"]*np.sin(tht3)) + d["L1"]
# (d["Lab"]*np.sin(tht1)) + (d["Lbc"]*np.sin(tht2)) == (d["Ldc"]*np.cos(tht3)) + d["L2"]]