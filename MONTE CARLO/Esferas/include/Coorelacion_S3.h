#include <cmath>
#include <iostream>
#include "random.hpp"
#include <omp.h>
#include <vector>
#include <fstream>
#include <tuple>
#include <iomanip>
#include <atomic>
#include "Progreso.h"

#define NTHREADS 8

// void mostrar_progreso(int actual, int total, double start_time)
// {
//     int width = 40;

//     double ratio = (double)actual / (double)total;
//     if(ratio > 1.0) ratio = 1.0;

//     int filled = (int)(ratio * width);

//     double now = omp_get_wtime();
//     double elapsed = now - start_time;

//     double eta = (actual > 0)
//         ? elapsed * (total - actual) / actual
//         : 0.0;

//     std::cout << "\r[";

//     for(int i = 0; i < width; i++)
//     {
//         if(i < filled) std::cout << "=";
//         else if(i == filled && filled < width) std::cout << ">";
//         else std::cout << " ";
//     }

//     std::cout << "] "
//               << (int)(ratio * 100) << "% "
//               << "ETA: " << (int)eta << "s   ";

//     std::cout.flush();

//     if(actual >= total)
//         std::cout << std::endl;
// }

bool S3(std::vector<int>& Pixeles, int N_Pixels, int N_steps, int N_lineas, double Theta_Amplitud, int Long_max)
{
    const double PI = 3.14159265359;
    int step = std::max(1,Long_max / N_steps);

    int nL = Long_max / step;

    // acumuladores Locales
    std::vector<std::vector<int>> In_local(nL, std::vector<int>(nL, 0));
    std::vector<std::vector<int>> It_local(nL, std::vector<int>(nL, 0));

    std::ofstream file("Data/Datos_S3.csv");
    file << "Longitud_1,Longitud_2,S3"<<std::endl;
    double start_time = omp_get_wtime();

    // Progreso
    int contador = 0;
    int total = N_lineas;

    std::atomic<int> progress = 0;
    omp_set_num_threads(NTHREADS);
    #pragma omp parallel for
    for(int i = 0; i < N_lineas; i++)
    { 
        // Generacion punto inicial
        int x_1 = Random::get(0,N_Pixels-1), y_1 = Random::get(0,N_Pixels-1), z_1 = Random::get(0,N_Pixels-1);

        for(int longitudes_1 = 0; longitudes_1 < nL; longitudes_1++)
        {    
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

            contador++;
            
            // #pragma omp parallel for reduction(+: iter, In_iter)
            for(int longitudes_2 = 0; longitudes_2 < nL; longitudes_2 ++)
            {
                // int In_iter = 0, iter = 0;
                // Defino direccion del segundo punto
                // double v = Random::get(-1.0, 1.0);
                // double phi = Random::get(0.0, 2*PI);
                // double phi = 10.0 * PI / 180.0;
                double x3_dir = x_dir * cos(Theta_Amplitud) - y_dir * sin(Theta_Amplitud);
                double y3_dir = y_dir * cos(Theta_Amplitud) + x_dir * sin(Theta_Amplitud);
                double z3_dir = u;
                int x_3 = std::round(x_2 + longitudes_2 * x3_dir);
                int y_3 = std::round(y_2 + longitudes_2 * y3_dir);
                int z_3 = std::round(z_2 + longitudes_2 * z3_dir);
                x_3 = (x_3 % N_Pixels + N_Pixels) % N_Pixels;
                y_3 = (y_3 % N_Pixels + N_Pixels) % N_Pixels;
                z_3 = (z_3 % N_Pixels + N_Pixels) % N_Pixels;

                // Condicion de esfera
                if(Pixeles[z_1*N_Pixels*N_Pixels + y_1*N_Pixels + x_1] == 1 && Pixeles[z_2*N_Pixels*N_Pixels + y_2*N_Pixels + x_2] == 1 && Pixeles[z_3*N_Pixels*N_Pixels + y_3*N_Pixels + x_3] == 1)
                {
                    In_local[longitudes_1][longitudes_2]++;
                }
                It_local[longitudes_1][longitudes_2]++;

                // double S3 = (double)In[longitudes_1][longitudes_2] / It[longitudes_1][longitudes_2];
                // file << longitudes_1*step << "," << longitudes_2*step << "," << S3 << "\n";
            }
            
        }
        
        int p = ++progress;

        if(p % 50 == 0 || p == total)
        {
            #pragma omp critical
            mostrar_progreso(p, total, start_time);
        }
    }//end parallel region

    // acumuladores globales
    std::vector<std::vector<int>> In(nL, std::vector<int>(nL, 0));
    std::vector<std::vector<int>> It(nL, std::vector<int>(nL, 0));

    for(int i = 0; i < nL; i++)
    {
        for(int j = 0; j < nL; j++)
        {
            In[i][j] += In_local[i][j];
            It[i][j] += It_local[i][j];
        }
    }

    for(int i1 = 0; i1 < nL; i1++)
    {
        double S3 = 0.0;
        for(int i2 = 0; i2 < nL; i2++)
        {
            double S3 = In[i1][i2] / (double)It[i1][i2];
            file << i1*step << "," << i2*step << "," << S3 << "\n";
        }
    }
    file.close();

    double time = omp_get_wtime() - start_time;
    std::cout << "tiempo requerido S2 = " << time <<std::endl;
    return true;
}