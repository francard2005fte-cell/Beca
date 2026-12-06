import numpy as np
def mallador_rectangulo(b, h, N_nodos_b, N_nodos_h):
    N_el_b = N_nodos_b - 1  
    N_el_h = N_nodos_h - 1  
    N_elementos = N_el_b * N_el_h * 2 

    # Coneccion de nodos por elementos
    Matriz_Conectividad = np.zeros((N_elementos, 3))

    # Creacion de malla
    malla = np.zeros((N_nodos_b*N_nodos_h, 2))
    for j in range(N_nodos_h):
        x = np.linspace(0,b, N_nodos_b)
        y = np.linspace(0,h, N_nodos_h)
        malla[j*N_nodos_b:(j+1)*N_nodos_b, 0] = x[:]
        malla[j*N_nodos_b:(j+1)*N_nodos_b, 1] = y[j]


    contador_elementos = 0

    for j in range(N_el_h):
        for i in range(N_el_b):

            nodo_inf_izq = j * N_nodos_b + i

            n1 = nodo_inf_izq
            n2 = nodo_inf_izq + 1
            n3 = nodo_inf_izq + N_nodos_b + 1
            n4 = nodo_inf_izq + N_nodos_b
            
            # Triángulo 1 (Inferior-Derecho: n1 -> n2 -> n3)
            Matriz_Conectividad[contador_elementos, 0] = n1
            Matriz_Conectividad[contador_elementos, 1] = n2
            Matriz_Conectividad[contador_elementos, 2] = n3
            contador_elementos += 1
            
            # Triángulo 2 (Superior-Izquierda: n1 -> n3 -> n4)
            Matriz_Conectividad[contador_elementos, 0] = n2
            Matriz_Conectividad[contador_elementos, 1] = n3
            Matriz_Conectividad[contador_elementos, 2] = n4
            contador_elementos += 1
            
    return malla, Matriz_Conectividad