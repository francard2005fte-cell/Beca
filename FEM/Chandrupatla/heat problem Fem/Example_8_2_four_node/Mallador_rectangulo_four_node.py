import numpy as np
def mallador_rectangulo(b, h, N_nodos_b, N_nodos_h):
    N_el_b = N_nodos_b - 1  
    N_el_h = N_nodos_h - 1  
    N_elementos = N_el_b * N_el_h

    # Coneccion de nodos por elementos
    Matriz_Conectividad = np.zeros((N_elementos, 4), dtype=int)

    # Creacion de Cooords_nodos
    Cooords_nodos = np.zeros((N_nodos_b*N_nodos_h, 2),dtype=float)
    for j in range(N_nodos_h):
        x = np.linspace(0,b, N_nodos_b)
        y = np.linspace(0,h, N_nodos_h)
        Cooords_nodos[j*N_nodos_b:(j+1)*N_nodos_b, 0] = x[:]
        Cooords_nodos[j*N_nodos_b:(j+1)*N_nodos_b, 1] = y[j]


    contador_elementos = 0

    for j in range(N_el_h):
        for i in range(N_el_b):

            nodo_inf_izq = j * N_nodos_b + i

            n1 = nodo_inf_izq
            n2 = nodo_inf_izq + 1
            n4 = nodo_inf_izq + N_nodos_b 
            n3 = nodo_inf_izq + N_nodos_b + 1
            
            # Triángulo 1 (Inferior-Derecho: n1 -> n2 -> n3)
            Matriz_Conectividad[contador_elementos, 0] = n1
            Matriz_Conectividad[contador_elementos, 1] = n2
            Matriz_Conectividad[contador_elementos, 2] = n3
            Matriz_Conectividad[contador_elementos, 3] = n4
            contador_elementos += 1
            
            # print(f"Cooords_nodos = {Cooords_nodos}, \n M_conect = {Matriz_Conectividad}")
    print(f"Elementos Generados: {contador_elementos} de {N_elementos}")
    return Cooords_nodos, Matriz_Conectividad

# m, M = mallador_rectangulo(1,1, 5, 5)