#include <iostream>
#include <omp.h>

int main()
{
    #pragma omp parallel
    {
        #pragma omp for
        for (int i = 0; 1<N, i++)
        {
            a[i] = a[i] + b[i];
        }
    }
}