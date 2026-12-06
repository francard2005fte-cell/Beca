import gmsh
import sys
import math

# Inicializa el gmsh
gmsh.initialize(sys.argv)

# Creo un nuevo modelo
gmsh.model.add("t2")

#defino tamaño de malla
lc = 1e-2

gmsh.model.geo.addPoint(0, 0, 0, lc, 1)
gmsh.model.geo.addPoint(.1, 0, 0, lc, 2)
gmsh.model.geo.addPoint(.1, .3, 0, lc, 3)
gmsh.model.geo.addPoint(0, .3, 0, lc, 4)

gmsh.model.geo.addLine(1,2,1)
gmsh.model.geo.addLine(3,2,2)
gmsh.model.geo.addLine(3,4,3)
gmsh.model.geo.addLine(4,1,4)

gmsh.model.geo.addCurveLoop([4,1,-2,3],1)

gmsh.model.geo.addPlaneSurface([1], 1)

# Genero nuevo punto
gmsh.model.geo.addPoint(0, .4, 0, lc, 5)
gmsh.model.geo.addLine(4, 5, 5)

# Funciones para trasladar y rotar
# Translate ([(dim, tag)], dx, dy, dz)
gmsh.model.geo.translate([(0, 5)], -.02, 0, 0)

# Rotate ([(dim, tag)], x1,y 1, z1, ex, ey, ez, rads) rota desde un punto (x1,y1,z1) con respecto a un eje (ex, ey, ez)
gmsh.model.geo.rotate([(0, 5)], 0, .3, 0, 0, 0, 1, -math.pi/4) # Rotacion del punto 5 sobre eje z (0, 0, 1) en respecto al punto (0, .3, 0)

# COPIA
ov = gmsh.model.geo.copy([(0, 3)])
gmsh.model.geo.translate(ov, 0, 0.05, 0)

# Genera linea entre el punto y el copiado y despues al punto 5
gmsh.model.geo.addLine(3, ov[0][1], 7)
gmsh.model.geo.addLine(ov[0][1], 5, 8)

# agrega la superficie entre estos
gmsh.model.geo.addCurveLoop([5, -8, -7, 3], 10)
gmsh.model.geo.addPlaneSurface([10], 11)

# Copia superficie 1 y 11
ov = gmsh.model.geo.copy([(2,1),(2,11)])

# La translada en x
gmsh.model.geo.translate(ov, 0.12, 0, 0)

# Muestra Tags
print("New surfaces " + str(ov[0][1]) + " and " + str(ov[1][1]))

# VOLUMEN 3D
# Genera 3 puntos
gmsh.model.geo.addPoint(0., 0.3, 0.12, lc, 100)
gmsh.model.geo.addPoint(0.1, 0.3, 0.12, lc, 101)
gmsh.model.geo.addPoint(0.1, 0.35, 0.12, lc, 102)


# Obtiene coordenadas del punto 5
gmsh.model.geo.synchronize()
xyz = gmsh.model.getValue(0, 5, [])
gmsh.model.geo.addPoint(xyz[0], xyz[1], 0.12, lc, 103)

# Crea las lineas entre cada punto
gmsh.model.geo.addLine(4, 100, 110)
gmsh.model.geo.addLine(3, 101, 111)
gmsh.model.geo.addLine(6, 102, 112)
gmsh.model.geo.addLine(5, 103, 113)
gmsh.model.geo.addLine(103, 100, 114)
gmsh.model.geo.addLine(100, 101, 115)
gmsh.model.geo.addLine(101, 102, 116)
gmsh.model.geo.addLine(102, 103, 117)

# Cierra curvas y genera planos
gmsh.model.geo.addCurveLoop([115, -111, 3, 110], 118)
gmsh.model.geo.addPlaneSurface([118], 119)
gmsh.model.geo.addCurveLoop([111, 116, -112, -7], 120)
gmsh.model.geo.addPlaneSurface([120], 121)
gmsh.model.geo.addCurveLoop([112, 117, -113, -8], 122)
gmsh.model.geo.addPlaneSurface([122], 123)
gmsh.model.geo.addCurveLoop([114, -110, 5, 113], 124)
gmsh.model.geo.addPlaneSurface([124], 125)
gmsh.model.geo.addCurveLoop([115, 116, 117, 114], 126)
gmsh.model.geo.addPlaneSurface([126], 127)

# Cierra planos y genera volumen
gmsh.model.geo.addSurfaceLoop([119, 121, 123, 125, 127, 11], 128)
gmsh.model.geo.addVolume([128], 129)

# Segunda forma de crear volumen Extrude())
ov2 = gmsh.model.geo.extrude([ov[1]], 0, 0, .12)

# Define el tamaño de malla de ciertos puntos
gmsh.model.geo.mesh.setSize([(0,103), (0,105), (0,109), (0,102), (0,28), (0,24), (0,6), (0,5)], lc*3)

gmsh.model.geo.synchronize()

# Genera grupo del volumen
gmsh.model.addPhysicalGroup(3, [129, 130], 1, "Volumen")


# Generacion de malla y visualizado
gmsh.model.mesh.generate(3) # (dim)
gmsh.write("t2.msh") # Guarda en el disco

if "-nopopup" not in sys.argv:
    gmsh.fltk.run() # Abre interfaz Grafica

gmsh.finalize() # Libera recursos de memoria y cierra el entorno de Gmsh al terminar el programa