import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("Data/Datos_S3.csv")
df.columns = ["l1", "l2", "S3"]
df = df.apply(pd.to_numeric, errors='coerce').dropna()

pivot = df.pivot_table(index="l1", columns="l2", values="S3", aggfunc="mean")

x = pivot.columns.values
y = pivot.index.values
z = pivot.values

print("S3 min:", np.nanmin(z))
print("S3 infinito:", z[-1][-1])
print("S3 max:", np.nanmax(z))

X, Y = np.meshgrid(x, y)

# SOLO ESCALA VISUAL (NO NORMALIZACIÓN)
z_vis = z * 1e4

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(
    X, Y, z_vis,
    cmap="turbo",
    linewidth=0,
    antialiased=True
)

ax.set_xlabel("N de r2")
ax.set_ylabel("N de r1")
ax.set_zlabel("S3 (×10⁻⁴ escala visual)")

plt.title("S3 microestructura (valores reales escalados visualmente)")
plt.show()
# plt.savefig("grafica_S3.pdf")