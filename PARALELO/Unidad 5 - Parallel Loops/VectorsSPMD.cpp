#include <iostream>
#include <omp.h>

int main()
{
    #pragma omp parallel
    {
        int id, i, Nthreads, istart, iend, N;
        id = omp_get_thread_num();
        Nthreads = omp_get_num_threads();
        istart = (id)*N/Nthreads;
        iend = (id+1)*N/Nthreads;
        if(id== Nthreads - 1) iend = N;
        for(i = istart; 1<iend; i++)
        {
            a[i] = a[i] + b[i];
        }
    }
}