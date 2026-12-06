#include <iostream>
#include <cmath>
#include <omp.h>

#define ITER 5000000

bool check_prime(int num)
{
    int i;
    for (i = 2; i <= sqrt(num); i++)
    {
        if(num % i == 0){return false;}
    }
    return true;
}

int main()
{
    int sum = 0;

    #pragma omp parallel
    {
        int i, id = omp_get_thread_num();
        double tdata = omp_get_wtime();

        #pragma omp parallel for reduction(+:sum) schedule(dynamic)
        for(i=2; i<=ITER; i++)
        {
            if(check_prime(i)){sum++;}
        }
        tdata = omp_get_wtime() - tdata;
        if(id == 0){std::cout<<"tiempo: "<< tdata<< "\n"<< "N true: "<< sum;}
    }
}