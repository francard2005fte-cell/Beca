#include <cmath>
#include <iostream>
#include <fstream>
#include <omp.h>
#include "random.hpp"
#include <vector>
#include <algorithm>
#include <cstdio>
#include <tuple>
#include "Pixel_count.h"

// #define NTHREADS 8

using Random = effolkronium::random_thread_local;

std::tuple<double,double,double> Calculador_Plano_Simetria_2D(double x, double y,double z, int Lado, int Radio)
{
        double x_sim = x, y_sim = y, z_sim = z;
        if (x < Radio){x_sim = x + Lado;}
        if (y < Radio){y_sim = y + Lado;}
        if (z < Radio){z_sim = z + Lado;}
        if (Lado-x < Radio){x_sim = x - Lado;}
        if (Lado-y < Radio){y_sim = y - Lado;}
        if (Lado-z < Radio){z_sim = z - Lado;}

        return {x_sim, y_sim, z_sim};
}

struct Punto{
    double x, y, z, r;
};
// Funcion para cirear las esferas de simetria
std::vector<Punto> Esferas_Simetricas( double x, double y, double z,int Lado, int Radio, int x_signal, int y_signal, int z_signal)
{
    int Paredes_Contactadas = x_signal + y_signal + z_signal;
    std::vector<Punto> Esferas_simetria;
    auto [x_sim, y_sim, z_sim] = Calculador_Plano_Simetria_2D(x, y, z, Lado, Radio);
    // int x_sim, y_sim, z_sim;

    if(Paredes_Contactadas ==1 )
    {
        Esferas_simetria.push_back({x_sim, y_sim, z_sim});
    }

    if(Paredes_Contactadas == 3)
    {
        Esferas_simetria.push_back({x_sim, y, z});
        Esferas_simetria.push_back({x, y_sim, z});
        Esferas_simetria.push_back({x, y, z_sim});
        Esferas_simetria.push_back({x_sim, y_sim, z});
        Esferas_simetria.push_back({x_sim, y, z_sim});
        Esferas_simetria.push_back({x, y_sim, z_sim});
        Esferas_simetria.push_back({x_sim, y_sim, z_sim});
    }

    if (Paredes_Contactadas == 2)
    {
        // Retorno para condicionales de contacto con dos paredes
        if(x_signal == 1 && y_signal == 1 && z_signal == 0)
        {
            Esferas_simetria.push_back({x_sim, y_sim, z});
            Esferas_simetria.push_back({x, y_sim, z});
            Esferas_simetria.push_back({x_sim, y, z});
        }


        if(x_signal == 1 && y_signal == 0 && z_signal == 1)
        {
            Esferas_simetria.push_back({x_sim, y, z_sim});
            Esferas_simetria.push_back({x, y, z_sim});
            Esferas_simetria.push_back({x_sim, y, z});
        }

        if(x_signal == 0 && y_signal == 1 && z_signal == 1)
        {
            Esferas_simetria.push_back({x, y_sim, z_sim});
            Esferas_simetria.push_back({x, y, z_sim});
            Esferas_simetria.push_back({x, y_sim, z});
        }
    }
    // std::cout<<"size; "<< Esferas_simetria.size()<< std::endl;
    return Esferas_simetria;
}


void Pixeleada(std::vector<uint8_t>& Matriz, int pixeles, int Lado, double Radio, double x, double y, double z, size_t& contador)
{
    int N = pixeles;
    double delta = (double)Lado / pixeles;

    double x0 = x - Radio, x1 = x + Radio;
    double y0 = y - Radio, y1 = y + Radio;
    double z0 = z - Radio, z1 = z + Radio;

    // Pasar a índices
    int i0 = std::max(0, (int)std::floor(x0 / delta));
    int i1 = std::min(N-1, (int)std::ceil(x1 / delta));

    int j0 = std::max(0, (int)std::floor(y0 / delta));
    int j1 = std::min(N-1, (int)std::ceil(y1 / delta));

    int k0 = std::max(0, (int)std::floor(z0 / delta));
    int k1 = std::min(N-1, (int)std::ceil(z1 / delta));

    #pragma omp parallel for schedule(dynamic, 10) reduction(+:contador)
    for (size_t k = k0; k <= k1; k++)
    {
        for (size_t j = j0; j <= j1; j++)
        {
            for (size_t i = i0; i <= i1; i++)
            {
                double xp = i * delta;
                double yp = j * delta;
                double zp = k * delta;

                double dx = xp - x;
                double dy = yp - y;
                double dz = zp - z;

                if (dx*dx + dy*dy + dz*dz <= Radio*Radio)
                {
                    Matriz[(size_t)k*N*N + (size_t)j*N + (size_t)i] = 1;
                    contador ++;
                }
            }
        }
    }
}

