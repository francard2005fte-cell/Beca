#include <iostream>
#include <omp.h>
#include <cmath>
#include <vector>
#include <random>
#include <fstream>

#define NTHREADS 8

// PROBAR CON Part_test = 10000 y Part_shots = 10000 donde para Partero de hilos t(8) =  9.669 segundos y t(4) = 14.524 segundos

int main()
{
    int Lado = 2,  Radio = 1;
    double Ea = pow(10,-3); //error
    int Part_shots = 100;

    std::ofstream file("pi_grafics.csv");
    for (int i = 0; i< NTHREADS;i++)
    {
        file << "Valores_thread"<< i << "," ;
    }
    file << "Valores_i" << "\n";

    std::vector <std::vector <double>> shots (2, std::vector <double> (Part_shots,0.0)); // Posicion Puntos generados (x,y)

    //conjuntos interior y exterior
    std::vector <std::vector <double>> in_Scatters (2, std::vector <double> (Part_shots,0.0)); // Tabla de Posicion Puntos interiores (x,y)
    std::vector <std::vector <double>> out_Scatters (2, std::vector <double> (Part_shots,0.0));// Tabla de Posicion Puntos exteriores (x,y)
    std::vector <std::vector <double>> Count(2, std::vector <double> (Part_shots,0.0));     // Contadores de puntos (internos, externos)
    double in_iter = 0, out_iter = 0, iter = 0;                                                // Contadores puntos interiores, exteriores y totales

    // Tabla de valores de pi por cada hilo i por cada tiro List_pi[Partero de hilos][Partero de tiro/Partero de hilos]
    std::vector <std::vector <double>> List_pi(NTHREADS,std::vector <double> (Part_shots,0.0)); 
    std::vector <double> List_i(Part_shots,0.0);  // valor de i por cada tiro List_i[Partero de tiro]
 
    omp_set_Part_threads(NTHREADS); // Seteo Partero de hilos a usar en la region parallel
    double start_time = omp_get_wtime(); // Inicio de tiempo
    #pragma omp parallel reduction(+:in_iter, out_iter)
    {
     int thread_id = omp_get_thread_Part(); // Obtencion del Partero de hilo

        // Generador Parteros random
        std::mt19937 gen(12345 + thread_id); 
        std::uniform_real_distribution<double> dis(-Radio, Radio);


        /*Inicio de region paralela 
        Dividida en "N. Hilos" chunks de forma static
        Reduction con la suma total de disparon interiores y exteriores
        */
        //#pragma omp for reduction(+:in_iter, out_iter) schedule(static, Part_shots/NTHREADS)
        for (int i = 0 ; i < Part_shots; i++)
        {
            // Disparo random guardado en shots
            double x = dis(gen);
            double y = dis(gen);

            // Modulo vector r para condicion de area
            double Distance = sqrt( x*x + y*y );

            // Condicion de interior y exterior. Guardado en cada conjunto. Contadores.
            if (Distance <= Radio)
            {
                in_iter ++;
            }
            else
            {
                out_iter ++;
            }

            List_i[i] = i;
            List_pi[thread_id][i] = 4.0 * in_iter / i;
            // Count[0][i] = in_iter;
            // Count[1][i] = out_iter; 

        }
    }// End parallel region

    double time_parallel = omp_get_wtime() - start_time; // Final del tiempo de la region paralela

    // Valor de pi con todas las estimaciones
    double pi = 4.0 * (double)(in_iter/(Part_shots*NTHREADS));

    // Verificacion de pi
    static double PI = 3.141592653;
    double diferencia = pi - PI;

    // Cargado de Datos
    for(int i = 0; i<Part_shots/NTHREADS ; i++)
    {
        for(int j = 0; j<NTHREADS ; j++)
        {
            file << List_pi[j][i] << ",";
        }
        file << List_i[i] << "\n";
    }
    
    std::cout<< "pi = "<< pi << "\n"<<"Diferencia"<<diferencia<<"\n"<< "Tiempo requerido: "<< time_parallel << " segundos"<<"\n"<<"Partero Hilos: "<<NTHREADS;
}


/* ----------------TESTS---------
        Part_shots = 10000000

pi = 3.14153
Diferencia-6.0653e-05
Tiempo requerido: 1 segundos
Partero Hilos: 8
----


*/