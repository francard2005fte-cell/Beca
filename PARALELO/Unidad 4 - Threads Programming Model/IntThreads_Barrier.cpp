#include <iostream>
#include <omp.h>
const double num_steps = 100000000;
double step;

int main ()
{
    int i, j, nthreads;
    double pi, full_sum = 0.0;
    double start_time, run_time;

    step = 1.0/(double)num_steps;
    full_sum = 0.0;
    start_time = omp_get_wtime();
    #pragma omp parallel
    {
        int i, id = omp_get_thread_num(), num_threads = omp_get_num_threads();
        double x, partial_sum = 0.0;

        // hacemos que solo el primer hilo establkezca nthreds
        if (id == 0) nthreads = num_threads;

        for(i = id; i<num_steps; i+=nthreads)
        {
            x = (i + 0.5) * step;
            partial_sum += 4.0 / (1.0 + x*x);
        }
    #pragma omp critical
        full_sum += partial_sum;
    }//end parallel region
    pi = step*full_sum;
    run_time = omp_get_wtime() - start_time;
    std::cout << "Pi = " << pi << "\n" << "calculated in: " << run_time;
}