import gmsh
import sys
import numpy as np

def malla(b, h, lc, orden, estructurada=True):
    gmsh.initialize()
    gmsh.clear()
    # Genero los puntos de las esquinas
    gmsh.model.add("malla")

    p = [gmsh.model.geo.addPoint(x, y, 0, lc)
            for x, y in [(0, 0), (b, 0), (b, h), (0, h)]]
    # l[0]=inferior, l[1]=derecho, l[2]=superior, l[3]=izquierdo
    l = [gmsh.model.geo.addLine(p[i], p[(i + 1) % 4]) for i in range(4)]
    s = gmsh.model.geo.addPlaneSurface([gmsh.model.geo.addCurveLoop(l)])

    gmsh.option.setNumber("Mesh.RecombineAll", 1)
    gmsh.option.setNumber("Mesh.Algorithm", 1)

    # --- CONFIGURACIÓN PARA Q8 ---
    gmsh.option.setNumber("Mesh.ElementOrder", orden)          # Sube a orden cuadrático
    gmsh.option.setNumber("Mesh.SecondOrderIncomplete", 1) # Elimina el nodo central (Serendipity Q8)


    # gmsh.option.setNumber("Mesh.RecombineAll", 1)
    # gmsh.option.setNumber("Mesh.Algorithm", 1)

    # if estructurada:
    #     nb, nh = max(1, round(b / lc)), max(1, round(h / lc))
    #     for c, n in zip(l, [nb, nh, nb, nh]):
    #         gmsh.model.geo.mesh.setTransfiniteCurve(c, n + 1)
    #     gmsh.model.geo.mesh.setTransfiniteSurface(s)
    # gmsh.model.geo.mesh.setRecombine(2, s)

    gmsh.model.geo.synchronize()


    gmsh.model.addPhysicalGroup(1, [l[0]], tag=1)
    # gmsh.model.setPhysicalName(1, 1, "abajo")

    gmsh.model.addPhysicalGroup(1, [l[1]], tag=2)
    # gmsh.model.setPhysicalName(1, 2, "derecha")

    gmsh.model.addPhysicalGroup(1, [l[2]], tag=3)
    # gmsh.model.setPhysicalName(1, 3, "arriba")

    gmsh.model.addPhysicalGroup(1, [l[3]], tag=4)
    # gmsh.model.setPhysicalName(1, 4, "izquierda")

    gmsh.model.addPhysicalGroup(2, [s], tag=5)
    # gmsh.model.setPhysicalName(2, 5, "dominio")


    # Contorno
    # gmsh.model.addPhysicalGroup(1,[1,2,3,4])
    # # Superficie
    # gmsh.model.addPhysicalGroup(2,[1])

    gmsh.model.mesh.generate(2) # (dim)

    gmsh.write("rectangulo.msh")

    gmsh.finalize()
    # return coordenadas, conectividad, nodos_borde_inferior, nodos_borde_derecho, nodos_borde_superior, nodos_borde_izquierdo

# if __name__ == "__main__":
#     malla(1,1,0.1)