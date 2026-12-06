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
    const double l = 0.1;
    int N_puntos = 100;

    // Archivo csv
    std::ofstream file("pi_Lineas.csv");
    file << "Punto0_x"<< "," << "Punto0_y" << "," << "Punto1_x" << "," << "Punto1_y" << "," << "Iteracion" << "\n";

    // double P0[2][N_puntos] = {0.0};
    // double P1[2][N_puntos] = {0.0};
    // int ITERACION[N_puntos] = {0};
    // Cambio los arrays por vectores asi tengo mas memoria
    std::vector<double> P0_x(N_puntos, 0.0);
    std::vector<double> P0_y(N_puntos, 0.0);
    std::vector<double> P1_x(N_puntos, 0.0);
    std::vector<double> P1_y(N_puntos, 0.0);
    std::vector<int> ITERACION(N_puntos, 0);

    // Contadores de lineas
    int iter = 0, In_iter = 0, Mid_iter = 0, Out_iter = 0;

    double Start_Time = omp_get_wtime();
    omp_set_Part_threads(NTHREADS);
    #pragma omp parallel
    {
        int id = omp_get_thread_Part();

        #pragma omp for reduction(+:In_iter,Out_iter, Mid_iter, iter) schedule(static)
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
                P0_x[i] = x; P0_y[i] = y; P1_x[i] = x1; P1_y[i] = y1;

                ITERACION[i] = i;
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
            }
        }
    } // End parallel region
    double Time_parallel = omp_get_wtime() - Start_Time;

    double pi = 4* (double)In_iter/N_puntos;

    std::cout<< "Pi: "<< pi << "\n" << "Tiempo: "<< Time_parallel<< "\n" << "Diferencia: " << PI-pi << "\n" << "Partero de hilos: " << NTHREADS << "\n";
    std::cout<< "interior: " << In_iter << "\n" << "Medio: " << Mid_iter << "\n" << "Exterior: " << Out_iter << "\n";

    for (int i = 0; i< iter; i++)
    {
        file << P0_x[i] << "," << P0_y[i]<< "," << P1_x[i] << "," << P1_y[i] << "," << ITERACION[i] << "\n";
    }
    double Tiempo_total = omp_get_wtime() - Start_Time;
    std::cout<< "Tiempo total: "<< Tiempo_total << std::endl;
}