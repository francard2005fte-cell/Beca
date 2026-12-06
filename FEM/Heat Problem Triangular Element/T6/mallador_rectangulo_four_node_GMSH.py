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

    # gmsh.option.setNumber("Mesh.RecombineAll", 1)
    # gmsh.option.setNumber("Mesh.Algorithm", 1)

    # --- CONFIGURACIÓN PARA Q8 ---
    gmsh.option.setNumber("Mesh.ElementOrder", orden)          # Sube a orden cuadrático

    if estructurada:
        # Cantidad de nodos por lado (elementos + 1)
        nx = int(round(b / lc)) + 1
        ny = int(round(h / lc)) + 1
        
        # 1. Hacer las líneas transfinitas
        gmsh.model.geo.mesh.setTransfiniteCurve(l[0], nx) # Borde inferior (x)
        gmsh.model.geo.mesh.setTransfiniteCurve(l[1], ny) # Borde derecho (y)
        gmsh.model.geo.mesh.setTransfiniteCurve(l[2], nx) # Borde superior (x)
        gmsh.model.geo.mesh.setTransfiniteCurve(l[3], ny) # Borde izquierdo (y)
        
        # 2. Hacer la superficie transfinita
        # "Right" o "Left" define hacia dónde apuntan las diagonales de los triángulos
        gmsh.model.geo.mesh.setTransfiniteSurface(s, "Right")

    gmsh.model.geo.synchronize()

    # Contorno
    gmsh.model.addPhysicalGroup(1,[1,2,3,4])
    # Superficie
    gmsh.model.addPhysicalGroup(2,[1])

    gmsh.model.mesh.generate(2) # (dim)

    # 1. Obtener coordenadas de los nodos
    tags, node_coords, _ = gmsh.model.mesh.getNodes()
    tags = np.array(tags, dtype=int)
    coordenadas = np.zeros((tags.max(), 3))
    coordenadas[tags - 1] = np.array(node_coords).reshape(-1, 3)

    # BORDE INFERIOR (Línea 1, y=0) -> Se ordena según el eje X
    tags_inf, coords_inf, _ = gmsh.model.mesh.getNodes(1, 1, True)
    coords_inf = np.array(coords_inf).reshape(-1, 3)
    nodos_borde_inferior = np.array(tags_inf, dtype=int) - 1
    orden_x = np.argsort(coords_inf[:, 0]) # Busca el orden geométrico
    nodos_borde_inferior = nodos_borde_inferior[orden_x]
    # print(f"tags desordenadas {tags_inf}, tags ordenados {nodos_borde_inferior}")

    # BORDE DERECHO (Línea 2, x=base) -> Se ordena según el eje Y
    tags_der, coords_der, _ = gmsh.model.mesh.getNodes(1, 2, True)
    coords_der = np.array(coords_der).reshape(-1, 3)
    nodos_borde_derecho = np.array(tags_der, dtype=int) - 1
    orden_y = np.argsort(coords_der[:, 1])
    nodos_borde_derecho = nodos_borde_derecho[orden_y]

    # BORDE SUPERIOR (Línea 3, y=altura) -> Se ordena según el eje X
    tags_sup, coords_sup, _ = gmsh.model.mesh.getNodes(1, 3, True)
    coords_sup = np.array(coords_sup).reshape(-1, 3)
    nodos_borde_superior = np.array(tags_sup, dtype=int) - 1
    orden_x_sup = np.argsort(coords_sup[:, 0])
    nodos_borde_superior = nodos_borde_superior[orden_x_sup]

    # BORDE IZQUIERDO (Línea 4, x=0) -> Se ordena según el eje Y
    tags_izq, coords_izq, _ = gmsh.model.mesh.getNodes(1, 4, True)
    coords_izq = np.array(coords_izq).reshape(-1, 3)
    nodos_borde_izquierdo = np.array(tags_izq, dtype=int) - 1
    orden_y_izq = np.argsort(coords_izq[:, 1])
    nodos_borde_izquierdo = nodos_borde_izquierdo[orden_y_izq]
    # print(f"nodos_borde_izquierdo={nodos_borde_izquierdo}")
    
    # 2. Obtener matriz de conectividad (elementos T6)
    # En Gmsh, el tipo de elemento '3' corresponde a cuadriláteros de 4 nodos
    _, elem_node_tags = gmsh.model.mesh.getElementsByType(9)
    
    # elem_node_tags viene 1D: [nodo1_e1, nodo2_e1, nodo3_e1, nodo4_e1, nodo5_e1, nodo6_e1, nodo1_e2...]
    # Lo redimensionamos a una matriz de Elementos x 6
    conectividad_gmsh = np.array(elem_node_tags, dtype=int).reshape(-1, 6)
    
    
    conectividad = conectividad_gmsh - 1

    gmsh.write("mella.msh") # Guarda en el disco

    # if "-nopopup" not in sys.argv:
    #     gmsh.fltk.run() # Abre interfaz Grafica

    gmsh.finalize()
    # print(coordenadas)
    return coordenadas, conectividad, nodos_borde_inferior, nodos_borde_derecho, nodos_borde_superior, nodos_borde_izquierdo

if __name__ == "__main__":
    malla(1,1,0.1)