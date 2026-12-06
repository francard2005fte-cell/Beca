import numpy as np
import matplotlib.pyplot as plt
L1 = 60
L2 = 20
Lab = 20
Lbc = 40
Lcd = 50
Lde = 20
x = np.arange(-10, 10, 0.1)
y = np.arange(-10, 10, 0.1)
plt.plot(np.sin(x), Lbc * np.sin(y)/ Lcd)
plt.show()