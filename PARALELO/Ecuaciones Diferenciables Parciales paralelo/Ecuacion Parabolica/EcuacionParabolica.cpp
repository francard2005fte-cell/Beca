#include <iostream>
#include <cmath>
#include <fstream>
#include <vector>
#include <omp.h>

/** 
* Resolucion ecuacion de derivadas parciales parabolica (del calor) du/dt = c**2 * d(du/dx)/dx

* @param x1,x2 intervalo de longitudes
* @param t1,t2 intervalo de tiempo
* @param N Cantidad de intervalos de x
* @param M Cantidad de intervalos de t
* @param h paso de longitud
* @param k paso de tiempo
* @param X Conjunto Longitud
* @param T Conjunto Tiempo
*/

#define NTHREADS 4

double f(double x);           // Funcion u(x, t=0)
double g1(double t, double c1);       // Funcion ut(x=0, t)
double g2(double t, double c2);       // Funcion ut(x=a, t)

int main()
{
    const int N = 6000, M = 11000;
    double x1=0.,x2=1.,t1=0.,t2=0.2,c1=0.,c2=0.,X[N],T[M];
    double h = (x2-x1)/N, k = (t2-t1)/M;

    // Matriz solucion
    std::vector <std::vector <double>> U(M, std::vector <double> (N,0.0));

    std::ofstream file("EcuacionParabolica.csv");

    double time_start = omp_get_wtime();
    omp_set_num_threads(NTHREADS);
    #pragma omp parallel
    {
        // Conjuntos longitud, tiempo
        #pragma omp for schedule(static)
        for(int i=0; i<=N;i++){X[i]=x1+i*h;}
        #pragma omp for
        for(int i=0; i<=M;i++){T[i]=t1+i*k;}

        // Relleno primera fila
        #pragma omp for schedule(static)
        for(int i=1; i<N-1; i++)
        {
            U[0][i] = f(X[i]);
        }

        // Correccion de bordes y llenado de las demas filas
        for(int j = 0; j<M-1; j++)
        {
            U[j][0] = g1(T[j],c1);
            U[j][N-1] = g2(T[j],c2);
            #pragma omp for schedule(static)
            for(int i = 1; i<N-1; i++)
            {
                U[j+1][i] = (U[j][i+1]+U[j][i-1])/2;
            }
        }

        // Guardado en archivo csv


    }//end parallel region
    for(int j=0; j<M; j++)
    {
        for(int i=0; i<N; i++)
        {
            file << U[j][i];
            if(i < N){file<<",";}
        }
        file << "\n";
    }

    file.close();
    double time_end = omp_get_wtime() - time_start ;
    std::cout << "Tiempo de ejecución: " << time_end << " segundos" << std::endl;
}

double f(double x){return 4*x - 4* (x*x);}
double g1(double t, double c1){return c1;}
double g2(double t, double c2){return c2;}