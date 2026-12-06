#include <iostream>
#include <fstream>
#include <cstdio>
#include <omp.h>
#include <vector>
#include <cstdlib>
#include "Generador_Esferas.h"
#include "Coorelacion_S2.h"
#include "Coorelacion_S3.h"

const double PI = 3.14159265359;

int main()
{
    // Datos Iniciales / Controladores
    int Lado = 100;
    int Radio = 10;
    int Cantidad_Esferas = 20;
    int Pixeles = 200;
    bool Graficador = true;

    int Longitud_Maxima_S2 = 1000;
    int N_steps_S2 = 25;
    int Cantidad_Lineas = Pixeles*Pixeles*Pixeles;
    bool Calculo_S2 = true, Graficador_S2 = true;

    int Longitud_Maxima_S3 = 1000;
    int N_steps_S3 = 100;
    int Cantidad_Triangulos = Pixeles*Pixeles*Pixeles;
    double Theta = 60.0* PI/180.0;
    bool Calculo_S3 = true, Graficador_S3 = true;


    // -------------------------------------------------------------------------------------------------------------------------------------------------------------
    // Generacion de microestructura
    double Tiempo_Generacion_Inicial = omp_get_wtime();
    std::vector<int> Cubo_Periodico = Generador_Esferas(Lado, Radio, Cantidad_Esferas, Pixeles);
    double Tiempo_Generacion_Total = omp_get_wtime() - Tiempo_Generacion_Inicial;
    std::cout<< "Tiempo requerido para generar esferas: " << Tiempo_Generacion_Total << std::endl;

    std::ofstream file("Data/Esferas.bin", std::ios::binary);

    file.write(reinterpret_cast<const char*>(Cubo_Periodico.data()),
            Pixeles * Pixeles * Pixeles * sizeof(int));

    file.close();

    std::cout << "Archivo binario guardado correctamente" << std::endl;
    
    if(Graficador){
        int ret = system("python3 graficos/Graficador_Box.py");
        if(ret != 0)
            std::cerr << "Error ejecutando graficador Box\n";}

    std::cout<<std::endl<< "--------------------------------------------------------------------------------------------" << std::endl;

    // --------------------------------------------------------------------------------------------------------------------------------------------------------------
    // Analisis Microestructura S2
    if(Calculo_S2){
    double Tiempo_S2_Inicial = omp_get_wtime();
    bool Creacion_S2 = S2(Cubo_Periodico, Pixeles, N_steps_S2, Cantidad_Lineas, Longitud_Maxima_S2);
    double Tiempo_S2_Total = omp_get_wtime() - Tiempo_S2_Inicial;
    std::cout<< "Tiempo requerido para calcular S2: " << Tiempo_S2_Total << std::endl;}
    
    if (Calculo_S2 && Graficador_S2){std::cout<<"S2 Calculado exitosamente"<<std::endl; system("python3 graficos/Graficador_S2.py");}

    std::cout<<std::endl<< "--------------------------------------------------------------------------------------------" << std::endl;

    // --------------------------------------------------------------------------------------------------------------------------------------------------------------
    // Analisis Microestructura S3
    if(Calculo_S3){
    double Tiempo_S3_Inicial = omp_get_wtime();
    bool Creacion_S3 = S3(Cubo_Periodico, Pixeles, N_steps_S3, Cantidad_Triangulos, Theta, Longitud_Maxima_S3);
    double Tiempo_S3_Total = omp_get_wtime() - Tiempo_S3_Inicial;
    std::cout<< "Tiempo requerido para calcular S3: " << Tiempo_S3_Total << std::endl;}
    if(Calculo_S3 && Graficador_S3){std::cout<<"S3 Calculado exitosamente"<<std::endl; system("python3 graficos/Graficador_S3.py");}

    std::cout<<std::endl<< "--------------------------------------------------------------------------------------------" << std::endl;

    return 0;
}