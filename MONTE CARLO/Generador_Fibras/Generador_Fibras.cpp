#include <fstream>
#include <iostream>
#include "../include/random.hpp"
#include <vector>
#include <algorithm>
#include <cstdio>

#define NTHREADS 8

using Random = effolkronium::random_thread_local;
auto engine = effolkronium::random_static::get_engine();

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

int main()
{
    double Lado = 50, x, y,x_sim, y_sim, R1, count = 0; //cm
    double N_fibras_max = 5000;
    double Radio_max = 1;
    double Radio_min = 3;
    int Fibras_iter = 0;
    int intentos = 0, iter = 0;
    std::vector<std::vector<double>> Fibras(3,std::vector<double>(2*N_fibras_max, 0.0)); // (x, y, R)

    // std::ofstream file("Fibras.csv");
    // file << "X_POS,Y_POS,Radio" << std::endl;
    // Random::seed(12345);
    // std::cout<<"Semilla:" << engine<<std::endl;
    // std::random_device (rd);
    // unsigned int rd = 2020418691;
    // Capturamos el valor generado por el hardware
    // unsigned int semilla = rd(); 

    // // La imprimimos para saber cuál se usó
    // std::cout << "Semilla utilizada: " << rd() << std::endl;
    // std::mt19937 gen(rd());
    double Area_Fibras = 0;
    static double PI = 3.14159265359;

    while(count < N_fibras_max || Area_Fibras/(Lado*Lado) < 0.5)
    {
        R1 = Radio_max;
        printf(".");
        // std::uniform_int_distribution<> distribucion2(0, Lado-1);
        R1 = Random::get(Radio_min,Radio_max);
        
        // Generacion primer punto aleatorio
        x = Random::get(0.0, Lado);
        y = Random::get(0.0, Lado);
        // x = distribucion2(gen);
        // y = distribucion2(gen);
        
        int independiente = 1;  // Determina si la fibra creada se interpone con otra
        int exterior = 0; // Determina si la fibra creada se interpone con un borde
        
        // Generador Fibra de simeria
        x_sim = x; y_sim = y;
        if (x < R1){x_sim = x + Lado;exterior ++;}
        if (y < R1){y_sim = y + Lado;exterior ++;}
        if (Lado-1-x < R1){x_sim = x - Lado;exterior ++;}
        if (Lado-1-y < R1){y_sim = y - Lado;exterior ++;}

        // std::cout<<"Exterior: " <<exterior<<std::endl;
        // std::cout << "X: "<<x<<", Y: " << y << std::endl;
        // std::cout << "X sim: "<<x_sim<<", Y sim: " << y_sim << std::endl;

        // Compruebo que no exista interseccion con anteriores fibras
        for(int j = 0; j <= Fibras_iter; j++)
        {
            double R2 = Fibras[2][j];
            double x0 = Fibras[0][j];
            double y0 = Fibras[1][j];
            if(sqrt((x0-x)*(x0-x)+(y0-y)*(y0-y)) < R1+R2 || sqrt((x0-x_sim)*(x0-x_sim)+(y0-y_sim)*(y0-y_sim)) < R1+R2) 
            {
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
            if(exterior == 1)
            {
                Fibras[0][Fibras_iter] = x_sim;
                Fibras[1][Fibras_iter] = y_sim;
                Fibras[2][Fibras_iter] = R1;
                printf("Fibra simetrica agregada \n");
                Fibras_iter++;
            }
            count ++;
            if(exterior == 2)
            {
                Fibras[0][Fibras_iter] = x_sim;
                Fibras[1][Fibras_iter] = y;
                Fibras[2][Fibras_iter] = R1;
                printf("Fibra simetrica agregada \n");
                Fibras_iter++;
                Fibras[0][Fibras_iter] = x;
                Fibras[1][Fibras_iter] = y_sim;
                Fibras[2][Fibras_iter] = R1;
                printf("Fibra simetrica agregada \n");
                Fibras_iter++;
            }
            Area_Fibras += R1*R1*PI;
        }
        iter ++;
        if(iter == 50000){std::cout<<"limite intentos"<<std::endl;break;}
    }
    std::cout<<"N_Fibras: " <<Fibras_iter<<std::endl;

    double Fraccion = Area_Fibras/(Lado*Lado);
    // Porcentaje Area interior Real
    std::cout<< "Area real Fibras = " << Fraccion << std::endl;

    // Generador Matiz 1/0 de N_pixels * N_pixels; Si el punto cae dentro de una fibra, se denotara como 1 sino como 0
    static int N_pixels = 1000;
    double Relacion = Lado/N_pixels;
    // std::vector<std::vector<int>> pixels(N_pixels,std::vector<int>(N_pixels,0));
    std::vector<int> pixels(N_pixels * N_pixels);
    // #pragma omp parallel 
    {
        #pragma omp parellel for schedule(static)
        for (int i = 0; i < N_pixels; i++)
        {
            for(int j = 0; j < N_pixels; j++)
            {
                for(int Fibra = 0; Fibra < 2*N_fibras_max; Fibra++)
                {
                        if (Condicion(Fibras[0][Fibra], Fibras[1][Fibra], i, j, Fibras[2][Fibra],Relacion)) 
                        {
                            pixels[i*N_pixels + j] = 1;
                        }
                }
            }
        }
    }//end parallel region

    std::ofstream file3("Condiciones.txt");
    file3 << N_pixels << " " << Fraccion;
    file3.close();

// Abre el archivo .bin
    std::ofstream file("Fibras.bin", std::ios::binary);

    
    file.write(reinterpret_cast<const char*>(pixels.data()),
            N_pixels * N_pixels * sizeof(int));

    file.close();
    std::cout << "Archivo binario guardado exitosamente." << std::endl;
}