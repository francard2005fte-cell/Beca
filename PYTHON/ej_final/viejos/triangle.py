import numpy as np
import matplotlib.pyplot as plt

tht1 = 40
tht2 = 30
tht3 = 80
# tht1 = float(input("ingrese tht1"))
# tht2 = float(input("ingrese tht2"))
# tht3 = float(input("ingrese tht3"))
# L1 = 60
# L2 = 20
# l = np.array([np.sqrt((60**2)+(20**2)),18.73])

# a = np.array([20, tht1])
# b = np.array([40, tht2])
# c = np.array([50, tht3])


x = lambda l, tht : l * np.cos(tht * np.pi / 180)
y = lambda l, tht : l * np.sin(tht * np.pi / 180)
# T = np.array([x, y])


A = (x(20, tht1) , y(20, tht1))
B = (x(40, tht2) , y(40, tht2))
C = (x(50, tht3) , y(50, tht3))

plt.figure(figsize= (5, 5))

plt.bar("A")
plt.bar("B")
plt.bar("C")
plt.polar("a")
plt.polar("b")
plt.polar("c")
plt.xlim (0,100)
plt.ylim (0,100)
plt.ylabel("Y")
plt.xlabel("X")
plt.show()



    