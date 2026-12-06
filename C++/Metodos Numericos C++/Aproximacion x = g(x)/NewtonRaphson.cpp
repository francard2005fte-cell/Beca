#include <iostream>
#include <cmath>
/** Resolucion ecuaciones por metodo de Newton Raphson
 * @param Funcion Funcion a aproximar g(x)
 * @param DFuncion Derivada de la funcion dg(x)/dx
 * @param G Aproximacion iterativa de Newton Raphson
 * @param x0 Punto inicial
 * @param Maxit Maximo de iteraciones
 * @param iter contador
 * @param tol Tolerancia
 * @param Error Error
 */
double Funcion(double x)
{
    return pow((x*4-2),0.5)-2;
}
double DFuncion(double x)
{
    return 0.5*4*pow((x*4-2),-0.5);
}

int main()
{
    const int Maxit = 20;
    int iter = 0;
    double  tol = 1.e-6, Error = 1, x0, P[Maxit], cociente, y;
    
    // Carga de punto inicial
    std::cout<<"ingrese valor inicial: ";
    std::cin>>x0;
    P[0] = x0;

    while(iter < Maxit && Error > tol)
    {
        // Desarrollo P(x) = x - f / df 
        cociente = Funcion(P[iter])/DFuncion(P[iter]);
        P[iter+1] = P[iter] - cociente;

        // Error entre dos parametros aledaños
        Error = std::abs(P[iter] - P[iter+1]);
        // Correccion de Newton Raphson
        y = Funcion(P[iter+1]);
        std::cout<<"Valor de aproximacion: "<< P[iter+1]<<", Valor de la funcion: "<<y<<"\n";
        iter++;
    }
}