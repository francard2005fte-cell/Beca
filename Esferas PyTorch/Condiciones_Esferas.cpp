#include <iostream>
#include <fstream>
#include <cstdio>
#include <omp.h>
#include <vector>
#include <cstdlib>
#include <string>
#include <bitset>
#include "Generador_Esferas.h"
#include "Coorelacion_S2.h"
#include "Coorelacion_S3.h"

const double PI = 3.14159265359;
// #define NTHREADS 1000

int main(int argc, char* argv[])
{
    if (argc != 9) {
        std::cerr << "Uso: ./Condiciones Pixeles Esferas Steps Radio Lado Longitud N_lineas\n";
        return 1;
    }
    std::cout<<omp_get_num_threads();
    
    int Pixeles = std::stoi(argv[1]);
    int Cantidad_Esferas = std::stoi(argv[2]);
    int N_Steps = std::stoi(argv[3]);
    int Radio = std::stoi(argv[4]);
    int Lado = std::stoi(argv[5]);
    int Longitud = std::stoi(argv[6]);
    size_t N_lineas = std::stoull(argv[7]);
    double Theta = std::stoull(argv[8]);
    // Datos Iniciales / Controladores
    // int Lado = 100;
    // int Radio = 10;
    // int Cantidad_Esferas = 100;
    // int Pixeles = 100;
    int NTHREADS = omp_get_max_threads();
    omp_set_num_threads(NTHREADS);
    
    
    bool Graficador = true;
    bool Superposicion = false;

    int Longitud_Maxima_S2 = Longitud;
    int N_steps_S2 = N_Steps;
    int Cantidad_Lineas = N_lineas;
    bool Calculo_S2 = true, Graficador_S2 = false;

    int Longitud_Maxima_S3 = Longitud;
    int N_steps_S3 = N_Steps;
    int Cantidad_Triangulos = N_lineas;
    bool Calculo_S3 = false, Graficador_S3 = false;

    double Start_Total_Time = omp_get_wtime();
    // -------------------------------------------------------------------------------------------------------------------------------------------------------------
    // Generacion de microestructura
    double Tiempo_Generacion_Inicial = omp_get_wtime();
    std::vector<uint8_t> Cubo_Periodico = Generador_Esferas(Lado, Radio, Cantidad_Esferas, Pixeles, Superposicion);
    double Tiempo_Generacion_Total = omp_get_wtime() - Tiempo_Generacion_Inicial;
    std::cout<< "Tiempo requerido para generar esferas: " << Tiempo_Generacion_Total << std::endl;

    
    if(Graficador){
        std::ofstream file("Data/Esferas.bin", std::ios::binary);

        file.write(reinterpret_cast<const char*>(Cubo_Periodico.data()),
                (size_t)Pixeles * Pixeles * Pixeles * sizeof(uint8_t));

        file.close();
        std::cout << "Archivo binario guardado correctamente" << std::endl;

        int ret = system("python3 graficos/Graficador_Box.py");
        if(ret != 0)
            std::cerr << "Error ejecutando graficador Box\n";}

    std::cout<<std::endl<< "--------------------------------------------------------------------------------------------" << std::endl;

    // --------------------------------------------------------------------------------------------------------------------------------------------------------------
    // Analisis Microestructura S2
    double Tiempo_S2_Inicial = omp_get_wtime();
    if(Calculo_S2){
    std::cout<<"Calculo S2" << std::endl;
    bool Creacion_S2 = S2(Cubo_Periodico, Pixeles, Lado, N_steps_S2, Cantidad_Lineas, Longitud_Maxima_S2, Radio, Graficador_S2);
    // std::cout<< "Tiempo requerido para calcular S2: " << Tiempo_S2_Total << std::endl;}
    }
    double Tiempo_S2_Total = omp_get_wtime() - Tiempo_S2_Inicial;
    
    if (Calculo_S2 && Graficador_S2){std::cout<<"S2 Calculado exitosamente"<<std::endl; system("python3 graficos/Graficador_S2.py");}
    std::cout<< "Tiempo Calculo S2: " << Tiempo_S2_Total << std::endl;

    std::cout<<std::endl<< "--------------------------------------------------------------------------------------------" << std::endl;

    // --------------------------------------------------------------------------------------------------------------------------------------------------------------
    // Analisis Microestructura S3
    double Tiempo_S3_Inicial = omp_get_wtime();
    if(Calculo_S3){
    bool Creacion_S3 = S3(Cubo_Periodico, Pixeles, N_steps_S3, Cantidad_Triangulos, Theta, Longitud_Maxima_S3, Radio, Graficador_S3);
    // std::cout<< "Tiempo requerido para calcular S3: " << Tiempo_S3_Total << std::endl;}
    }
    if(Calculo_S3 && Graficador_S3){std::cout<<"S3 Calculado exitosamente"<<std::endl; system("python3 graficos/Graficador_S3.py");}
    double Tiempo_S3_Total = omp_get_wtime() - Tiempo_S3_Inicial;

    std::cout << "Tiempo S3: " << Tiempo_S3_Total<< std::endl;
    std::cout<<std::endl<< "--------------------------------------------------------------------------------------------" << std::endl;

    // --------------------------------------------------------------------------------------------------------------------------------------------------------------

    double Tiempo_Total = omp_get_wtime() - Start_Total_Time;
    std::cout<<"Tiempo total del programa: "<< Tiempo_Total << std::endl;
    
    std::ofstream file2("Info_Test.csv", std::ios::app);
    // if(Cantidad_Esferas == 25)
    // {
    file2 << "Pixeles" << "," << "Cantidad_Esferas" << "," << "N_Steps" << "," << "Tiempo_Esferas" << "," <<"Tiempo_S2_Total" << "," << "Tiempo_S3_Total" << "," << "Tiempo_Generacion_Total" << std::endl;
    // }
    file2 << Pixeles << "," << Cantidad_Esferas << "," << N_Steps << ","<< Tiempo_Generacion_Total << "," << Tiempo_S2_Total << "," << Tiempo_S3_Total << "," << Tiempo_Total << std::endl;
    file2.close();

    return 0;
}
