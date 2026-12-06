import gmsh
import sys


# Inicializa el gmsh
gmsh.initialize()

# Creo un nuevo modelo
gmsh.model.add("t1")

#defino tamaño de malla
lc = 1e-2

# Genero primer punto 0D (x,y,z, tamaño, tag_point)
gmsh.model.geo.addPoint(0, 0, 0, lc, 1)
# Genero los siguientes
gmsh.model.geo.addPoint(.1, 0, 0, lc, 2)
gmsh.model.geo.addPoint(.1, .1, 0, lc, 3)

# si el ultimo no tiene tag se autodefine
p4 = gmsh.model.geo.addPoint(0, .1, 0, lc)

# Genero lineas intermedias 1D (p1, p2, tag_line)
gmsh.model.geo.addLine(1,2,1)
gmsh.model.geo.addLine(3,2,2)
gmsh.model.geo.addLine(3,p4,3)
gmsh.model.geo.addLine(4,1,p4)

# Cerrado de la curva (lista_lines, tag_curva) -2 para invertir la curva
gmsh.model.geo.addCurveLoop([4,1,-2,3],1)

# Genero superficie plana detro de la curva ([Curva_exterior, agujero1, ..], tag_surface)
gmsh.model.geo.addPlaneSurface([1], 1)

# Sincroniza con CAD
gmsh.model.geo.synchronize()

# Genero grupos para saber cuales nodos son de controrno y cuales de dominio (dim, [Tags_geometricos], tag_grupo)
gmsh.model.addPhysicalGroup(1,[1,2,3,4], 5) # Lineas de contorno
gmsh.model.addPhysicalGroup(2,[1], name = "My surface") # Superficie


# Generacion de malla y visualizado
gmsh.model.mesh.generate(2) # (dim)
gmsh.write("t1.msh") # Guarda en el disco

if "-nopopup" not in sys.argv:
    gmsh.fltk.run() # Abre interfaz Grafica

gmsh.finalize() # Libera recursos de memoria y cierra el entorno de Gmsh al terminar el programa