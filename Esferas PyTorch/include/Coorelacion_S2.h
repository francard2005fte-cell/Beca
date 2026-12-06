#include <cmath>
#include <iostream>
#include "random.hpp"
#include <omp.h>
#include <vector>
#include <atomic>
#include "Progreso.h"

// #define NTHREADS 8

bool S2(std::vector<uint8_t>& Pixeles, int N_Pixels, int Lado, int N_steps, int N_lineas, int Long_max, int Radio, bool Grafico)
{
    int NTHREADS = omp_get_max_threads();
    omp_set_num_threads(NTHREADS);
    
    int step = Long_max / N_steps;
    int nL = Long_max/step;
    // std::cout << "Long_max = " << Long_max << std::endl;
    // std::cout << "step = " << step << std::endl;
    // std::cout << "nL = " << nL << std::endl;
    // std::cout << "delta = " << (double)Lado/N_Pixels << std::endl;
    // std::cout << "step en radios = " << step*(double)Lado/N_Pixels/Radio << std::endl;
    
    const double PI = 3.14159265359;

    std::ofstream file2("Data/Datos_S2.csv");
    file2 << "Longitud,Phi" << std::endl;

    // #pragma omp parallel for schedule(dynamic, 10)
    // for(size_t i = 0; i < N_lineas; i++)
    // {
    //     x_ptr[i] = Random::get(0,N_Pixels-1);
    //     y_ptr[i] = Random::get(0,N_Pixels-1);
    //     z_ptr[i] = Random::get(0,N_Pixels-1);
    //     u_ptr[i] = Random::get(-1, 1);
    //     double theta = Random::get(0.0, 2*PI);
    //     cosT_ptr[i] = std::cos(theta);
    //     sinT_ptr[i] = std::sin(theta);
    // }

    // Array guardado datos
    std::vector<int> In(nL, 0);
    std::vector<int> It(nL, 0);
    std::vector<double> Longitudes(nL, 0);
    int* In_ptr = In.data();
    int* It_ptr = It.data();
    double* Longitudes_ptr = Longitudes.data();
    
    #pragma omp parallel for schedule(dynamic, 10) reduction(+:In_ptr[0:nL], It_ptr[0:nL], Longitudes_ptr[0:nL*nL])
    for(size_t i = 0; i < N_lineas; i++)
    {
        // Numero de hilo
        int ID = omp_get_thread_num();
        
        //Inicializo variables
        int x, y, z;
        int x_2, y_2, z_2;
        double cosT, sinT, u;

        // Generacion Primer Punto
        x = Random::get(0,N_Pixels-1);
        y = Random::get(0,N_Pixels-1);
        z = Random::get(0,N_Pixels-1);
        //Direccion Segundo Punto
        u = Random::get(-1,1);
        double theta = Random::get(0.0, 2*PI);
        cosT = std::cos(theta);
        sinT = std::sin(theta);
        double raiz = sqrt(1 - u*u);
        double x_dir = raiz * cosT;
        double y_dir = raiz * sinT;
        double z_dir = u;

        //Condicion interior primer punto
        bool Point_1_Condition = Pixeles[(size_t)z*N_Pixels*N_Pixels + (size_t)y*N_Pixels + (size_t)x] == 1 ;
        for(int longitudes_1 = 0; longitudes_1 < nL; longitudes_1++)
        { 
            // std::cout<<longitudes_1<<std::endl;
            x_2 = std::round(x + longitudes_1 * step * x_dir);
            y_2 = std::round(y + longitudes_1 * step * y_dir);
            z_2 = std::round(z + longitudes_1 * step * z_dir);
            x_2 = (x_2 % N_Pixels + N_Pixels) % N_Pixels;
            y_2 = (y_2 % N_Pixels + N_Pixels) % N_Pixels;
            z_2 = (z_2 % N_Pixels + N_Pixels) % N_Pixels;

            //Condicion interior segundo punto
            bool Point_2_Condition = Pixeles[(size_t)z_2*N_Pixels*N_Pixels + (size_t)y_2*N_Pixels + (size_t)x_2] == 1;

            if(Point_1_Condition && Point_2_Condition)
            {
                // std::cout<<"in"<<std::endl;
                In_ptr[longitudes_1] ++;
            }
            // std::cout<<longitudes_1*nL<<std::endl;
            It_ptr[longitudes_1] ++;
            Longitudes[longitudes_1] = longitudes_1;
        }
           
    }

    
    double delta = (double)Lado/(double)N_Pixels, Phi; 
    if(Grafico)
    {
        for( int i = 0; i < nL; i++)
        {
            Phi = In_ptr[i]/(double)It_ptr[i];
            file2 << Longitudes[i]*delta/(double)Radio << "," << Phi << std::endl;
        }
    }
        
    return 1;
}