import numpy as np
import matplotlib.pyplot as plt
import pyvista as pv



def Grafic_Box(Pixeles):
    # data = np.fromfile("Data/Esferas.bin", dtype=np.uint8)
    # cubo = data.reshape((Pixeles, Pixeles, Pixeles))

    # # Slice del medio
    # fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    # axes[0].imshow(cubo[Pixeles//2, :, :], cmap='gray')
    # axes[0].set_title("Corte XY")
    # axes[1].imshow(cubo[:, Pixeles//2, :], cmap='gray')
    # axes[1].set_title("Corte XZ")
    # axes[2].imshow(cubo[:, :, Pixeles//2], cmap='gray')
    # axes[2].set_title("Corte YZ")
    # # plt.savefig("grafico_Box.pdf")
    # plt.show()

    # # ================================
    # # CONFIG
    # # ================================
    # archivo = "Data/Esferas.bin"
    # Pixeles = 102

    # # ================================
    # # LECTURA
    # # ================================
    # data = np.fromfile(archivo, dtype=np.uint8)

    # if data.size != Pixeles**3:
    #     raise ValueError(f"Tamaño incorrecto: se esperaban {Pixeles**3} elementos.")

    # cubo = data.reshape((Pixeles, Pixeles, Pixeles))

    # # ================================
    # # GRID (UniformGrid / ImageData)
    # # ================================
    # grid = pv.ImageData()
    # grid.dimensions = np.array(cubo.shape) + 1 # Dimensiones de puntos
    # grid.spacing = (1, 1, 1)
    # grid.origin = (0, 0, 0)

    # # Asignamos los datos a las CELDAS (voxels), no a los puntos
    # # El orden "F" es vital para que coincida con la estructura de memoria de VTK
    # grid.cell_data["values"] = cubo.flatten(order="F")

    # # ================================
    # # 1. FILTRADO POR VOXELS (Threshold)
    # # ================================
    # # Extraemos solo las celdas que valen exactamente 1
    # voxels_activos = grid.threshold([0.9, 1.1], scalars="values")

    # plotter = pv.Plotter(title="Visualización por Voxels")

    # # Dibujamos los cubos
    # plotter.add_mesh(
    #     voxels_activos, 
    #     color="cyan", 
    #     show_edges=True,  # Esto permite ver la división entre píxeles
    #     edge_color="black",
    #     line_width=0.5
    # )

    # plotter.add_axes()
    # plotter.show_grid()
    # # plotter.show(screenshot="grafico_Box.png")
    # plotter.show()



# import numpy as np
# import pyvista as pv

    # ================================
    # CONFIG
    # ================================
    archivo = "Data/Esferas.bin"
    # Pixeles = 40

    # ================================
    # LECTURA
    # ================================
    data = np.fromfile(archivo, dtype=np.uint8)

    # if data.size != Pixeles**3:
    #     raise ValueError("Tamaño incorrecto")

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


    # ================================
    # 2. SUPERFICIE "EXTENDIDA"
    # ================================
    plotter = pv.Plotter(title="Dominio periódico")

    # offsets para replicar
    offsets = [-Pixeles, 0, Pixeles]

    for dx in offsets:
        for dy in offsets:
            for dz in offsets:
                
                # copiar superficie
                copia = contours.copy()
                copia.translate((dx, dy, dz), inplace=True)

                plotter.add_mesh(
                    copia,
                    color="cyan",
                    scalars=None,
                    smooth_shading=True,
                    opacity=0.6
                )

    plotter.add_axes()
    plotter.show_grid()
    plotter.show()



    # ================================
    # 3. SLICE INTERACTIVO (MUY ÚTIL)
    # ================================
    plotter = pv.Plotter(title="Slice interactivo")

    plotter.add_volume(grid, opacity=0.01)  # fondo suave
    plotter.add_mesh_slice_orthogonal(grid)  # 🔥 cortes X,Y,Z

    plotter.add_axes()
    plotter.show_grid()

    plotter.show()