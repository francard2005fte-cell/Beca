import pandas as pd
import matplotlib.pyplot as plt

# Archivo CSV generado desde C++
archivo = "Data/Datos_S2.csv"

# Leer CSV (sin header, separado por coma)
# df = pd.read_csv(archivo, names=["longitudes_1", "valor"])
df = pd.read_csv(archivo, header=0, names=["longitudes_1", "valor"], skiprows=1)
# df = pd.read_csv(archivo, sep='\t', header=0)
# # tiene columnas: columna_indice, Longitud, Phi
# df.columns = ["idx", "longitudes_1", "valor"]
# df = df.drop(columns=["idx"])

# Convertir a numérico por si hay ruido
df["longitudes_1"] = pd.to_numeric(df["longitudes_1"], errors="coerce")
df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

# Eliminar filas inválidas (NaN)
df = df.dropna()
df = df.sort_values("longitudes_1")

primer_valor = df["valor"].iloc[0]
ultimo_valor = df["valor"].iloc[-1]
print(f"Valor S2(0) = {primer_valor}, ")
print(f"Valor S2(infinito) = {ultimo_valor} \n")

# Graficar
plt.figure()
plt.plot(df["longitudes_1"], df["valor"],marker='.', linestyle='None')
plt.xlabel("N de Radios")
plt.ylabel("In_iter / iter")
plt.title("Gráfico desde CSV")
plt.grid(True)

plt.show()
# plt.savefig("grafica_S2.pdf")