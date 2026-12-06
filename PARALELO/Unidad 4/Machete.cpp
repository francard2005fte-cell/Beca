#include <iostream>
#include <omp.h>

int main()
{
    #pragma omp parallel private()
    // private() Variables propias
    // firstprivate() Toma variables anteriores
    // shared() Variables del programa
    {   // Inicio region de paralelismo

        int omp_get_thread_num(); // Numero de threads usados
        int omp_get_num_thread(); // ID del thread

    }   // end of parallel region (Se marca)
}