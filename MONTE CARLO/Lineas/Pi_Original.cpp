#include <iostream>
#include <cmath>
#include <omp.h>
#include <fstream>
#include "include/random.hpp"

#define NTHREADS 1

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
    //El theta generado va a depender de la posicion relativa del Punto 0, La cual estara dada por la distancia a la pared mas cercana
    int Cuadrante;
    double phi = atan(y/x); //angulo entre x+ y r
    double beta, beta_x, beta_y;    // Angulo condicional de theta
    double theta;   // Angulo del cual nacera P1


    // Diferenciacion de cuadrante
    if(x>=0 && y>=0)
    {
        Cuadrante=1; 
    }
    if(x<0 && y>0)
    {
        Cuadrante=2;
        phi+=PI/2;
    }
    if(x<0 && y<0)
    {
        Cuadrante=3;
        phi+=PI;
    }
    if(x>0 && y<0)
    {
        Cuadrante=4;
        phi+=3/4*PI;
    }

    // Diferenciacion Posicion mas cercana a la pared
    double x_relativa = R - abs(x);
    double y_relativa = R - abs(y);
    double r_relativa = sqrt(x_relativa*x_relativa + y_relativa*y_relativa);

    // No hay condicion para theta
    if(x_relativa >= l && y_relativa>=l) 
    {
        theta = Random::get(-PI,PI); //Radianes
    }
    // Condicion al rededor de x
    if(x_relativa < l && y_relativa>=l) 
    {
        beta = acos(x_relativa/l);
        theta = Random::get(phi+beta, phi-beta); //Radianes
    }
    // Condicion al rededor de y
    if(x_relativa >= l && y_relativa<l) 
    {
        beta = acos(y_relativa/l);
        theta = Random::get(phi+beta, phi-beta); //Radianes
    }
    // Condicion al rededor de x y de y
    if(x_relativa < l && y_relativa < l)
    {
        // Angulos conmdicionales de x e y
        beta_x = acos(x_relativa/l);
        beta_y = acos(y_relativa/l);

        double Area_total = 2*PI - 2*(beta_x+beta_y);
        double Area_grande = 2*PI -(PI/2 + beta_x + beta_y);

        // Diferenciacion cantidad de intervalos 
        if(r_relativa < l)  // El intervalo es grande desde la interseccionde x hasta la de y o al reves
        {
            // Cual beta va primero?
            if(abs(beta_x+2*PI) > abs(beta_y + 2*PI))
            {
                theta = Random::get(phi+beta_x,phi-beta_y);
            }
            else
            {
                theta = Random::get(phi+beta_y,phi-beta_x);
            }
        }
        else        // El intervalo esta dividido en 3 zonas, la restringida por x, la por y y la apta intermedia
        {
            //Creo un booleano independiente para este caso
            if(Random::get<bool>()) //la probabilidad que caiga en cada parte
                theta = Random::get(phi+ beta_y, phi- beta_x);
            else
            {
                theta = Random::get(phi+ beta_x, phi- beta_y);
            }
            theta = 0;
        }
    }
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
    int R = 1.0;
    float l = 0.01;
    int N_puntos = 1000000;

    //  Puntos
    float x, y, x1, y1, r, r1;

    // Contadores de lineas
    int iter = 0, In_iter = 0, Mid_iter = 0, Out_iter = 0;

    double Start_Time = omp_get_wtime();
    omp_set_Part_threads(NTHREADS);
    #pragma omp parallel
    {
        int id = omp_get_thread_Part();

        #pragma omp for reduction(+:In_iter,Out_iter) schedule(static)
        for(int i = 0; i < N_puntos ; i++)
        {
            x = Punto_0(R, l);
            y = Punto_0(R, l);
            r = sqrt(x*x+y*y);
            r1 = sqrt(x1*x1+y1*y1);
            
            double Theta = Punto_1(x, y, R, l);
            x1 = x + l * cos(Theta);
            y1 = y + l * sin(Theta);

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
    } // End parallel region
    double Time_parallel = omp_get_wtime() - Start_Time;

    double pi = 4* (double)In_iter/N_puntos;

    std::cout<< "Pi: "<< pi << "\n" << "Tiempo: "<< Time_parallel<< "\n" << "Diferencia: " << PI-pi << "\n" << "Partero de hilos: " << NTHREADS << "\n";
    std::cout<< "interior: " << In_iter << "\n" << "Medio: " << Mid_iter << "\n" << "Exterior: " << Out_iter << "\n";

    
}