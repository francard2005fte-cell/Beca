import gmsh
import math
import sys

gmsh.initialize()

def createGeometryAndMesh():
    # Limipia todos los modelos y crea uno
    gmsh.clear()
    gmsh.model.add("t3")

    lc = 1e-2

    # Rectangulo t1
    gmsh.model.geo.addPoint(0, 0, 0, lc, 1)
    gmsh.model.geo.addPoint(.1, 0, 0, lc, 2)
    gmsh.model.geo.addPoint(.1, .3, 0, lc, 3)
    gmsh.model.geo.addPoint(0, .3, 0, lc, 4)
    gmsh.model.geo.addLine(1,2,1)
    gmsh.model.geo.addLine(3,2,2)
    gmsh.model.geo.addLine(3,4,3)
    gmsh.model.geo.addLine(4,1,4)
    gmsh.model.geo.addCurveLoop([4, 1, -2, 3], 1)
    gmsh.model.geo.addPlaneSurface([1], 1)
    gmsh.model.geo.synchronize()
    gmsh.model.addPhysicalGroup(1, [1, 2, 4], 5)
    gmsh.model.addPhysicalGroup(2, [1], name="My surface")

    h = 0.1
    ov = gmsh.model.geo.extrude([(2,1)], 0, 0, h, [8,2], [0.5, 1]) # (dim, tag), x, y, z, [subdiv1, subdiv2], [posrel1, posrel2]

    gmsh.model.geo.synchronize()

    # Extrucion con rotacion ([(dim,tag)], puntoref, eje rotacion, angulo, n_capas)
    ov = gmsh.model.geo.revolve([(2, 28)], -.1, 0, .1, 0, 1, 0, -math.pi/2, [7])

    # Extrusion con rotacion y translacion
    angle = gmsh.onelab.getNumber("Parameters/Twisting angle")[0]
    #([(dim,tag)], puntoref, translacion, eje rot, angulo, n_capas, recombinar malla)
    ov = gmsh.model.geo.twist([(2, 50)], 0, 0.15, 0.25, -2 * h, 0, 0, 1, 0, 0, angle * math.pi / 180., [10], [], True)

    gmsh.model.geo.synchronize()
    
    # gmsh.model.addPhysicalGroup(3,[])

    gmsh.model.mesh.generate(3)
    gmsh.write("t3.msh") # Guarda en el disco

    if "-nopopup" not in sys.argv:
        gmsh.fltk.run() # Abre interfaz Grafica

    gmsh.finalize() 

createGeometryAndMesh()