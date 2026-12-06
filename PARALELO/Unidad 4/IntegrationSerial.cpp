#include <iostream>
#include <omp.h>

static long num_steps = 100000000;
double step;

int main()
/**
 * Integracion mediante la sumatoria de rectangulos delta x * f(xmedio)
 * @param f funcion a integrar
 * @param x variable independiente
 * @param M cantidad de subintervalos
 * @param x1,x2 intervalo de x
 * 
 */
{
    int i;
    double x,pi,sum=0.0;
    double start_time, run_time;

    step = 1.0 / (double) num_steps;
    start_time = omp_get_wtime();

    for(i=0; i<num_steps; i++)
    {
        x=(i+0.5)*step;
        sum += 4.0/(x*x+1.0);
    }
    pi = sum*step;
    run_time = omp_get_wtime() - start_time;
    std::cout<< "Pi = "<<pi<< "\n" << "calculated in: "<<run_time;
}