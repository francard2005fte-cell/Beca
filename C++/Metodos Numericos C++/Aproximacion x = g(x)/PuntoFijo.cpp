#include <iostream>
#include <cmath>

double Funcion(double x){
    //return pow((x+6),0.5);        //ej 1
    //return 1 + 2/x;             //ej 2
    return pow((x+2),0.5);         //ej 3  
}

int main(){
    /** Resolucion de punto fijo de funciones del estilo x = g(x)
     * @param x0 Punto inicial
     * @param Funcion Funcion a resolver
     * @param P Conjunto de sucesion
     * @param tol Tolerancia
     * @param error Error maximo
     * @param Maxit Maximo de iteraciones = 220
     */
    const int Maxit = 200;
    double x0, P[Maxit], tol = 1.e-4;
    std::cout<<"ingrese valor inicial: ";
    std::cin>>x0;
    int iter = 0;  
    P[0] = x0;
    while(iter<Maxit){
        iter+=1;
        P[iter] = Funcion(P[iter-1]);
        std::cout<<"Numero de iteracion: "<<iter<<", Valor aproximado: "<<P[iter]<<"\n";

        if(std::abs(P[iter-1]-P[iter])<=tol){
            std::cout<<"Punto fijo = "<<P[iter];
            return 0;
        }
    }


}