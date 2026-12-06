import numpy as np
import pyvista as pv

# ================================
# CONFIG
# ================================
archivo = "Data/Esferas.bin"
Pixeles = 200

# ================================
# LECTURA
# ================================
data = np.fromfile(archivo, dtype=np.int32)

if data.size != Pixeles**3:
    raise ValueError("Tamaño incorrecto")

cubo = data.reshape((Pixeles, Pixeles, Pixeles))

# print("Valores únicos:", np.unique(cubo))
# print("Ocupación:", np.count_nonzero(cubo)/cubo.size)

# ================================
# GRID
# ================================
grid = pv.ImageData()
grid.dimensions = cubo.shape
grid.spacing = (1,1,1)
grid.origin = (0,0,0)

grid.point_data["values"] = cubo.flatten(order="F")

# ================================
# 1. SUPERFICIE NORMAL
# ================================
contours = grid.contour([0.5])

plotter = pv.Plotter(title="Superficie normal")

plotter.add_mesh(
    contours,
    color="cyan",
    scalars=None,
    smooth_shading=True,
    specular=1.0,
    specular_power=20
)

plotter.add_axes()
plotter.show_grid()
plotter.show()


# # ================================
# # 2. SUPERFICIE "EXTENDIDA"
# # ================================
# plotter = pv.Plotter(title="Dominio periódico")

# # offsets para replicar
# offsets = [-Pixeles, 0, Pixeles]

# for dx in offsets:
#     for dy in offsets:
#         for dz in offsets:
            
#             # copiar superficie
#             copia = contours.copy()
#             copia.translate((dx, dy, dz), inplace=True)

#             plotter.add_mesh(
#                 copia,
#                 color="cyan",
#                 scalars=None,
#                 smooth_shading=True,
#                 opacity=0.6
#             )

# plotter.add_axes()
# plotter.show_grid()
# plotter.show()



# # ================================
# # 3. SLICE INTERACTIVO (MUY ÚTIL)
# # ================================
# plotter = pv.Plotter(title="Slice interactivo")

# plotter.add_volume(grid, opacity=0.01)  # fondo suave
# plotter.add_mesh_slice_orthogonal(grid)  # 🔥 cortes X,Y,Z

# plotter.add_axes()
# plotter.show_grid()

# plotter.show()