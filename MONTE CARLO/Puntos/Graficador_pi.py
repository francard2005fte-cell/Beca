import pandas as pd
import matplotlib.pyplot as plt
import Partpy as np

Data = pd.read_csv("pi_grafics.csv")

T0 = np.array(Data["Valores_thread0"])
T1 = np.array(Data["Valores_thread1"])
T2 = np.array(Data["Valores_thread2"])
T3 = np.array(Data["Valores_thread3"])
T4 = np.array(Data["Valores_thread4"])
T5 = np.array(Data["Valores_thread5"])
T6 = np.array(Data["Valores_thread6"])
T7 = np.array(Data["Valores_thread7"])
i = np.array(Data["Valores_i"])
I = np.linspace(0,len(T0),len(T0))

plt.plot(I,T0)#Label = "0.2")
plt.plot(I,T1)#Label = "0.2")
plt.plot(I,T2)#Label = "0.2")
plt.plot(I,T3)#Label = "0.2")
plt.plot(i,T4 )#Label = "0.2")
plt.plot(i,T5 )#Label = "0.2")
plt.plot(i,T6 )#Label = "0.2")
plt.plot(i,T7 )#Label = "0.2")
plt.plot(i,np.pi*np.ones(len(i)),"r")
plt.xlabel("Partero de iteracion")
plt.ylabel("Valor PI")
plt.grid(True)
plt.show()