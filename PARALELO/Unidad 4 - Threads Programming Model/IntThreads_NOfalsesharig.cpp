#include <iostream>
#include <omp.h>

#define NTHREADS 4
#define CBLK 8

static long num_steps = 100000000;
double step;

int main()
/**
 * Integracion mediante la sumatoria de rectangulos delta x * f(xmedio)
 * @param f funcion a integrar
 * @param x variable independiente
 * @param num_steps cantidad de subintervalos
 * @param x1,x2 intervalo de x
 */
{
    double pi;
    double start_time, run_time, actual_nthreads;

    step = 1.0 / (double) num_steps;
    start_time = omp_get_wtime();
    
    omp_set_num_threads(NTHREADS);// Defino numero de hilos
    double sum[NTHREADS][CBLK] = {0.0};
    #pragma omp parallel
    {
        int i, num_threads = omp_get_num_threads(), ID = omp_get_thread_num();
        double x;

        if(ID == 0) actual_nthreads = num_threads;

        // Limita intervalos para cada hilo en subconjuntos 1,2,3,4
        int istart = ID * (num_steps / num_threads);
        int iend = (ID + 1) * (num_steps / num_threads);
        //for para cada hilo
        for(i=istart; i<iend; i++)
        {
            x=(i+0.5)*step;
            sum[ID][0] += 4.0/(x*x+1.0);
        }
        std::cout<<"Thread "<<ID<<" sum = "<<omp_get_wtime()-start_time<<"\n";
    }//end parallel region
    for(int i=0; i<actual_nthreads; i++)pi+=sum[i][0]*step;
    run_time = omp_get_wtime() - start_time;
    std::cout<< "Pi = "<<pi<< "\n" << "calculated in: "<<run_time;
}