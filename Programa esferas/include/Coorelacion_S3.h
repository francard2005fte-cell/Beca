#include <cmath>
#include <iostream>
#include "random.hpp"
#include <omp.h>
#include <vector>
#include <fstream>
#include <tuple>
#include <iomanip>
#include <atomic>
#include "Progreso.h"

#define NTHREADS 12

// Estructura ligera para no usar std::vector
struct Punto3D {
    int x, y, z;
};

Punto3D rotacionRodrigues(int x1, int y1, int z1, 
                          double dx, double dy, double dz, 
                          int longitud, double theta_amp, double phi_giro, 
                          int N_Pixels) {
    
    // 1. Buscamos un vector perpendicular cualquiera para empezar
    double ax = (std::abs(dx) < 0.9) ? 1.0 : 0.0;
    double ay = (std::abs(dx) < 0.9) ? 0.0 : 1.0;
    double az = 0.0;

    // v_perp = d x a
    double vpx = dy * az - dz * ay;
    double vpy = dz * ax - dx * az;
    double vpz = dx * ay - dy * ax;
    
    // Normalizar v_perp
    double m = 1.0 / std::sqrt(vpx*vpx + vpy*vpy + vpz*vpz);
    vpx *= m; vpy *= m; vpz *= m;

    // 2. Giramos ese vector perpendicular alrededor de 'd' usando phi_giro
    // Esto nos da un eje de rotación 'k' aleatorio pero siempre perpendicular a 'd'
    double cosP = std::cos(phi_giro);
    double sinP = std::sin(phi_giro);
    
    // Producto cruz d x v_perp
    double cp_x = dy * vpz - dz * vpy;
    double cp_y = dz * vpx - dx * vpz;
    double cp_z = dx * vpy - dy * vpx;

    // Eje de rotación final k
    double kx = vpx * cosP + cp_x * sinP;
    double ky = vpy * cosP + cp_y * sinP;
    double kz = vpz * cosP + cp_z * sinP;

    // 3. Aplicamos Rodrigues para inclinar el vector original 'd' un ángulo 'theta_amp'
    double cosT = std::cos(theta_amp);
    double sinT = std::sin(theta_amp);

    // Producto cruz k x d
    double kxd_x = ky * dz - kz * dy;
    double kxd_y = kz * dx - kx * dz;
    double kxd_z = kx * dy - ky * dx;

    double rx = dx * cosT + kxd_x * sinT;
    double ry = dy * cosT + kxd_y * sinT;
    double rz = dz * cosT + kxd_z * sinT;

    // 4. Traslación y Módulo
    int x_f = std::round(x1 + longitud * rx);
    int y_f = std::round(y1 + longitud * ry);
    int z_f = std::round(z1 + longitud * rz);

    return {
        (x_f % N_Pixels + N_Pixels) % N_Pixels,
        (y_f % N_Pixels + N_Pixels) % N_Pixels,
        (z_f % N_Pixels + N_Pixels) % N_Pixels
    };
}
bool S3(std::vector<int>& Pixeles, int N_Pixels, int N_steps, int N_lineas, double Theta_Amplitud, int Long_max, int Radio)
{
    const double PI = 3.14159265359;
    int step = std::max(1,Long_max / N_steps);

    int nL = Long_max / step;

    std::vector<std::vector<std::vector<int>>> In_local(
    NTHREADS, std::vector<std::vector<int>>(nL, std::vector<int>(nL, 0)));
    std::vector<std::vector<std::vector<int>>> It_local(
    NTHREADS, std::vector<std::vector<int>>(nL, std::vector<int>(nL, 0)));
    // acumuladores Locales
    std::vector<std::vector<int>> In(nL, std::vector<int>(nL, 0));
    std::vector<std::vector<int>> It(nL, std::vector<int>(nL, 0));

    std::ofstream file("Data/Datos_S3.csv");
    file << "Longitud_1,Longitud_2,S3"<<std::endl;
    double start_time = omp_get_wtime();

    // Progreso
    int contador = 0;
    int total = N_lineas;

    std::atomic<int> progress = 0;
    omp_set_num_threads(NTHREADS);
    #pragma omp parallel for
    for(int i = 0; i < N_lineas; i++)
    { 
        // Generacion punto inicial
        int x_1 = Random::get(0,N_Pixels-1), y_1 = Random::get(0,N_Pixels-1), z_1 = Random::get(0,N_Pixels-1);

        double u = Random::get(-1.0, 1.0);
        double theta = Random::get(0.0, 2*PI);
        int ID = omp_get_thread_num();
        double x_dir = sqrt(1 - u*u) * cos(theta);
        double y_dir = sqrt(1 - u*u) * sin(theta);
        double z_dir = u;
        double phi_azar = Random::get(0.0, 2 * PI); // Para que rote en cualquier dirección 3D

        for(int longitudes_1 = 0; longitudes_1 < nL; longitudes_1++)
        {    
             // Defino direccion de la linea y segundo punto


            int x_2 = std::round(x_1 + longitudes_1 * step * x_dir);
            int y_2 = std::round(y_1 + longitudes_1 * step  * y_dir);
            int z_2 = std::round(z_1 + longitudes_1 * step  * z_dir);
            x_2 = (x_2 % N_Pixels + N_Pixels) % N_Pixels;
            y_2 = (y_2 % N_Pixels + N_Pixels) % N_Pixels;
            z_2 = (z_2 % N_Pixels + N_Pixels) % N_Pixels;

            contador++;
            
            // #pragma omp parallel for reduction(+: iter, In_iter)
            for(int longitudes_2 = 0; longitudes_2 < nL; longitudes_2 ++)
            {
                // int In_iter = 0, iter = 0;
                // Defino direccion del segundo punto
                // double v = Random::get(-1.0, 1.0);
                // double phi = Random::get(0.0, 2*PI);
                // double phi = 10.0 * PI / 180.0;
                // double x3_dir = x_dir * cos(Theta_Amplitud) - y_dir * sin(Theta_Amplitud);
                // double y3_dir = y_dir * cos(Theta_Amplitud) + x_dir * sin(Theta_Amplitud);
                // double z3_dir = u;
                // int x_3 = std::round(x_1 + longitudes_2 * x3_dir);
                // int y_3 = std::round(y_1 + longitudes_2 * y3_dir);
                // int z_3 = std::round(z_1 + longitudes_2 * z3_dir);

                Punto3D punto = rotacionRodrigues(x_1, y_1, z_1, x_dir, y_dir, z_dir, longitudes_2 * step, Theta_Amplitud, phi_azar, N_Pixels);

                int x_3 = punto.x;
                int y_3 = punto.y;
                int z_3 = punto.z;

                // Condicion de esfera
                if(Pixeles[z_1*N_Pixels*N_Pixels + y_1*N_Pixels + x_1] == 1 && Pixeles[z_2*N_Pixels*N_Pixels + y_2*N_Pixels + x_2] == 1 && Pixeles[z_3*N_Pixels*N_Pixels + y_3*N_Pixels + x_3] == 1)
                {
                    In_local[ID][longitudes_1][longitudes_2]++;
                }
                It_local[ID][longitudes_1][longitudes_2]++;

                // double S3 = (double)In[longitudes_1][longitudes_2] / It[longitudes_1][longitudes_2];
                // file << longitudes_1*step << "," << longitudes_2*step << "," << S3 << "\n";
            }
            
        }
        
        int p = ++progress;

        if(p % 50 == 0 || p == total)
        {
            #pragma omp critical
            mostrar_progreso(p, total, start_time);
        }
    }//end parallel region

    for(int t = 0; t<NTHREADS; t++)
    {
        for(int i = 0; i < nL; i++)
        {
            for(int j = 0; j < nL; j++)
            {
                In[i][j] += In_local[t][i][j];
                It[i][j] += It_local[t][i][j];
            }
        }
    }

    for(int i1 = 0; i1 < nL; i1++)
    {
        for(int i2 = 0; i2 < nL; i2++)
        {
            double S3 = In[i1][i2] / (double)It[i1][i2];
            file << i1*step/(double)Radio << "," << i2*step/(double)Radio << "," << S3 << "\n";
        }
    }
    file.close();

    // double time = omp_get_wtime() - start_time;
    // std::cout << "tiempo requerido S2 = " << time <<std::endl;
    return true;
}