    #include <iostream>
    #include <omp.h>

    void pooh(int ID, double A[])
    {
        // Grupo de hilos
        A[ID] = ID;
    }

    int main()
    {
        double A[10] = {0};
        // Defino threads usados
        omp_set_num_threads(4);
        // Inicio de region paralela
        #pragma omp parallel
        {
            int ID = omp_get_thread_num(); // ID de cada hilo
            pooh(ID, A);
            std::cout <<"ID: "<< ID<<"\n";
            int threads = omp_get_num_threads();
            std::cout<<"Número de hilos: "<<threads<<"\n";
        } // end parallel ragion
        for(int i =0; i<10; i++)
        {
        std::cout << A[i]<<"\n";
        }
    }