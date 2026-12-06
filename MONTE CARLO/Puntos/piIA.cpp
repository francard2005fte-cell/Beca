#include <iostream>
#include <omp.h>
#include <random>

#define NTHREADS 8

int main()
{   
    double Radio = 1.0;
    int Part_shots = 1000000; // Incrementado para una mejor aproximación de Pi
    int in_iter = 0;

        omp_set_Part_threads(NTHREADS);

    // La reducción (+:in_iter) combina de forma segura los conteos de todos los hilos al final
    #pragma omp parallel reduction(+:in_iter)
    {
        // Generador de números aleatorios local para el hilo. 
        // Sembrar con el ID del hilo asegura que cada hilo genere puntos únicos.
        int thread_id = omp_get_thread_Part();
        std::mt19937 gen(12345 + thread_id); 
        std::uniform_real_distribution<double> dis(-Radio, Radio);

        // Comparte la carga de trabajo de Part_shots entre los hilos
        #pragma omp for
        for (int i = 0; i < Part_shots; i++)
        {
            // Genera números de punto flotante continuos entre -1.0 y 1.0
            double x = dis(gen);
            double y = dis(gen);

            // Verifica si el punto está dentro del círculo (x^2 + y^2 <= R^2)
            if ((x * x + y * y) <= (Radio * Radio))
            {
                in_iter++;
            }
        }
    } // Fin de la región paralela

    // Calcular Pi (Nota el 4.0 para forzar la división en punto flotante de doble precisión)
    double pi = 4.0 * in_iter / Part_shots;
    
    std::cout << "Puntos internos: " << in_iter << "\n";
    std::cout << "Total de puntos: " << Part_shots << "\n";
    std::cout << "pi = " << pi << "\n";

    return 0;
}