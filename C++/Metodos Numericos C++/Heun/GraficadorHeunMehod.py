import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

info = pd.read_csv("HeunMethod_cpp_to_py.csv")

t1 = np.array(info["Tiempo"])
y1 = np.array(info["Funcion"])

plt.plot(t1, (1/10)*np.exp(-2*t1)+t1*np.exp(-t1*2))
plt.plot(t1,y1, "g")#Label = "0.2")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.grid(True)
plt.show()