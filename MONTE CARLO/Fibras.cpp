#include <cmath>
#include <iostream>
#include <omp.h>
#include "include/random.hpp"

using Random = effolkronium::random_thread_local;

#define NTHREADS 8;

double Condicion(double x, double y, double x0, double y0, double d)
{
    double termino_1 = pow((x-x0)/(d/2),2);
    double termino_2 = pow((y-y0)/(d/2),2);
    return termino_1 + termino_2 <=1;
}

int main()
{
    double d = 5; //Diametro Fibras
    double Lado = 50; // Lado del cuadrado
    double N_Fibras = 20; // Numero de fibras
    double N_points = 100000; // Numero de puntos
    int Cont_cond = 0, Num_fibras = 0;

    std::vector<std::vector<double>> Posiciones_Fibras(2,std::vector<double>(N_Fibras,0.0));     // Vector posicion (x,y)

    //Creamos las fibras y guardamos la condicion de cada una
    for(int i=0; i < N_Fibras; i++)
    {
        int Interseccion = 0;
        double X_Fibras = Random::get(-Lado,Lado);
        double Y_Fibras = Random::get(-Lado,Lado);
        for(int j = 0; j < i ; j++)
        {
            double R1 = sqrt(X_Fibras*X_Fibras + Y_Fibras*Y_Fibras);
            double R2 = sqrt(Posiciones_Fibras[0][j]*Posiciones_Fibras[0][j] + Posiciones_Fibras[1][j]*Posiciones_Fibras[1][j]);
            if (abs(R1-R2)<d/2)
            {
                Interseccion = 1;
                
            }
        }
        if (Interseccion != 1)
        {
            Posiciones_Fibras[0][i] = Random::get(-Lado,Lado);
            Posiciones_Fibras[1][i] = Random::get(-Lado,Lado);
            Num_fibras++;
        }
    }

    // Metodo montecarlo para coorelacion S
    double x_test, y_test, x0, y0, phi;
    int Fibras_iter = 0, iter = 0;
    for(int i = 0; i < N_points ; i++)
    {
        x_test = Random::get(-Lado,Lado);
        y_test = Random::get(-Lado,Lado);

        for(int j = 0; j < N_Fibras; j++)
        {
            x0 = Posiciones_Fibras[0][j];
            y0 = Posiciones_Fibras[0][j];
            if(Condicion(x_test, y_test, x0, y0, d))
            {
                Fibras_iter++;
            }
        }
    }
    phi = Fibras_iter / N_points;
    std::cout << Fibras_iter << std::endl;
    std::cout << "Porcentaje S2: " << phi << std::endl;
    std::cout << "Numero de Fibras: " << Num_fibras << std::endl;
}
