#include <iostream>
#include <cmath>

double Funcion(double x){
    return x+1;
}

int main(){
/**
 * Aproximacion de raices de una funcion f(x) por metodo de biseccion partiendo de dos puntos x1, x2
 * @param x1,x2 Parametros iniciales
 * @param xmid x intermedio
 * @param Funcion Funcion a aproximar raiz
 * @param Maxit Maximo de iteraciones
 * @param iter contador
 * @param tol Tolerancia
 * @param Error Error
 */
    double x1,x2, tol = 1.e-6, xmid, Maxit = 100, iter = 0, Error = 1;
    std::cout<<"ingrese parametros iniciales x1, x2: ";
    std::cin>>x1>>x2;
    
    // Condicion de resolucion un valor positivo y otro negativo
    if(Funcion(x1)*Funcion(x2)>= 0){
        std::cout<<"Valores iniciales del mismos signo";
    }

    while (iter < Maxit && Error > tol)
    {
        iter++;
        xmid = (x1+x2)/2;
        Error = std::abs(x1 - x2);
        //condicion de cambio de intervalo
        if(Funcion(x1)*Funcion(xmid)>=0)
        {
            x1 = xmid;
        }
        else
        {
            x2 = xmid;
        }

        std::cout<<"x1: "<<x1<<", x2: "<<x2<<", xmid: "<<xmid<<", Error: "<<Error<<"\n";
    }
    std::cout<<"raiz = "<<xmid;
    return 0;

}