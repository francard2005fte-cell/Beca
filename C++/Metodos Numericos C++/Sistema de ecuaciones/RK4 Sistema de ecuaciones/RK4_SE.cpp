#include <cmath>
#include <iostream>
#include <fstream>

// Defino la funcion para satisfacer el compilador
double primerEcuacionDiferencialOrdinaria(double t, double x, double y);
double segundaEcuacionDiferencialOrdinaria(double t,double x, double y);

int main()
{
    //defino variables
    double a=0, b=1,x0=-2.7, y0=2.8, h=0.05;
    const int M = (b-a)/h;
    double F[M+1], G[M+1], T[M+1];

    // Condiciones Iniciales
    F[0] = x0 ; G[0] = y0 ; T[0] = a;
    
    // Conexion con archivo csv y determino columnas
    std::ofstream file("RK4SE_cpp_to_py.csv");
    file << "Funcion1" << "," << "Funcion2" << "," << "Tiempo" << "\n";
    file << F[0] << "," << G[0] << "," << T[0] << "\n";

    for(int i = 0; i<M; i++)
    {
        // Interavalos de tiempo
        T[i+1] = T[i] + h;
        double f1,f2,f3,f4, g1,g2,g3,g4;

        f1 = h*primerEcuacionDiferencialOrdinaria(T[i],F[i],G[i]);
        g1 = h*segundaEcuacionDiferencialOrdinaria(T[i],F[i],G[i]);
        f2 = h*primerEcuacionDiferencialOrdinaria(T[i]+h/2, F[i] + f1/2 ,G[i]+g1/2);
        g2 = h*segundaEcuacionDiferencialOrdinaria(T[i]+h/2, F[i] + f1/2 ,G[i]+g1/2);
        f3 = h*primerEcuacionDiferencialOrdinaria(T[i]+h/2, F[i] + f2/2 ,G[i]+g2/2);
        g3 = h*segundaEcuacionDiferencialOrdinaria(T[i]+h/2, F[i] + f2/2 ,G[i]+g2/2);
        f4 = h*primerEcuacionDiferencialOrdinaria(T[i]+h, F[i]+f3, G[i]+g3);
        g4 = h*segundaEcuacionDiferencialOrdinaria(T[i]+h, F[i]+f3, G[i]+g3);
        F[i+1] = F[i] + (f1+2*f2+2*f3+f4)/6;
        G[i+1] = G[i] + (g1+2*g2+2*g3+g4)/6;

        // Carga de datos
        file << F[i+1] << "," << G[i+1] << "," << T[i+1] << "\n";
    }
    file.close();
}

double primerEcuacionDiferencialOrdinaria(double t, double x, double y)
{return 2*x+3*y;}
double segundaEcuacionDiferencialOrdinaria(double t,double x, double y)
{return 2*x+y;}