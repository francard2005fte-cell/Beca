#include <cmath>
#include <iostream>
#include "random.hpp"
#include <omp.h>
#include <vector>
#include <atomic>
#include "Progreso.h"

// #define NTHREADS 8

bool S2(std::vector<int>& Pixeles, int N_Pixels, int N_steps, int N_lineas, int Long_max, int Radio)
{
    const double PI = 3.14159265359;
    int step = Long_max / N_steps;
    int total = 0;
    for(int l = 0; l < Long_max; l += step) total++;

    std::cout<<"in"<<std::endl;
    std::ofstream file2("Data/Datos_S2.csv");
    file2 << "Longitud,Phi"<<std::endl;
    double start_time = omp_get_wtime();

    std::atomic<int> progress = 0;
    // omp_set_num_threads(NTHREADS);
    #pragma omp parallel for schedule(dynamic)
    for(int longitudes_1 = 0; longitudes_1 < Long_max; longitudes_1+= step)
    { 
        int In_iter = 0, iter = 0; double Phi = 0;
        // #pragma omp for reduction(+:iter, In_iter)
        for(int i = 0; i < N_lineas; i++)
        {
            // Generacion punto inicial
            int x_1 = Random::get(0,N_Pixels-1), y_1 = Random::get(0,N_Pixels-1), z_1 = Random::get(0,N_Pixels-1);

            // Defino direccion de la linea y segundo punto
            double u = Random::get(-1.0, 1.0);
            double theta = Random::get(0.0, 2*PI);

            double x_dir = sqrt(1 - u*u) * cos(theta);
            double y_dir = sqrt(1 - u*u) * sin(theta);
            double z_dir = u;
            int x_2 = std::round(x_1 + longitudes_1 * x_dir);
            int y_2 = std::round(y_1 + longitudes_1 * y_dir);
            int z_2 = std::round(z_1 + longitudes_1 * z_dir);
            x_2 = (x_2 % N_Pixels + N_Pixels) % N_Pixels;
            y_2 = (y_2 % N_Pixels + N_Pixels) % N_Pixels;
            z_2 = (z_2 % N_Pixels + N_Pixels) % N_Pixels;

            if(Pixeles[z_1*N_Pixels*N_Pixels + y_1*N_Pixels + x_1] == 1 && Pixeles[z_2*N_Pixels*N_Pixels + y_2*N_Pixels + x_2] == 1)
            {
                In_iter ++;
            }
            iter++;
        }
        Phi = In_iter/(double)iter;

        #pragma omp critical
        {
        file2 << longitudes_1/(double)Radio << "," << Phi << std::endl;
        }

        int p = ++progress;

        if(omp_get_thread_num() == 0 || p == total)
        {
            #pragma omp critical
            mostrar_progreso(p, total, start_time);
        }
    }
    double time = omp_get_wtime() - start_time;
    std::cout << "tiempo requerido S2 = " << time <<std::endl;
    return 1;
}