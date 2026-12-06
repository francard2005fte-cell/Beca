import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

info = pd.read_csv("RK4SE_cpp_to_py.csv")

t1 = np.array(info["Tiempo"])
x1 = np.array(info["Funcion1"])
y1 = np.array(info["Funcion2"])


plt.plot(t1,y1, "g")#Label = "0.2")
plt.plot(t1,x1)#Label = "0.2")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.grid(True)
plt.show()