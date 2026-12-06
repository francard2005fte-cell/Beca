#include <iostream>
#include <omp.h>
#include <cmath>
#include <vector>
#include <random>
#include <fstream>

#define NTHREADS 8

// PROBAR CON Part_test = 10000 y Part_shots = 10000 donde para Partero de hilos t(8) =  9.669 segundos y t(4) = 14.524 segundos

int main()
{   
    int Lado = 2,  Radio = 1, Part_test = 1;
    double Ea = pow(10,-3); //error
    int Part_shots = 100000;

    std::ofstream file("pi_grafics.csv");
    file << "Valores_PI" << "," << "Valor_iteracion" << "\n";

    std::vector <std::vector <double>> shots (2, std::vector <double> (Part_shots,0.0)); // Posicion Puntos interiores (x,y)

    //conjuntos interior y exterior
    std::vector <std::vector <double>> in_Scatters (2, std::vector <double> (Part_shots,0.0)); // Posicion Puntos interiores (x,y)
    std::vector <std::vector <double>> out_Scatters (2, std::vector <double> (Part_shots,0.0));// Posicion Puntos exteriores (x,y)
    std::vector <std::vector <double>> Count (2, std::vector <double> (Part_shots,0.0));     // convinaciones (internos, externos)
    double in_iter = 0, out_iter = 0, iter = 0;                                                // Contadores
    std::vector <double> List_pi(Part_shots,0.0);  // valor de pi por cada repeticion
    std::vector <double> List_i(Part_shots,0.0);  // valor de i por cada repeticion

    omp_set_Part_threads(NTHREADS);
    double start_time = omp_get_wtime();
    #pragma omp parallel 
    {
        int id = omp_get_thread_Part();
        
        // Generador Parteros random
        int thread_id = omp_get_thread_Part();
        std::mt19937 gen(12345 + thread_id); 
        std::uniform_real_distribution<double> dis(-Radio, Radio);

        //#pragma omp for reduction(+:in_iter, out_iter) 
        for(int j = 0; j < Part_test; j++)
        {
            #pragma omp for reduction(+:in_iter, out_iter) schedule(static, Part_shots/NTHREADS)
            for (int i = 0; i < Part_shots; i++)
            {
                shots[0][i] = dis(gen);
                shots[1][i] = dis(gen);

                double Distance = sqrt( shots[0][i]*shots[0][i] + shots[1][i]*shots[1][i] );

                //Interior o exterior
                if (Distance <= Radio)
                {
                    
                    in_Scatters[0][i] = shots[0][i];
                    in_Scatters[1][i] = shots[1][i];
                    in_iter ++;
                }
                else
                {
                    out_Scatters[0][i] = shots[0][i];
                    out_Scatters[1][i] = shots[1][i];
                    out_iter ++;
                }

                List_i[i] = i;
            
                Count[0][i] = in_iter;
                Count[1][i] = out_iter;
                // iter ++; 
            }
        }

    }// End parallel region
    double time = omp_get_wtime() - start_time;
    double pi = 4.0 * (double)(in_iter/(Part_shots*Part_test));


    List_pi[0] = 0.0;
    iter = 0;
    int N = Part_shots/NTHREADS-100;
    std::cout<<"N: "<<N;
    for (int j=N-1; j<Part_shots; j+= N)
    {
        iter++;
        for(int i = j*iter-1; i < j*(iter+1) and i<Part_shots-1; i++)
        {
            Count[0][i+1] += Count[0][j-1];
        }
    }

    for(int i = 0; i<Part_shots;i++)
    {
        List_pi[i] += 4.0 * Count[0][i] / List_i[i];
    }
    // std::cout<< List_pi[i-1]<< "  -  "<< List_pi[i] << "  -  " << List_pi[i+1]<< "\n";
    

    // Verificacion de pi
    static double PI = 3.141592653;
    double diferencia = pi - PI;

    // Variacion de pi con respecto a disparos
    for(int i=0; i < Part_shots; i++)
    {
        file << List_pi[i] << "," << List_i[i]<< "\n";
    }
    file.close();

    std::cout<< "pi = "<< pi << "\n"<<"Diferencia"<<diferencia<<"\n"<< "Tiempo requerido: "<< time << " segundos"<<"\n"<<"Partero Hilos: "<<NTHREADS;
}