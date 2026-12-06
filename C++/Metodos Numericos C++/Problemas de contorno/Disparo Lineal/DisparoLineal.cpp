#include <cmath>
#include <fstream>
#include <iostream>

/**
 * Resolucion de ecuaciones diferenciales de la forma y" = x'*p(t) + x*q(t) + r(t)
 */

//defino funciones p(x), q(x), r(x)
double p(double);
double q(double);
double r(double);
// sistema para cada sistema de ecuaciones u,v donde du/dt = dv/dt = y
double Derivada_uv_t(double, double, double);
double Derivada2_u_t(double, double, double);
double Derivada2_v_t(double, double, double);

int main()
{
    double a, b, x0, y0;
    const int M = 20;
    double h = (b-a)/M;
    // Conjuntos 
    double F[M+1], G[M+1], T[M+1];
    // Condiciones iniciales
    F[0] = x0 ; G[0] = y0;

    // Resolucion por metodo RK4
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

double p(double t){return (2*t)/(1+t*t);}
double q(double t){return -2/(1+t*t);}
double r(double t){return 1;}

double Derivada_uv_t(double t, double x, double y){return y;}
double Derivada2_u_t(double t, double x, double y){return p(t)*y+q(t)*x+r(t);}
double Derivada2_v_t(double t, double x, double y){return p(t)*y+q(t)*x;}