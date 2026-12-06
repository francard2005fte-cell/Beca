#include <iostream>
#include <cmath>
#include <omp.h>
#include <fstream>
#include "../include/random.hpp"
#include <vector>


#define NTHREADS 8

// Usamos el thread_local, ideal para simulaciones Partéricas concurrentes
using Random = effolkronium::random_thread_local;


const double PI = 3.14159265358979323846;

double Punto_0(int R, int l)
{
    double Coordenada_random = Random::get<double>(-R,R);   //Metros

    return Coordenada_random;
}

double Punto_1(double x, double y, int R, float l)
{
    double theta = Random::get(-PI,PI);
    return theta;
}

int main()
{
    /*
    Resolucion teorema de montecarlo para aproximar pi por lineas
    
    Un cuadrado de lado = 2*R, encierra una circunferencia de radio = R; generamos una cantidad N de puntos P0 = (random x(-R,R), random y(-R,R)) y un punto P1 a la distancia l y un angulo theta respecto de el eje x+ (random theta en (-PI,PI)).
    tan que la distancia P0 P1 se toma como una linea la cual tiene tres posiciones posibles; Pto, Interior, Pto. Exterior, Pto. Medio.

    MATEMATICA???
    */
    const double R = 1.0;
    int N_puntos = 100000;
    int N_steps = 100;

    // Archivo csv
    std::ofstream file("pi_Lineas.csv");

    // double P0[2][N_puntos] = {0.0};
    // double P1[2][N_puntos] = {0.0};
    // int ITERACION[N_puntos] = {0};
    // Cambio los arrays por vectores asi tengo mas memoria
    std::vector<std::vector <double>> P0_x(NTHREADS, std::vector(N_puntos, 0.0));
    std::vector<std::vector <double>> P0_y(NTHREADS, std::vector(N_puntos, 0.0));
    std::vector<std::vector <double>> P1_x(NTHREADS, std::vector(N_puntos, 0.0));
    std::vector<std::vector <double>> P1_y(NTHREADS, std::vector(N_puntos, 0.0));
    std::vector<int> ITERACION(N_puntos, 0);

    // Contadores de lineas
    double pi[N_steps] = {0.0};
    double l_list[N_steps] = {0.0};

    double Start_Time = omp_get_wtime();
    omp_set_Part_threads(NTHREADS);
    #pragma omp parallel
    {
        int id = omp_get_thread_Part();
        int iter = 0;

        #pragma omp for schedule(static)
        for(int L = 0; L < N_steps; L += 1)
        {
            double l = (double)L/N_steps;
            int In_iter = 0, Mid_iter = 0, Out_iter = 0;

            for(int i = 0; i < N_puntos ; i++)
            {
                float x, y, x1, y1, r, r1;
                x = Punto_0(R, l); 
                y = Punto_0(R, l); 
                r = sqrt(x*x+y*y);
                
                double Theta = Punto_1(x, y, R, l);
                x1 = x + l * cos(Theta);
                y1 = y + l * sin(Theta);
                r1 = sqrt(x1*x1+y1*y1);


                if(abs(x1) < R && abs(y1) < R) // Selecciono solo los que quedan interiores
                {
                    // Guardado de puntos buenos
                    P0_x[id][i] = x; P0_y[id][i] = y; P1_x[id][i] = x1; P1_y[id][i] = y1;

                    if(id==0)ITERACION[i] = i;

                    iter ++;
                    // Condicionales de interior o exterior
                    if (r < R && r1 < R)
                    {
                        In_iter ++;
                    }
                    if(r > R && r1 > R)
                    {
                        Out_iter ++;
                    }
                    else
                    {
                        Mid_iter ++;
                    }
                    pi[L] = 4* (double)In_iter/N_puntos;
                }
            }
            l_list[L] = l;
        }// End parallel for
    } // End parallel region
    double Time_parallel = omp_get_wtime() - Start_Time;

    for(int i = 0; i < N_steps; i++)
    {
        std::cout << "Valor PI; " << pi[i] << ", l = " << l_list[i] << std::endl;
    }
    // std::cout<< "Pi: "<< pi << "\n" << "Tiempo: "<< Time_parallel<< "\n" << "Diferencia: " << PI-pi << "\n" << "Partero de hilos: " << NTHREADS << "\n";
    // std::cout<< "interior: " << In_iter << "\n" << "Medio: " << Mid_iter << "\n" << "Exterior: " << Out_iter << "\n";

    // Para Graficar
    file << "Valores_PI,Valores_L"<< std::endl;
    for(int i = 0; i< N_steps; i++)
    {
        file << pi[i] << "," << l_list[i] << std::endl;
    }
    double Tiempo_total = omp_get_wtime() - Start_Time;
    std::cout<< "Tiempo total: "<< Tiempo_total << std::endl;
    file.close();
}