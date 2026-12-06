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




int main()
{
    // DATOS INICIALES
    static int N_points = 10000000;
    int N_pixels, Fraccion_real;
    std::ifstream archivo("Condiciones.txt"); archivo >> N_pixels >> Fraccion_real;
    archivo.close();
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

    //----------------------------------------------------------------------------------------------------------------------------
    // Aplicacion montecarlo para coorelacion de dos puntos

    // Longitud maxima linea en pixeles
    int r1 = 500, r2 = 500, step = 25, N_Datos_r1 = r1/step, N_Datos_r2 = r2/step; // Crasheo a partir de 1000 en intervalo

    // Vectores de datos (Longitud, Phi_Cuadrado)
    std::vector<double> Datos(N_Datos_r1*N_Datos_r2);
    std::vector<int> Longitud1(N_Datos_r1);
    std::vector<int> Longitud2(N_Datos_r2);

    static double PI = 3.14159265359;

    int N_points_S2 = 100000, count = 0;

    double start_time = omp_get_wtime();
    // Variacion primera longitud
    #pragma omp parallel for schedule(static)
    for (int l1 = 0; l1<r1; l1+=step)
    {
        //Variacion segunda Longitud
        for(int l2 = 0; l2 < r2; l2+=step)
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
                // double Theta1 = Random::get(-PI,PI);
                double Theta1 = 0;
                int X1 = x + l1 * cos(Theta1);
                int Y1 = y + l1 * sin(Theta1);

                // Tercer punto 
                double Theta2 = 0.0 * (PI/180.0); // Cargo en grados
                int X2 = x + l2 * cos(Theta2);
                int Y2 = y + l2 * sin(Theta2);

                // Elimino limite de longitud
                X1 = (X1 % columnas + columnas) % columnas;
                Y1 = (Y1 % filas + filas) % filas;
                X2 = (X2 % columnas + columnas) % columnas;
                Y2 = (Y2 % filas + filas) % filas;

                // Conteo S3
                if(pixels[y*columnas + x] == 1 && pixels[Y1*columnas + X1] == 1 && pixels[Y2*columnas+X2] == 1){In_iter++;}
                iter++;

            }
            double Phi_Cubo = (double)In_iter / (double)iter;
            if(l1 == 1 || l2 == 1)
            {
                Longitud1[l1] = l1;
                Longitud2[l2] = l2;
                Datos[l1*N_Datos_r1+l2] = Phi_Cubo;
            }
            else
            {
            Longitud1[l1/step] = l1;
            Longitud2[l2/step] = l2;
            Datos[(l1)/step*N_Datos_r1+(l2)/step] = Phi_Cubo;
            }
            count++;
        }
    }// End parallel region
    double Final_time = omp_get_wtime() - start_time;
    std::cout<< "Tiempo: "<< Final_time<< std::endl;

    // Guardado de Datos
    std::ofstream file2("Resultados_Superficie.bin", std::ios::binary);

    if (file2.is_open()) {
        // IMPORTANTE: Solo escribe lo que realmente calculaste
        // Datos.size() debería ser 100 (10x10)
        file2.write(reinterpret_cast<const char*>(Datos.data()), Datos.size() * sizeof(double));
        file2.close();
        std::cout << "Archivo binario generado con " << Datos.size() << " doubles." << std::endl;
    }
}