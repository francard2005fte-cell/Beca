import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

info = pd.read_csv("RK4_cpp_to_py.csv")

t1 = np.array(info["Tiempo"])
y1 = np.array(info["Funcion"])

plt.plot(t1,4/3*np.exp(3*t1)-t1-1/3,"r")
plt.plot(t1,y1, "g")#Label = "0.2")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.grid(True)
plt.show()