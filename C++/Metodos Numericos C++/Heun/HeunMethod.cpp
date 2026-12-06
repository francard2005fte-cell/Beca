#include <iostream>
#include <cmath>
#include <fstream>

// Defino la funcion para satisfacer el compilador (desarrollada despues del main)
double EcuacionDiferencialOrdinaria(double t, double y);

int main()
{
    /**
     * @param a,b Intervalos de tiempo [a,b]
     * @param y0 Punto inicial de y(t)
     * @param Y Conjunto aproximado y(t)
     * @param T Conjunto tiempo
     * @param M Cantidad de subintervalos
     * @param h Paso de cada subintervalo
     */
    double a = 0, b = 10, y0 = 0.1, h = 0.05;
    const int M = (b-a)/h;
    double Y[M+1], T[M+1];

    // Columnas del archivo .csv
    std::ofstream file("HeunMethod_cpp_to_py.csv");
    file << "Funcion" << "," << "Tiempo" << "\n";
    // Condiciones Iniciales
    Y[0] = y0 ; T[0] = a;
    file << Y[0] << "," << T[0] << "\n";

    // Metodo de Euler con correccion de Heun
    for(int i=0; i<=M ; i++)
    {
        // Intervalos de tiempo
        T[i+1] = T[i] + h;

        double k1, k2;
        k1 = EcuacionDiferencialOrdinaria(T[i], Y[i]);
        k2 = EcuacionDiferencialOrdinaria(T[i+1], Y[i]+h*k1);
        Y[i+1] = Y[i] + h/2*(k1+k2);

        // Carga de datos de cada tiempo y aproximacion
        file << Y[i+1] << "," << T[i+1] << "\n";
    }

    file.close();
}

// Ecuacion diferencial a resolver
double EcuacionDiferencialOrdinaria(double t, double y)
{
    const double e = 2.71828;
    return pow(e,-2*t)-2*y;
}