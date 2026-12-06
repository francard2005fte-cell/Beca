#include <iostream>
#include <cmath>
#include <omp.h>
#include <fstream>
#include "include/random.hpp"
#include <algorithm>

#define NTHREADS 8

// Usamos el thread_local, ideal para simulaciones Partéricas concurrentes
using Random = effolkronium::random_thread_local;

int Lado_Espacio_Total = 5, a = 2, b = 2, N_Points = 100000, m = 2;

double particle(int x0, int y0, double a ,double b ,int m, double x, double y)
{
    /*Funcion super-elipce
    a; Ancho
    b; Largo
    m; Curvatura
     */

    int exponente = 2*m;
    double termino_x = pow(abs((x-x0)/a),exponente);
    double termino_y = pow(abs((y-y0)/b),exponente);
    return termino_x + termino_y <= 1.0;
}

double Punto_random(double Inicio_intervalo, double Final_intervalo)
{
    /*
    Generador punto random en un cuadrado de lados dados
    */
    double Punto = Random::get(Inicio_intervalo, Final_intervalo);
    return Punto;
}

struct Resultado {
    double area_interseccion;
    double centroide_x;
    double centroide_y;
    int total_hits;
    // Estos vectores guardarán TODOS los puntos interiores
    std::vector<double> puntos_x;
    std::vector<double> puntos_y;
};

Resultado Verificador_interseccion(double x1, double y1, double x2, double y2)
{
    Resultado res;
    res.total_hits = 0;
    res.area_interseccion = 0;

    int In_iter = 0, iter = 0;
    double x_test = 0, y_test = 0, Area_interior, Phi, x_in = 0, y_in = 0;
    std::vector <std::vector <double>> In_points(2,std::vector <double>(N_Points, 0.0));
    std::vector <double> Centroide_Area(2);

    // Delimitacion intervalo Fijado en la primer particula
    double Lado_inf = std::min(y1,y2) - b;
    double Lado_sup = std::max(y1,y2) + b;
    double Lado_izq = std::min(x1,x2) - a;
    double Lado_drc = std::max(x1,x2) + a;

    double Area = (abs(Lado_drc) + abs(Lado_izq)) * (abs(Lado_inf) + abs(Lado_sup));

    for(int i = 0; i < N_Points; i++)
    {
        x_test = Random::get(Lado_izq, Lado_drc);
        y_test = Random::get(Lado_inf, Lado_sup);


        if(particle(x1, y1, a, b, m, x_test, y_test) && particle(x2, y2, a, b, m, x_test, y_test))
        {
            res.total_hits ++;

            x_in += x_test;
            y_in += y_test;

            res.puntos_x.push_back(x_test);
            res.puntos_y.push_back(y_test);

        }
    }
// Si hubo choque, calculamos los datos finales y los metemos en la caja
    if (res.total_hits > 0) {
        double Phi = (double)res.total_hits / N_Points;
        res.area_interseccion = Area * Phi;
        res.centroide_x = x_in / res.total_hits;
        res.centroide_y = y_in / res.total_hits;
    }

    return res; // Devolvemos la caja completa con todo adentro
}


int main()
{
    // Funcion de resolucion si dos particulas se superponen o no mediante metodo de Monte Carlo dentro de un cuadrado


    // Posiciones iniciales de particulas
    double Particula1_x = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);
    double Particula1_y = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);
    double Particula2_x = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total); 
    double Particula2_y = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);

    Resultado Datos = Verificador_interseccion(Particula1_x, Particula1_y, Particula2_x, Particula2_y);
    std::ofstream file("Puntos.csv");
    if (Datos.total_hits > 0)
    {
        std::cout << "SUPERPOSICION, Area interseccion: " << Datos.area_interseccion << std::endl;
        std::cout << "Centroide de area : (" << Datos.centroide_x << " , " << Datos.centroide_y << ")" << std::endl;


        file << "ValoresX,ValoresY, ValoresCentroideX, ValorCentroideY,Part_1.X,Part_1.Y,Part_2.X,Part_2.Y"<< std::endl;
        for(int i = 0; i< N_Points; i++)
        {
            file << Datos.puntos_x[i] << ","<<Datos.puntos_y[i];
            if(i==0) 
            {
            file << "," << Datos.centroide_x << ","<< Datos.centroide_y;
            file <<","<<Particula1_x<<","<<Particula1_y<<","<<Particula2_x<<","<<Particula2_y ;
            }
            file << std::endl;
        }
    }
    else
    {
        std::cout << "NO EXISTE INTERSECION" << std::endl;
    }
    file.close();
}