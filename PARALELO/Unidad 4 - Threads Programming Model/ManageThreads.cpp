#include <iostream>
#include <omp.h>

int main()
/**
 * Forma de utilizar cada hilo por separado, se define un if para cada hilo
 */
{
    omp_set_num_threads(4);
    int size_of_team; // variable para numero de hilos, se declara antes de la region para poder verla despues
    #pragma omp parallel
    {
        int ID = omp_get_thread_num();
        int NThrds = omp_get_num_threads();
        // Fuerza a que un solo hilo reescriba la variable eliminando el "data race"
        if(ID == 0) size_of_team = NThrds;
    }//end parallel region
    std::cout<<"Numero de hilos: "<<size_of_team;
}