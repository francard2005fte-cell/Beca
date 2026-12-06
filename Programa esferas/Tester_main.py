import pandas as pd
import numpy as np
import subprocess



Radio = 10
Lado = 100
# Cantidad de pixeles
Pixeles = np.linspace(100, 200, 5, dtype=int)

# Cantidades de esferas
Esferas = np.linspace(1, 100, 5, dtype=int)

# Numero de steps y longitud maxima para S2 y S3
Long_Max = 10*Radio # 5 diametros
steps = np.linspace(0, 50, 5, dtype=int)

# pd.DataFrame(columns=[
#     "Num_pixels", "Cant_Esferas", "Steps",
#     "Radio", "Lado", "Longitud"
# ]).to_csv("Info_Test.txt", index=False)


for i in range(len(Pixeles)):
    N_Pixels = Pixeles[i]
    for k in range(len(Esferas)):
        N_Esferas = Esferas[k]
        for j in range(len(steps)):
            N_Steps = steps[j]
            # info = pd.DataFrame({"Num_pixels":int(N_Pixels),
            #         "Cant_Esferas":int(N_Esferas),
            #         "Steps":int(N_Steps),
            #         "Radio":Radio,
            #         "Lado":Lado,
            #         "Longitud":Long_Max,
            #         })
            # info.to_csv("Info_Test.txt", mode='a', header=False, index=False)
            subprocess.run([
            "./Condiciones",
            str(N_Pixels),
            str(N_Esferas),
            str(N_Steps),
            str(Radio),
            str(Lado),
            str(Long_Max)
        ])