#include <iostream>
#include <cmath>
#include <fstream>

using namespace std;

double EcuacionDiferencialOrdinaria(double t,double y);
int main(){
    double a=0.,b=3.,y0 =1. ,h =0.1;
    const int M = ((b-a)/h);
    double P[M+1], T[M+1];

    std::ofstream file("Datos.csv");

    // Condicion inicial
    P[0] = y0;
    T[0] = a;

    file << "Funcion" << "," << "Tiempo" << "\n";
    file << P[0] << "," << T[0] << "\n";
    for(int i=0;i<=M;i++)
    {
        T[i+1] = T[i]+h;
        P[i+1] = P[i]+h*EcuacionDiferencialOrdinaria(T[i],P[i]);
        file << P[i+1] << "," << T[i+1] << "\n";
    }

    file.close();
	return 0;
}
double EcuacionDiferencialOrdinaria(double t,double y){
    return 3*y+3*t;
}