// Funcion para comparar cada esfera con su simetrica con cada esfera
std::vector<Punto> Condicion_Creacion(std::vector<Punto>& puntos, int r,std::vector<Punto> Externo, std::vector<uint8_t>& Matriz, int Lado, int pixeles, size_t& contador, int Superposicion)
{
    std::vector<Punto> Guardado;
    int condicion = 0;
    if(!Superposicion)
    {
        for (int i = 0; i < puntos.size(); ++i) 
        {
            for (int j = 0; j < Externo.size(); j++)
            {
                
                double dx = (Externo[j].x - puntos[i].x) / r;
                double dy = (Externo[j].y - puntos[i].y) / r;
                double dz = (Externo[j].z - puntos[i].z) / r;

                double dist2 = dx*dx + dy*dy + dz*dz;
                if(dist2 < 4)
                // if(dist2 < 20 )
                {
                    // std::cout<< "interseccion"<<std::endl;
                    condicion = 1;
                    return{};
                }
            }
        }
    }
    for(int i = 0; i < puntos.size(); i++)
    {
        puntos[i].r = r;
        Guardado.push_back(puntos[i]);
        Pixeleada(Matriz, pixeles, Lado, r, puntos[i].x, puntos[i].y, puntos[i].z, contador);
    }
    return Guardado;
}


std::vector<uint8_t> Generador_Esferas(int Lado, int Radio, int Cantidad_Esferas, int Pixeles, bool Superposicion, double* pntFraccion)
{

    // Vector de posicion y radio de las esferas [x,y,z,R]
    std::vector<Punto> Esferas;
    //Vector de vectores de cuadriculas
    size_t total = (size_t)Pixeles * Pixeles * Pixeles;
    std::vector<uint8_t> Matriz(total, 0);

    int NTHREADS = omp_get_max_threads();
    omp_set_num_threads(NTHREADS);

    //Contadores
    int Esf_iter = 0, iter = 0; double x_sim, y_sim, z_sim;
    double Fraccion_Real = 0, PI = 3.14159265359, Fraccion_Pixelada = 0;
    size_t contador = 0; // Pixeles que son 1

    double start_time = omp_get_wtime();
    while(Esf_iter < Cantidad_Esferas)
    {
        
        // std::cout<<"in"<<std::endl;
        // Coordenada de la esfera
        double x = Random::get(0.0,(double)Lado);
        double y = Random::get(0.0,(double)Lado);
        double z = Random::get(0.0,(double)Lado);
        // double x  = 90;
        // double y  = 90;
        // double z  = 90;
        // std::cout<<"X: "<< x << ", Y: " << y <<", Z: "<<z<<std::endl;

        int interseccion = 0;// Verificador Interseccion 0 = false, 1 = true
        // int count = 0;//Contador esferas creadas
        int exterior = 0;
        // bool Creacion = true;
        int x_min = 0, y_min = 0, x_max = 0, y_max = 0, z_min = 0, z_max = 0;

        // Condiciones de punto exterior
        int i_iter = 0, j_iter = 0, k_iter = 0; // Contadores paredes de contacto
        x_sim = x; y_sim = y; z_sim = z;
        if (x < Radio){x_sim = x + Lado; i_iter++,exterior++, x_min = 1;}
        if (y < Radio){y_sim = y + Lado; j_iter++,exterior++, y_min = 1;}
        if (z < Radio){z_sim = z + Lado; k_iter++,exterior++, z_min = 1;}
        if (Lado-1-x < Radio){x_sim = x - Lado; i_iter++,exterior++,x_max = 1;}
        if (Lado-1-y < Radio){y_sim = y - Lado; j_iter++,exterior++, y_max = 1;}
        if (Lado-1-z < Radio){z_sim = z - Lado; k_iter++,exterior++, z_max = 1;}

        std::vector<Punto> Esferas_sim;

        if (exterior >= 1)
        {
            // std::cout<< "exterior"<<std::endl;
            Esferas_sim = Esferas_Simetricas(x, y, z, Lado, Radio, i_iter, j_iter, k_iter);
            Esferas_sim.push_back({x,y,z});
        // Comparo todas las esferas creadas con las anteriores
        }
        else{
            Esferas_sim.push_back({x,y,z});
        }
        // if(Esf_iter == 0)
        // {
        //     Creacion = true;
        //     for (int i = 0; i < Esferas_sim.size(); i++)
        //     {
        //         Esferas.push_back(Esferas_sim[i]);
        //     }
            
        // }
        // else{

        auto Simetricas = Condicion_Creacion(Esferas_sim, Radio, Esferas, Matriz, Lado, Pixeles, contador, Superposicion);
        
        bool Creacion = false;
        if(Simetricas.size()>0)
        {
            
            for(int i = 0; i < Simetricas.size(); i++)
            {
                Esferas.push_back(Simetricas[i]);
                Creacion = true;
            }
        }
    
        // std::cout<<"size2: "<< Esferas.size()<< std::endl;
        if(!Superposicion)
        {
            double Volumen =  4*PI*Radio*Radio*Radio/3;
            double Volumen_Microestructura = Lado*Lado*Lado;
            if(Creacion && Volumen < Volumen_Microestructura){Esf_iter++; Fraccion_Real += Volumen / Volumen_Microestructura;}
            // Condicion de finalizacion
        }
        else{Esf_iter++;}
        iter++;
        if(iter > 10000000){std::cout<<"Limite Repeticiones"<<std::endl;break;}
    }
    // if(Superposicion){Fraccion_Real = Pixel_Count(Matriz, Pixeles);}
    // else{Fraccion_Pixelada = (double)contador / (double)(Pixeles * Pixeles * Pixeles);}
    // Fraccion_Pixelada = Pixel_Count(Matriz, Pixeles);
    // double final_time = omp_get_wtime() -start_time;
    // std::cout<<"Tiempo requerido: "<<final_time<<std::endl;
    // std::cout<< "Cantidad de esferas creadas: " << Esf_iter<< std::endl;
    // std::cout<< "Fraccion Real: " << Fraccion_Real << ", Fraccion_cuadrado: "<< Fraccion_Real*Fraccion_Real<< ", Fraccion_Cubo: "<< Fraccion_Real*Fraccion_Real*Fraccion_Real<<std::endl;
    // std::cout<< "Fraccion Pixelada: " << Fraccion_Pixelada << std::endl;   
    std::cerr << "Cantidad de esferas creadas: " << Esf_iter << std::endl;
    std::cerr << "Fraccion Real: " << Fraccion_Real << ", Fraccion_cuadrado: "<< Fraccion_Real*Fraccion_Real<< ", Fraccion_Cubo: "<< Fraccion_Real*Fraccion_Real*Fraccion_Real<<std::endl;
    std::cerr << "Fraccion Pixelada: " << Fraccion_Pixelada << std::endl;
    *pntFraccion = Fraccion_Real;
    return Matriz;
}

