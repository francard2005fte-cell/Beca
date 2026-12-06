#include <iostream>
#include <omp.h>
#include <vector>

double Pixel_Count(std::vector<uint8_t>& Pixeles, size_t N_pixels)
{
    std::cout<<"Contando"<<std::endl;
    size_t iter = 0;
    size_t N = N_pixels*N_pixels*N_pixels;

    // Verificación de seguridad
    if (Pixeles.size() < N) {
        std::cerr << "Error: El vector es más pequeño que N^3" << std::endl;
        return 0.0;
    }
    
    #pragma omp parallel for reduction(+:iter) schedule(static)
    for(size_t k = 0; k < N; k++)
    {
        bool point = Pixeles[k];
        if(point){iter++;}
    }// End parallel region
    double Fraccion = (double)iter/N;
    // std::cout<<N<<std::endl;
    return Fraccion;
}