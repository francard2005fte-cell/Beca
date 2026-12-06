#include <cmath>
#include <iostream>
#include "random.hpp"
#include <omp.h>
#include <vector>
#include <fstream>
#include <tuple>

#define NTHREADS 8
using Random = effolkronium::random_static;

void mostrar_progreso(int actual, int total, double start_time)
{
    int width = 40;
    double ratio = (double)actual / total;
    int c = ratio * width;

    double tiempo_actual = omp_get_wtime();
    double elapsed = tiempo_actual - start_time;
    double eta = (actual > 0) ? (elapsed / actual) * (total - actual) : 0;

    std::cout << "[";
    for(int i = 0; i < width; i++)
    {
        if(i < c) std::cout << "=";
        else if(i == c) std::cout << ">";
        else std::cout << " ";
    }

    std::cout << "] "
              << int(ratio * 100) << "% "
              << "ETA: " << int(eta) << "s\r";

    std::cout.flush();
}

bool S3(std::vector<int>& Pixeles, int N_Pixels, int N_steps)
{
    int Long_max = 1000/*En pixels*/;
    const double PI = 3.14159265359;
    int step = std::max(1,Long_max / N_steps);

    std::vector<std::tuple<int,int,double>> resultados;
    std::vector<std::vector<double>> Phi(Long_max/N_steps, std::vector<double>(2,0.0));
    int N_lineas = N_Pixels*N_Pixels*N_Pixels;

    std::ofstream file("Data/Datos_S3.csv");
    file << "Longitud_1,Longitud_2,Phi"<<std::endl;
    double start_time = omp_get_wtime();

    // Progreso
    int total_steps = (Long_max / step) * (Long_max / step);
    int contador = 0;

    omp_set_num_threads(NTHREADS);
    // #pragma omp parallel for
    for(int longitudes_1 = 0; longitudes_1 < Long_max; longitudes_1+= step)
    { 
        for(int longitudes_2 = 0; longitudes_2 < Long_max; longitudes_2 += step)
        {    
            contador++;
            int In_iter = 0, iter = 0; double S3 = 0;
            // #pragma omp parallel for reduction(+: iter, In_iter)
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

                // Defino direccion del segundo punto
                double v = Random::get(-1.0, 1.0);
                double phi = Random::get(0.0, 2*PI);
                double x3_dir = sqrt(1 - v*v) * cos(phi);
                double y3_dir = sqrt(1 - v*v) * sin(phi);
                double z3_dir = v;
                int x_3 = std::round(x_1 + longitudes_2 * x3_dir);
                int y_3 = std::round(y_1 + longitudes_2 * y3_dir);
                int z_3 = std::round(z_1 + longitudes_2 * z3_dir);
                x_3 = (x_3 % N_Pixels + N_Pixels) % N_Pixels;
                y_3 = (y_3 % N_Pixels + N_Pixels) % N_Pixels;
                z_3 = (z_3 % N_Pixels + N_Pixels) % N_Pixels;

                // Condicion de esfera
                if(Pixeles[z_1*N_Pixels*N_Pixels + y_1*N_Pixels + x_1] == 1 && Pixeles[z_2*N_Pixels*N_Pixels + y_2*N_Pixels + x_2] == 1 && Pixeles[z_3*N_Pixels*N_Pixels + y_3*N_Pixels + x_3] == 1)
                {
                    In_iter ++;
                }
                iter++;
            }
            // std::cout<<In_iter<<std::endl;
            S3 = (double)In_iter/(double)iter;
            if(longitudes_1 == 0 && longitudes_2 == 0){std::cout << "S1 = " << S3 <<std::endl;}
            // #pragma omp critical
            {
            file << longitudes_1 << "," << longitudes_2 << "," << S3 << std::endl;
            }


            if(contador % 100 == 0) // cada 100 iteraciones
            {
                mostrar_progreso(contador, total_steps, start_time);
            }

        }//end parallel region
    }
    file.close();

    double time = omp_get_wtime() - start_time;
    std::cout << "tiempo requerido S2 = " << time <<std::endl;
    return true;
}