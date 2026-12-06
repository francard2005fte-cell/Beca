#include <iostream>
#include <cmath>
#include <fstream>
#include <omp.h>
#include "../include/random.hpp"
#include "vector"
#include <sstream>

//Defino Numero de hilos
#define NTHREADS 8

// Operador del Random
using Random = effolkronium::random_thread_local;


int main()
{
    // DATOS INICIALES
    int N_pixels;
    double Fraccion_real;
    std::ifstream archivo("Condiciones.txt"); archivo >> N_pixels >> Fraccion_real;
    archivo.close();
    static int N_points = 10000000;
    int columnas = N_pixels;
    int filas = N_pixels;
    // Leector de archivo
    std::ifstream file("Fibras.bin", std::ios::binary);

    // std::vector<std::vector<int>> pixels(filas, std::vector<int>(columnas));
    // Matriz en vector unidimencional
    // for (int i = 0; i < filas; i++) 
    // {
    //     file.read(reinterpret_cast<char*>(pixels.data()), columnas * sizeof(int));
    // }
    // file.close();

    std::vector<int> pixels(filas * columnas);

    file.read(reinterpret_cast<char*>(pixels.data()),
            filas * columnas * sizeof(int));
    //----------------------------------------------------------------------------------------------------------------------------
    // Aplicacion Metodo Montecarlo para coorelacion de primer orden

    int iter1 = 0, In_iter1 = 0, Out_iter1 = 0;

    #pragma omp parallel for reduction(+:In_iter1, Out_iter1, iter1)
    for(int i = 0; i < N_points; i++)
    {
        int x = Random::get(0, columnas-1);
        int y = Random::get(0, filas-1);

        // Verificador punto interior o exterior
        if(pixels[y*columnas + x] == 1)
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
    std::cout << "S_1 = " << S_1 << std::endl;
    std::cout << "Francion real = " << Fraccion_real<< std::endl;
    std::cout << In_iter1 << std::endl;
    std::cout << iter1 << std::endl;

    //----------------------------------------------------------------------------------------------------------------------------
    // Aplicacion montecarlo para coorelacion de dos puntos

    // Longitud maxima linea en pixeles
    int Longitud = 500, step = 5, N_Datos = Longitud/step; // Crasheo a partir de 1000 en intervalo

    // Vectores de datos (Longitud, Phi_Cuadrado)
    std::vector<std::vector<double>> Datos(2,std::vector<double>(N_Datos,0));

    static double PI = 3.14159265359;

    int N_points_S2 = 1000000, count = 0;
    std::ofstream file2("Datos2.csv");
    file2 << "Longitudes,Phi_Cuadrado" << std::endl;

    double start_time = omp_get_wtime();
    #pragma omp parallel for schedule(static)
    for (int l = 0; l<Longitud; l+=step)
    {
        int ID = omp_get_thread_num();
        int iter = 0, In_iter = 0, Out_iter = 0, Mid_iter = 0;
        // #pragma omp parallel reduction(+: iter , In_iter , Out_iter , Mid_iter )
        for(int i = 0; i < N_points_S2; i++)
        {
            // Primer punto
            int x = Random::get(0, columnas-1);
            int y = Random::get(0, filas-1);

            // Angulo hacia do punto
            double Theta = Random::get(-PI,PI);
            int X = x + l * cos(Theta);
            int Y = y + l * sin(Theta);

            // Condiciones de contorno Intento solucion Longitud mayor a N_pixels, restando el equivalente
            // int N = Longitud/N_pixels ;
            // // std::cout <<"N = "<< N << std::endl;
            // if(X > columnas - 1){X -= N*N_pixels;}
            // if(Y > filas - 1){Y -= N*N_pixels;}
            // if(X < 0){X += N*N_pixels;}
            // if(Y < 0){Y += N*N_pixels;}
            X = (X % columnas + columnas) % columnas;
            Y = (Y % filas + filas) % filas;

            // Conteo S2
            if(pixels[y*columnas + x] == 1 && pixels[Y*columnas + X] == 1){In_iter++;}
            if(pixels[y*columnas + x] == 0 && pixels[Y*columnas + X] == 0){Out_iter++;}
            else{Mid_iter++;}
            iter++;

        }
        double Phi_Cuadrado = (double)In_iter / (double)iter;
        if(l == 1)
        {

            Datos[0][l] = l;
            Datos[1][l] = Phi_Cuadrado;
        }
        else
        {
        Datos[0][(l)/step] = l;
        Datos[1][(l)/step] = Phi_Cuadrado;
        }
        count++;
    }// End parallel region
    double Final_time = omp_get_wtime() - start_time;
    std::cout<< "Tiempo: "<< Final_time<< std::endl;
    std::cout<< "iteraciones: "<< count<< std::endl;

    double PHI_sum = 0;
    for(int i = 0; i < Longitud/step; i++)
    {
        file2 << Datos[0][i] << "," << Datos[1][i]<< std::endl;
        PHI_sum += Datos[1][i];
    }
    std::cout<<"S_2_Inicial = "<<Datos[1][0]<<". Error S2_ Real = " << Datos[1][0] - Fraccion_real<<std::endl;
    std::cout<<"S_2_Final = "<<Datos[1][N_Datos-1] << ". Error_S2 Real = " << Datos[1][N_Datos-1]-Fraccion_real*Fraccion_real<<std::endl;
    file2.close();
    std::cout<<"Datos Guardados"<<std::endl;
}