#include <iostream>
#include <omp.h>
#include <vector>

double Pixel_Count(std::vector<int>& Pixeles, int N_pixels)
{
    std::cout<<"Contando"<<std::endl;
    int iter = 0;
    int N = N_pixels;
    #pragma omp parallel for reduction(+:iter) schedule(static)
    for(int k = 0; k < N*N*N; k++)
    {
        bool point = Pixeles[k];
        if(point){iter++;}
    }// End parallel region
    double Fraccion = (double)iter/(N*N*N);
    return Fraccion;
}