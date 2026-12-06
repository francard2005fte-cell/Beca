#pragma once
#include <iostream>
#include <omp.h>

void mostrar_progreso(int actual, int total, double start_time)
{
    int width = 40;

    double ratio = (double)actual / (double)total;
    if(ratio > 1.0) ratio = 1.0;

    int filled = (int)(ratio * width);

    double now = omp_get_wtime();
    double elapsed = now - start_time;

    double eta = (actual > 0)
        ? elapsed * (total - actual) / actual
        : 0.0;

    std::cout << "\r[";

    for(int i = 0; i < width; i++)
    {
        if(i < filled) std::cout << "=";
        else if(i == filled && filled < width) std::cout << ">";
        else std::cout << " ";
    }

    std::cout << "] "
              << (int)(ratio * 100) << "% "
              << "ETA: " << (int)eta << "s   ";

    std::cout.flush();

    if(actual >= total)
        std::cout << std::endl;
}