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


// Estructura ligera para no usar std::vector
struct Punto3D {
    int x, y, z;
};

Punto3D rotacionRodrigues(int x1, int y1, int z1, 
                          double dx, double dy, double dz, 
                          int longitud, double theta_amp, double cosP, double sinP,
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
    // double cosP = std::cos(phi_giro);
    // double sinP = std::sin(phi_giro);
    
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
bool S3(std::vector<uint8_t>& Pixeles, int N_Pixels, int N_steps, size_t N_lineas, double Theta_Amplitud, int Long_max, int Radio, bool Grafico)
{
    int NTHREADS = omp_get_max_threads();
    omp_set_num_threads(NTHREADS);
    
    const double PI = 3.14159265359;
    int step = std::max(1,Long_max / N_steps);

    int nL = Long_max / step;

    // std::cout << "N_Pixels = " << N_Pixels << std::endl;
    // std::cout << "Long_max = " << Long_max << std::endl;
    // std::cout << "step = " << step << std::endl;
    // std::cout << "nL = " << nL << std::endl;
    // std::cout << "Radio = " << Radio << std::endl;
    // std::cout << "step/Radio = " << step/(double)Radio << std::endl;
    // std::flush(std::cout);
    

    // std::vector<std::vector<std::vector<int>>> In_local(
    // NTHREADS, std::vector<std::vector<int>>(nL, std::vector<int>(nL, 0)));
    // std::vector<std::vector<std::vector<int>>> It_local(
    // NTHREADS, std::vector<std::vector<int>>(nL, std::vector<int>(nL, 0)));
    // // acumuladores Locales
    // std::vector<std::vector<int>> In(nL, std::vector<int>(nL, 0));
    // std::vector<std::vector<int>> It(nL, std::vector<int>(nL, 0));

    std::vector<int> In(nL * nL, 0);
    std::vector<int> It(nL * nL, 0);
    int* In_ptr = In.data();
    int* It_ptr = It.data();
    // std::cout<<"in"<<std::endl;
    
    std::ofstream file("Data/Datos_S3.csv");
    file << "Longitud_1,Longitud_2,S3"<<std::endl;
    double start_time = omp_get_wtime();

    // Progreso
    // int total = N_lineas;

    // Generacion numeros aleatorios anterior
    // Numeros Random
    // std::vector<int> pre_x((size_t)N_lineas,0), pre_y((size_t)N_lineas,0), pre_z((size_t)N_lineas,0);
    // int* x_ptr = pre_x.data();int* y_ptr = pre_y.data();int* z_ptr = pre_z.data();
    // std::vector<double> pre_u((size_t)N_lineas), pre_cosT((size_t)N_lineas), pre_sinT((size_t)N_lineas), pre_cosP((size_t)N_lineas), pre_sinP((size_t)N_lineas);
    // double* u_ptr = pre_u.data();double* cosT_ptr = pre_cosT.data();double* sinT_ptr = pre_sinT.data();double* cosP_ptr = pre_cosP.data();double* sinP_ptr = pre_sinP.data();
    
    // #pragma omp parallel for schedule(dynamic, 10)
    // for(size_t i = 0; i < N_lineas; i++) 
    // {
    // //     x_ptr[i] = Random::get(0, N_Pixels-1);
    // //     y_ptr[i] = Random::get(0, N_Pixels-1);
    // //     z_ptr[i] = Random::get(0, N_Pixels-1);
    // //     u_ptr[i] = Random::get(-1.0, 1.0);
    //     // double pre_theta = Random::get(0.0, 2*PI); cosT_ptr[i] = std::cos(pre_theta); sinT_ptr[i] = std::sin(pre_theta);
    //     // double pre_phi = Random::get(0.0, 2*PI); cosP_ptr[i] = std::cos(pre_phi); sinP_ptr[i] = std::sin(pre_phi);
    // }
    
    omp_set_num_threads(NTHREADS);
    #pragma omp parallel for schedule(dynamic, 10) reduction(+:In_ptr[0:nL*nL], It_ptr[0:nL*nL])
    for(size_t i = 0; i < N_lineas; i++)
    { 
        // Inicializo variables
        int x_ptr, y_ptr, z_ptr;
        int x_2, y_2, z_2;
        int x_3, y_3, z_3;
        double cosT_ptr, sinT_ptr;
        double cosP_ptr, sinP_ptr, phi;
        
        //Generacion primer punto
        x_ptr = Random::get(0, N_Pixels-1);
        y_ptr = Random::get(0, N_Pixels-1);
        z_ptr = Random::get(0, N_Pixels-1);

        // Generacion Direcciones Segundo punto
        double theta = Random::get(0.0, 2*PI);
        cosT_ptr = std::cos(theta);
        sinT_ptr = std::sin(theta);
        double u = Random::get(-1.0, 1.0);
        double sinU = sqrt(1 - u*u);
        double x_dir = sinU * cosT_ptr;
        double y_dir = sinU * sinT_ptr;
        double z_dir = u;
        
        //Generacion Direcciones 3er Punto
        phi = Random::get(0.0, 2*PI); 
        cosP_ptr = std::cos(phi); 
        sinP_ptr = std::sin(phi);

        // Condicion de Interior 1er Punto
        bool cond1 = Pixeles[(size_t)z_ptr*N_Pixels*N_Pixels + (size_t)y_ptr*N_Pixels + (size_t)x_ptr] == 1;

        for(int longitudes_1 = 0; longitudes_1 < nL; longitudes_1++)
        {    
             // Defino direccion de la linea y segundo punto

            x_2 = std::round(x_ptr + longitudes_1 * step * x_dir);
            y_2 = std::round(y_ptr + longitudes_1 * step  * y_dir);
            z_2 = std::round(z_ptr + longitudes_1 * step  * z_dir);
            x_2 = (x_2 % N_Pixels + N_Pixels) % N_Pixels;
            y_2 = (y_2 % N_Pixels + N_Pixels) % N_Pixels;
            z_2 = (z_2 % N_Pixels + N_Pixels) % N_Pixels;

            bool cond2 = Pixeles[(size_t)z_2*N_Pixels*N_Pixels + (size_t)y_2*N_Pixels + (size_t)x_2] == 1;
            
            // #pragma omp parallel for reduction(+: iter, In_iter)
            for(int longitudes_2 = 0; longitudes_2 < nL; longitudes_2 ++)
            {
                // int In_iter = 0, iter = 0;
                // Defino direccion del segundo punto
                // double v = Random::get(-1.0, 1.0);
                // double phi = 10.0 * PI / 180.0;
                // double x3_dir = x_dir * cos(Theta_Amplitud) - y_dir * sin(Theta_Amplitud);
                // double y3_dir = y_dir * cos(Theta_Amplitud) + x_dir * sin(Theta_Amplitud);
                // double z3_dir = u;
                // int x_3 = std::round(x_1 + longitudes_2 * x3_dir);
                // int y_3 = std::round(y_1 + longitudes_2 * y3_dir);
                // int z_3 = std::round(z_1 + longitudes_2 * z3_dir);

                //Rotacion en el espacio
                // double phi = Random::get(0.0, 2*PI);
                // cosP_ptr = std::cos(phi);
                // sinP_ptr = std::sin(phi);

                Punto3D punto = rotacionRodrigues(x_ptr, y_ptr, z_ptr, x_dir, y_dir, z_dir, longitudes_2 * step, Theta_Amplitud, cosP_ptr, sinP_ptr, N_Pixels);

                x_3 = punto.x;
                y_3 = punto.y;
                z_3 = punto.z;

                // Condicion de esfera
                if(cond1 && cond2 && Pixeles[(size_t)z_3*N_Pixels*N_Pixels + (size_t)y_3*N_Pixels + (size_t)x_3] == 1)
                {
                    In_ptr[longitudes_1*nL + longitudes_2]++;
                }
                It_ptr[longitudes_1*nL + longitudes_2]++;

                // double S3 = (double)In[longitudes_1][longitudes_2] / It[longitudes_1][longitudes_2];
                // file << longitudes_1*step << "," << longitudes_2*step << "," << S3 << "\n";
            } 
        }
    }//end parallel region


    double delta = N_Pixels/100;
    if(Grafico)
    {
        for(int i1 = 0; i1 < nL; i1++)
        {
            for(int i2 = 0; i2 < nL; i2++)
            {
                double S3 = In[i1*nL + i2] / (double)It[i1*nL + i2];
                file << i1*step/(double)Radio/delta << "," << i2*step/(double)Radio/delta << "," << S3 << "\n";
            }
        }
    }
    file.close();
    return true;
}