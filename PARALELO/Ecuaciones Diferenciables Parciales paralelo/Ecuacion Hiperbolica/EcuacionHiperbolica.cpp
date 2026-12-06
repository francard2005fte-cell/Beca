#include <iostream>
#include <cmath>
#include <fstream>
#include <vector>
#include <omp.h>

#define NTHREADS 4

double g(double x);
double f(double x);
double u(double x, double k, double r);

int main()
{
    double time_start = omp_get_wtime();

    double x1 = 0, x2 = 1, t1 = 0, t2 = 1, h = 0.0005, k = 0.00005, c = 2, alpha = 0, beta = 0;
    const int M = (t2-t1)/k, N = (x2-x1)/h;
    double m[M+1], n[N+1]; // m para tiempo, n para distancia
    m[0] = t1 ; n[0] = x1;
    std::vector<std::vector<double>> U(M+1, std::vector<double>(N+1,0.0));

    std::ofstream file("EcuacionHiperbolica.csv");

    omp_set_num_threads(NTHREADS);
    #pragma omp parallel
    {
        int id = omp_get_thread_num();

        // Intervalos de tiempo
        #pragma omp for schedule(static) 
        for(int i=0;i<M+1;i++)
        {
            m[i] = t1 + i*k;
        }


        // Intervalos de distancias
        #pragma omp for schedule(static)
        for(int i=0;i<N+1;i++)
        {
            n[i] = x1 + i*h;
        }



        double r = c*k/h;

        // #pragma omp for schedule(static) 
        // for(int i=0; i<N+1; i++)
        // {
        //     U[0][i] = alpha;
        //     U[M][i] = beta;

        // }


        // if(r>1){std::cout<< "r mayor a uno, diverge";}


        #pragma omp for schedule(static)
        for(int i=0; i<=N; i++)
        {
            U[0][i] = f(n[i]);
        }


        #pragma omp for schedule(static)
        for(int i=1; i<N; i++)
        {
            U[1][i] = (1 - r*r) * U[0][i] + 0.5 * r*r * (U[0][i+1] + U[0][i-1]) + k * g(n[i]);
        }
        
        for(int j=1; j<M; j++)
        {
            #pragma omp for schedule(static) 
            for(int i=1; i<N; i++)
            {
                U[j+1][i] = 2*(1 - r*r) * U[j][i] + r*r * (U[j][i+1] + U[j][i-1]) - U[j-1][i];
            }
        }

        // for (int i = 1; i<=N+1;i++){file << i;if(i!=N){file<<",";}}

        #pragma omp single
        {
        for(int j = 0; j <= M; j++) // Desde el inicio hasta el final del tiempo
            {
                for(int i = 0; i <= N; i++) // Desde el borde izquierdo al derecho
                {
                    file << U[j][i];
                    if(i < N){ file << ","; } // Coma separadora
                }
                file<< "\n"; // Salto de línea al cambiar de tiempo
                
            }
        }
    double Time = omp_get_wtime() - time_start;
    if(id==0)std::cout << "Tiempo de ejecución: " << Time << " segundos";
    file.close();
    } // end of parallel region

}
    

double g(double x){return 0;}
double f(double x){
    if (0<=x && x<=3./5.){
        return x;}
    else{
        return 1.5 - 1.5*x;}}
double u(double x, double k, double r){
    return (1-r*r)*f(x)+k*g(x)+r*r/2*(f(x-1)+f(x+1));}