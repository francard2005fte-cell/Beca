#include <iostream>
#include <cmath>
#include <omp.h>

#define ITER 10000

int main()
{
    int i;
    double A[ITER];
    for (i = 0; i<ITER; i++)
    {
        A[i] = 2.0*i;
    }

    #pragma omp parallel
    {
        int i, id = omp_get_thread_num();
        double long tdata = omp_get_wtime();

        #pragma omp for schedule(static,10000/4) nowait
        for( i = 1; i<ITER; i++)
        {
            A[i] = A[i]* sqrt(i)/pow(sin(i),tan(i));
        }
        tdata = omp_get_wtime() - tdata;
        if(id==0){std::cout<<id<<" tiempo: "<< tdata<<"\n";}
    }//end parallel region
    std::cout<<"\n"<<"tiempo total: "<< omp_get_wtime();
}