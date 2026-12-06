import numpy as np

def mallador_rectangulo_Q8(b, h, N_elements_b, N_elements_h):
    N_elementos = N_elements_b * N_elements_h

    # Para elementos de 8 nodos, hay un nodo central en cada arista.
    # Por lo tanto, hay (2 * N_elementos + 1) nodos por cada lado.
    N_nodos_b = 2 * N_elements_b + 1
    N_nodos_h = 2 * N_elements_h + 1
    
    # Matriz de conectividad (8 nodos por elemento)
    Matriz_Conectividad = np.zeros((N_elementos, 8), dtype=int)

    # Creación de Cooords_nodos
    Cooords_nodos = np.zeros((N_nodos_b * N_nodos_h, 2), dtype=float)
    
    # Generar coordenadas uniformemente distribuidas
    x = np.linspace(0, b, N_nodos_b)
    y = np.linspace(0, h, N_nodos_h)
    
    # Llenar la matriz de coordenadas
    X, Y = np.meshgrid(x, y)
    Cooords_nodos[:, 0] = X.flatten()
    Cooords_nodos[:, 1] = Y.flatten()

    contador_elementos = 0
    for j in range(N_elements_h):
        for i in range(N_elements_b):
            
            # Fila y columna del nodo inferior izquierdo del elemento actual
            fila = 2 * j
            col = 2 * i
            
            # Nodos de las esquinas (1, 2, 3, 4) en sentido antihorario
            n1 = fila * N_nodos_b + col
            n2 = fila * N_nodos_b + (col + 2)
            n3 = (fila + 2) * N_nodos_b + (col + 2)
            n4 = (fila + 2) * N_nodos_b + col
            
            # Nodos de las aristas (5, 6, 7, 8) en sentido antihorario
            n5 = fila * N_nodos_b + (col + 1)          # Medio Inferior
            n6 = (fila + 1) * N_nodos_b + (col + 2)    # Medio Derecho
            n7 = (fila + 2) * N_nodos_b + (col + 1)    # Medio Superior
            n8 = (fila + 1) * N_nodos_b + col          # Medio Izquierdo
            
            # Asignación a la matriz de conectividad
            Matriz_Conectividad[contador_elementos, 0] = n1
            Matriz_Conectividad[contador_elementos, 1] = n2
            Matriz_Conectividad[contador_elementos, 2] = n3
            Matriz_Conectividad[contador_elementos, 3] = n4
            Matriz_Conectividad[contador_elementos, 4] = n5
            Matriz_Conectividad[contador_elementos, 5] = n6
            Matriz_Conectividad[contador_elementos, 6] = n7
            Matriz_Conectividad[contador_elementos, 7] = n8
            
            contador_elementos += 1

    print(f"Elementos Generados: {contador_elementos} de {N_elementos}")
    return Cooords_nodos, Matriz_Conectividad
