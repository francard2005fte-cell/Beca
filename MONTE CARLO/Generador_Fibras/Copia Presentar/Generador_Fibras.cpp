#include <fstream>
#include <iostream>
#include "../include/random.hpp"
#include <vector>
#include <algorithm>
#include <cstdio>

#define NTHREADS 8

using Random = effolkronium::random_thread_local;

/*
Creacion de modelo de corte perpendicular de material compuesto por fibras perfectamente circulares de radio R que no se pueden superponer
El cual retorne a un archivo csv conteniendo las coordenadas de su centro (x,y) y el radio individual
*/

double Condicion(double x, double y, int x0, int y0, double r,double Relacion)
{
    double termino_1 = pow((x-(x0*Relacion))/(r),2);
    double termino_2 = pow((y-(y0*Relacion))/(r),2);
    return termino_1 + termino_2 <=1;
}

double Verificador_interseccion(double x1, double y1, double R1, double x2, double y2, double R2)
{
    int In_iter = 0, total_hits = 0, N_Points = 1000;
    double x_test, y_test;
    int independiente = 1;

    double R = std::max(R1, R2);
    // Delimitacion intervalo Fijado en la primer particula
    double Lado_inf = std::min(y1,y2) - R;
    double Lado_sup = std::max(y1,y2) + R;
    double Lado_izq = std::min(x1,x2) - R;
    double Lado_drc = std::max(x1,x2) + R;

    double Area = (Lado_drc - Lado_izq) * (Lado_sup - Lado_inf);

    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> distribucion(Lado_izq, Lado_drc);

    for(int i = 0; i < N_Points; i++)
    {
        x_test = distribucion(gen);
        y_test = distribucion(gen);

        if(Condicion(x1, y1, x_test, y_test, R1,1.0) && Condicion(x2, y2, x_test, y_test, R2,1.0))
        {
            return independiente = 0;
        }
    }
    return independiente;
}

int main()
{
    double Lado = 100, x, y, R1, Modulo_r; //cm
    double N_fibras_max = 100;
    double Radio_max = 5;
    double Radio_min = 5;
    int Fibras_iter = 0;
    int intentos = 0, iter = 0;
    std::vector<std::vector<double>> Fibras(3,std::vector<double>(N_fibras_max, 0.0)); // (x, y, R)

    // std::ofstream file("Fibras.csv");
    // file << "X_POS,Y_POS,Radio" << std::endl;
    // Random::seed(12349);
    // std::random_device (rd);
    // unsigned int rd = 2020418691;
    // Capturamos el valor generado por el hardware
    // unsigned int semilla = rd(); 

    // // La imprimimos para saber cuál se usó
    // std::cout << "Semilla utilizada: " << rd() << std::endl;
    // std::mt19937 gen(rd());
    
    while(Fibras_iter < N_fibras_max)
    {
        R1 = Radio_max;
        printf(".");
        // std::uniform_int_distribution<> distribucion2(0, Lado-1);
        R1 = Random::get(Radio_min,Radio_max);
        
        x = Random::get(0.0, Lado);
        y = Random::get(0.0, Lado);
        // x = distribucion2(gen);
        // y = distribucion2(gen);
        int independiente = 1;

        // Compruebo que no exista interseccion con anteriores fibras
        for(int j = 0; j <= Fibras_iter; j++)
        {
            std::cout << "in";
            double R2 = Fibras[2][j];
            double x0 = Fibras[0][j];
            double y0 = Fibras[1][j];
            if(sqrt((x0-x)*(x0-x)+(y0-y)*(y0-y)) < R1+R2) 
            {
                // independiente *= Verificador_interseccion(x, y, R1, x0, y0, R2);
                independiente = 0;
            }
        }
        if (independiente == 1)
        {
            Fibras[0][Fibras_iter] = x;
            Fibras[1][Fibras_iter] = y;
            Fibras[2][Fibras_iter] = R1;
            printf("Fibra agregada \n");
            Fibras_iter ++;
        }
        iter ++;
        if(iter == 1999){std::cout<<"limite intentos"<<std::endl;break;}
    }
    std::cout << Fibras_iter << std::endl;

    double Area_Fibras = 0;
    static double PI = 3.14159265359;
    // Porcentaje Area interior Real
    for (int i = 0; i < N_fibras_max; i++)
    {
        Area_Fibras += PI*Fibras[2][i]*Fibras[2][i];
    }
    std::cout<< "Area real Fibras = " << Area_Fibras/(Lado*Lado) << std::endl;

    // Generador Matiz 1/0 de N_pixels * N_pixels; Si el punto cae dentro de una fibra, se denotara como 1 sino como 0
    static int N_pixels = 1000;
    double Relacion = Lado/N_pixels;
    std::vector<std::vector<int>> pixels(N_pixels,std::vector<int>(N_pixels,0));
    // #pragma omp parallel 
    {
        // #pragma omp for schedule(static)
        for (int i = 0; i < N_pixels; i++)
        {
            for(int j = 0; j < N_pixels; j++)
            {
                for(int Fibra = 0; Fibra < N_fibras_max; Fibra++)
                {
                    if (Condicion(Fibras[0][Fibra], Fibras[1][Fibra], i, j, Fibras[2][Fibra],Relacion))
                    {
                        pixels[i][j] = 1;
                    }
                }
            }
        }
    }//end parallel region
    // for(int i = 0; i< N_pixels; i++)
    // {
    //     for(int j = 0; j < N_pixels ; j++)
    //     {
    //         file << pixels[i][j]<< ",";
    //     }
    //     file << std::endl;
    // }
    // file.close();
// Asegúrate de que el archivo se abra en modo BINARY

// Abre el archivo .bin
    std::ofstream file("Fibras.bin", std::ios::binary);

    // Verifica que exista el archivo y se este editando
    if (file.is_open()) {
        // for para reescribir cada fila
        // #pragma omp parallel for
        for (int i = 0; i < N_pixels; i++) {
            // Guardamos la fila completa como un bloque de memoria
            // Convierto puntero int* a char* para que write trabaje en bytes
            // Define el tamaño del archivo
            file.write(reinterpret_cast<const char*>(pixels[i].data()), pixels[i].size() * sizeof(int));
        }
        file.close();
        std::cout << "Archivo binario guardado exitosamente." << std::endl;
    }
}