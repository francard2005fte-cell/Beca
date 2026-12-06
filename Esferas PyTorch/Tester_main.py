import pandas as pd
import numpy as np
import subprocess
from include.Analisis_S import S2_Unidirec, S3_Undirec
from graficos.Graficador_Box import Grafic_Box


Radio = 10
Lado = 100
N_Pixels_Diametro = 110 # R = 5; Limite 70
Pixeles_max = int(round(N_Pixels_Diametro*Lado/(2*Radio)))
print(Pixeles_max)
# Cantidad de pixeles
Pixeles = np.linspace((Pixeles_max), Pixeles_max, 1, dtype=int)

# Cantidades de esferas
Esferas = 80

# Numero de steps y longitud maxima para S2 y S3
Long_Max = int(5*Radio*Pixeles_max/Lado) # 5 diametros
N_Steps = 25
# N_lineas = int(1e5)
N_lineas = int(Pixeles_max*Pixeles_max*Pixeles_max)
Theta = 10.0* np.pi/180.0

# Generador de esferas, S2 y S3 en C++
subprocess.run([
"./Condiciones",
str(Pixeles_max),
str(int(Esferas)),
str(int(N_Steps)),
str(int(Radio)),
str(int(Lado)),
str(int(Long_Max)),
str(int(N_lineas)),
str(int(Theta))
])

#Grafico Box
Grafic_Box_boton = False
if Grafic_Box_boton:
    Grafic_Box(Pixeles_max)

# Calculadora S2 pytorch
S2_Unidirec(Pixeles_max, Long_Max, N_Steps, Grafico_S2= True)

# Calculo S3_pytorch
S3_Undirec(Pixeles_max, Long_Max, N_Steps, Theta, Grafico_S3=True)