#include <iostream>
#include <vector>
#include <string>
#include <fstream> // Necesario para guardar archivos

int main() {

    double Fraccion;
    int lado             = 100;
    int radio            = 1;
    int cantidad_esferas = 1;
    int pixeles          = 100;
    bool superposicion   = false;
    
    // Cambiamos la extensión a .bin porque guardar 800 millones de números en texto bloquearía tu PC
    std::string nombre_archivo = "../Data/Esferas_100_tests.bin"; 
    std::string nombre_archivo2 = "../Data/Fracciones.csv"; 

    std::cout << ">> Iniciando Generador de Esferas (OpenMP activo)...\n";

    // 1. Abrimos el archivo en modo BINARIO de salida antes del bucle
    std::ofstream archivo(nombre_archivo, std::ios::out | std::ios::binary);
    std::ofstream archivo2(nombre_archivo2, std::ios::out | std::ios::binary);
    if (!archivo.is_open() || !archivo2.is_open()) {
        std::cerr << "Error: No se pudo crear el archivo en " << std::endl;
        return 1;
    }

    int n_test = 500;
    
    // 2. Ejecutar y guardar uno por uno
    for(int i = 0; i < n_test; i++)
    {
        std::cout << ">> Ejecutando test " << (i + 1) << " / " << n_test << "...\n";
        
        // Se genera el test actual
        std::vector<uint8_t> matriz = Generador_Esferas(lado, radio, cantidad_esferas, pixeles, superposicion, &Fraccion);
        
        // Escribimos los bytes de ESTA simulación directamente al archivo
        archivo.write(reinterpret_cast<const char*>(matriz.data()), matriz.size() * sizeof(uint8_t));
        archivo2<<Fraccion<<",";
        cantidad_esferas++;
    }

    // 3. Cerrar el archivo al finalizar todos los tests
    archivo.close();
    std::cout << ">> ¡Proceso completado con exito! Datos guardados en binario.\n";

    return 0;
}
