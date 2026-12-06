#include <iostream>
#include <cmath>
#include <fstream>
#include <omp.h>
#include "../include/random.hpp"
#include "vector"

//Defino Numero de hilos
#define NTHREADS 8

// Operador del Random
using Random = effolkronium::random_thread_local;

static int N_points = 1000000;
static int N_pixels = 5000;
int columnas = N_pixels;
int filas = N_pixels;

int main()
{
    // Leector de archivo
    std::ifstream file("Fibras.bin", std::ios::binary);

    std::vector<std::vector<int>> pixels(filas, std::vector<int>(columnas));
    for (int i = 0; i < filas; i++) 
    {
        file.read(reinterpret_cast<char*>(pixels[i].data()), columnas * sizeof(int));
    }

    //----------------------------------------------------------------------------------------------------------------------------
    // Aplicacion Metodo Montecarlo para coorelacion de primer orden

    int iter1 = 0, In_iter1 = 0, Out_iter1 = 0;

    #pragma omp parallel for reduction(+:In_iter1, Out_iter1, iter1)
    for(int i = 0; i < N_points; i++)
    {
        int x = Random::get(0, columnas-1);
        int y = Random::get(0, filas-1);

        // Verificador punto interior o exterior
        if(pixels[x][y] == 1)
        {
            In_iter1++;
        }
        else
        {
            Out_iter1++;
        }
        iter1++;
    }
    double S_1 = (double)In_iter1 / iter1;
    std::cout << "Phi 1 = " << S_1 << std::endl;
    std::cout << "Phi 1 cuadrado = " << S_1*S_1 << std::endl;
    std::cout << In_iter1 << std::endl;
    std::cout << iter1 << std::endl;

    //----------------------------------------------------------------------------------------------------------------------------
    // Aplicacion montecarlo para coorelacion de dos puntos

    int iter = 0, In_iter = 0, Out_iter = 0, Mid_iter = 0;
    // Longitud maxima linea en pixeles
    int Longitud = 1000; // Crasheo a partir de 40 en intervalo

    // // --- METODO INTERVALO ---
    // #pragma omp parallel for reduction(+: iter, In_iter, Out_iter, Mid_iter)
    // for(int i = 0; i < N_points; i++)
    // {
    //     // Primer punto
    //     int x = Random::get(0, columnas-1);
    //     int y = Random::get(0, filas-1); 
    //     // int x = filas-1;
    //     // int y = filas-1;
        
    //     // Verificacion 
    //     // std::cout<< "x = " << x << ", y = " << y << std::endl;

    //     // Limites exteriores
    //     // bool Limite_superior = y < Longitud;
    //     // bool Limite_inferior = 1 + filas - y < Longitud;
    //     // bool Limite_izquierdo = x < Longitud;
    //     // bool Limite_derecho = 1 + columnas - x < Longitud;

    //     int Lado = 2*Longitud + .5, N;
    //     int Intervalo[Lado][Lado];
    //     // Relleno intervalo
    //     for(int x_pos = -Longitud; x_pos <= Longitud; x_pos++)
    //     {
    //         for(int y_pos = -Longitud; y_pos <= Longitud; y_pos++)
    //         {
    //             int X = x + x_pos;
    //             int Y = y + y_pos;
    //             if(x+x_pos > columnas - 1){X -= filas;}
    //             if(y+y_pos > filas - 1){Y -= filas;}
    //             if(x+x_pos < 0){X += filas;}
    //             if(y+y_pos < 0){Y += filas;}
    //             Intervalo[x_pos][y_pos] = pixels[X][Y];
    //             // std::cout << Intervalo[x_pos][y_pos];
    //         }
    //         // std::cout  << std::endl;
    //     }
    //     // std::cout << iter << std::endl;
    //     // Linea interior
    //     int x_2 = Random::get(0, Lado),y_2 = Random::get(0, Lado);
        
    //     if(pixels[x][y] == 1 && Intervalo[x_2][y_2] == 1){In_iter++;}
    //     if(pixels[x][y] == 0 && Intervalo[x_2][y_2] == 0){Out_iter++;}
    //     else{Mid_iter++;}
    //     iter++;
    // }// End paralle region


    // --- METODO POLAR ---

    static double PI = 3.14159265359;
    #pragma omp parallel for reduction(+: iter, In_iter, Out_iter, Mid_iter)
    for(int i = 0; i < N_points; i++)
    {
        // Primer punto
        int x = Random::get(0, columnas-1);
        int y = Random::get(0, filas-1);

        // Angulo hacia 2do punto
        double Theta = Random::get(-PI,PI);
        int X = x + Longitud * cos(Theta);
        int Y = y + Longitud * sin(Theta);

        // Condiciones de contorno
        if(X > columnas - 1){X -= filas;}
        if(Y > filas - 1){Y -= filas;}
        if(X < 0){X += filas;}
        if(Y < 0){Y += filas;}

        // // Condiciones de contorno Intento solucion Longitud mayor a N_pixels, restando el equivalente
        // int N = Longitud/filas;
        // std::cout <<"N = "<< N << std::endl;
        // if(X > columnas - 1){X -= N*filas*cos(Theta);}
        // if(Y > filas - 1){Y -= N*filas*sin(Theta);}
        // if(X < 0){X += N*filas*cos(Theta);}
        // if(Y < 0){Y += N*filas*sin(Theta);}

        // Conteo S2
        if(pixels[x][y] == 1 && pixels[X][Y] == 1){In_iter++;}
        if(pixels[x][y] == 0 && pixels[X][Y] == 0){Out_iter++;}
        else{Mid_iter++;}
        iter++;

    }// End parallel region

    double phi2 = (double)In_iter / (double)iter;
    std::cout << "Phi 2 = " << phi2 << std::endl;
    std::cout << "In = " << In_iter<< std::endl;
    std::cout << "Out = " << Out_iter<< std::endl;
    std::cout << "Mid = " << Mid_iter << std::endl;
}