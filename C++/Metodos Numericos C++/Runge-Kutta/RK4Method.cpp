#include <cmath>
#include <iostream>
#include <fstream>

// Defino la funcion para satisfacer el compilador
double EcuacionDiferencialOrdinaria(double t, double y);

int main()
{
    //defino variables
    double a=0, b=1, y0=1, h=0.05;
    const int M = (b-a)/h;
    double Y[M+1], T[M+1];

    // Condiciones Iniciales
    Y[0] = y0 ; T[0] = a;
    
    // Conexion con archivo csv y determino columnas
    std::ofstream file("RK4_cpp_to_py.csv");
    file << "Funcion" << "," << "Tiempo" << "\n";
    file << Y[0] << "," << T[0] << "\n";

    for(int i = 0; i<=M; i++)
    {
        // Interavalos de tiempo
        T[i+1] = T[i] + h;
        double k1,k2,k3,k4;

        k1 = h*EcuacionDiferencialOrdinaria(T[i],Y[i]);
        k2 = h*EcuacionDiferencialOrdinaria(T[i]+h/2, Y[i] + k1/2);
        k3 = h*EcuacionDiferencialOrdinaria(T[i]+h/2, Y[i] + k2/2);
        k4 = h*EcuacionDiferencialOrdinaria(T[i]+h, Y[i]+k3);
        Y[i+1] = Y[i] + (k1+2*k2+2*k3+k4)/6;

        // Carga de datos
        file << Y[i+1] << "," << T[i+1] << "\n";
    }
    file.close();
}

double EcuacionDiferencialOrdinaria(double t, double y)
{
    return 3*t+3*y;
}