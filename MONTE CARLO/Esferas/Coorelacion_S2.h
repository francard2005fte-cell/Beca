#include <cmath>
#include <iostream>
#include "include/random.hpp"
#include <omp.h>
#include <vector>

#define NTHREADS 8
using Random = effolkronium::random_static;

std::vector<std::vector<double>> S2(std::vector<int> Pixeles, int N_Pixels)
{
    int In_iter = 0, iter = 0, Long_max = 1000/*En pixels*/;
    const int PI = 3.14159265359;
    int N_steps = 50, step = Long_max / N_steps;

    std::vector<std::vector<double>> Phi(Long_max/N_steps, std::vector<double>(2,0.0));
    int N_lineas = 1.5*N_Pixels;

    for(int l = 0; l < Long_max; l+= step)
    { 
        #pragma omp parallel for
        for(int i = 0; i < N_lineas; i++)
        {
            // Generacion punto inicial
            int x_1 = Random::get(0,N_Pixels-1), y_1 = Random::get(0,N_Pixels-1), z_1 = Random::get(0,N_Pixels-1);

            // Defino direccion de la linea y segundo punto
            double Theta = Random::get(-PI,PI), alpha = Random::get(0,PI);
            int x_2 = x_1 + l * cos(Theta)* sin(alpha);
            int y_2 = y_1 + l * sin(Theta)* sin(alpha);
            int z_2 = z_1 + l * cos(alpha);
            x_2 = (x_2 % N_Pixels + N_Pixels) % N_Pixels;
            y_2 = (y_2 % N_Pixels + N_Pixels) % N_Pixels;
            z_2 = (z_2 % N_Pixels + N_Pixels) % N_Pixels;

            if(Pixeles[z_1*N_Pixels*N_Pixels + y_1*N_Pixels + x_1] == 1 && Pixeles[z_1*N_Pixels*N_Pixels + y_1*N_Pixels + x_1] == 1)
            {
                In_iter ++;
            }
            iter++;
        }
        Phi[l][0] = l; Phi[l][1] = In_iter / iter;
    }
    return Phi;
}