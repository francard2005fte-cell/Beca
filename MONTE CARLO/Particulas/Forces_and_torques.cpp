#include <iostream>
#include <cmath>
#include <omp.h>
#include <fstream>
#include "include/random.hpp"
#include <algorithm>

#define NTHREADS 8

// Usamos el thread_local, ideal para simulaciones particulas concurrentes
using Random = effolkronium::random_thread_local;

int Lado_Espacio_Total = 5, a = 2, b = 2, N_Points = 1000000, m = 2;
const double PI = 3.14159265358979323846;

double particle(int x0, int y0, double a ,double b ,int m, double x, double y)
{
    /*Funcion super-elipce
    a; Ancho
    b; Largo
    m; Curvatura
     */

    int exponente = 2*m;
    double termino_x = pow(abs((x-x0)/a),exponente);
    double termino_y = pow(abs((y-y0)/b),exponente);
    return termino_x + termino_y <= 1.0;
}

double Punto_random(double Inicio_intervalo, double Final_intervalo)
{
    /*
    Generador punto random en un cuadrado de lados dados
    */
    double Punto = Random::get(Inicio_intervalo, Final_intervalo);
    return Punto;
}

double Producto_Escalar(double x1,double y1,double x2,double y2)
{
    return x1*x2+y1*y2;
}

double Producto_Vectorial(double x1, double y1, double x2, double y2)
{
    return x1*y2 - y1*x2;
}

struct Resultado {
    double area_interseccion;
    double centroide_x;
    double centroide_y;
    int total_hits;
    // Estos vectores guardarán TODOS los puntos interiores
    std::vector<double> puntos_x;
    std::vector<double> puntos_y;
};

Resultado Verificador_interseccion(double x1, double y1, double x2, double y2)
{
    Resultado res;
    res.total_hits = 0;
    res.area_interseccion = 0;

    int In_iter = 0, iter = 0;
    double x_test = 0, y_test = 0, Area_interior, Phi, x_in = 0.0, y_in = 0.0;
    std::vector <double> Centroide_Area(2);

    // Delimitacion intervalo Fijado en la primer particula
    double Lado_inf = std::min(y1,y2) - b;
    double Lado_sup = std::max(y1,y2) + b;
    double Lado_izq = std::min(x1,x2) - a;
    double Lado_drc = std::max(x1,x2) + a;

    double Area = (Lado_drc - Lado_izq) * (Lado_sup - Lado_inf);

    for(int i = 0; i < N_Points; i++)
    {
        x_test = Random::get(Lado_izq, Lado_drc);
        y_test = Random::get(Lado_inf, Lado_sup);


        if(particle(x1, y1, a, b, m, x_test, y_test) && particle(x2, y2, a, b, m, x_test, y_test))
        {
            res.total_hits ++;

            x_in += x_test;
            y_in += y_test;

            res.puntos_x.push_back(x_test);
            res.puntos_y.push_back(y_test);

        }
    }
// Si hubo choque, calculamos los datos finales y los metemos en la caja
    if (res.total_hits > 0) {
        double Phi = (double)res.total_hits / N_Points;
        res.area_interseccion = Area * Phi;
        res.centroide_x = x_in / res.total_hits;
        res.centroide_y = y_in / res.total_hits;
    }

    return res; // Devolvemos la caja completa con todo adentro
}

struct Particula {
    // Usamos double para el estado ACTUAL y vector si quieres guardar el HISTORIAL
    double x = 0.0, y = 0.0;
    double vx = 0.0, vy = 0.0;
    double ax = 0.0, ay = 0.0;
    double fx = 0.0, fy = 0.0;
    double theta = 0.0;       // Ángulo
    double w_angular = 0.0;   // Velocidad angular
    double momento = 0.0;     // Torque

    double masa = 1.0; 
    double inercia = 0.5;
    
    // Si necesitas guardar la trayectoria para el CSV:
    std::vector<double> historial_x, historial_y, historial_fx, historial_fy, historial_M, historial_vx, historial_vy, historial_ax, historial_ay;
};


// Devuelve el versor unitario que apunta de P1 a P2
std::pair<double, double> Vector_Normal(Particula p1, Particula p2) {
    double dx = p2.x - p1.x;
    double dy = p2.y - p1.y;
    double dist = sqrt(dx*dx + dy*dy);
    return {dx/dist, dy/dist};
}
std::pair<double, double> Vector_Tangencial(Particula p1, Particula p2) {
    double dx = p2.x - p1.x;
    double dy = p2.y - p1.y;
    double dist = sqrt(dx*dx + dy*dy);
    return {-dx/dist, dy/dist};
}

// FUNCIONES DE INTERACCION
std::pair<double,double> N_E_F(Particula p1, Particula p2,double k_Norm, double delta_Norm,double alpha) // Normal Elastic Force
{
    return {-k_Norm * delta_Norm * cos(alpha), -k_Norm * delta_Norm * sin(alpha) }; // Versor normal
}
std::pair<double,double> N_D_F(Particula p1, Particula p2,double gamma_Norm, double delta_Norm, double Normalx,double Normaly, double alpha) // Normal damping Force
{
    return {-gamma_Norm * Producto_Escalar(Normalx,Normaly, p1.vx,p1.vy)*sin(alpha),-gamma_Norm * Producto_Escalar(Normalx,Normaly, p1.vx,p1.vy)*cos(alpha)}; // Versor normal
}
std::pair<double,double> T_E_F(double k_Tang, double delta_Tang, double  alpha) // Tangential Elastic Force
{
    return {-k_Tang * delta_Tang * cos(alpha), -k_Tang * delta_Tang * sin(alpha) }; // Versor tangencial
}
std::pair<double,double> T_D_F(Particula p1, Particula p2,double gamma_Tang, double delta_Norm, double Tangencialx,double Tangencialy,  double alpha) // Tangencial damping Force
{
        return {-gamma_Tang * Producto_Escalar(Tangencialx,Tangencialy, p1.vx, p2.vy)*sin(alpha),-gamma_Tang * Producto_Escalar(Tangencialx,Tangencialy, p1.vx, p2.vy)*cos(alpha)}; // Versor normal
}
double M_T(double C_x, double C_y, std::vector<double> F_T )
{
    return Producto_Vectorial(C_x, C_y, F_T[0], F_T[1]);
}
double M_N(double C_x, double C_y, std::vector<double> F_N)
{
    return Producto_Vectorial(C_x, C_y, F_N[0], F_N[1]);
}

Particula Movimiento_Particula(Particula p, double F_X, double F_Y, double tiempo)
{

    // Aceleracion
    p.ax = F_X / p.masa;
    p.ay = F_Y/p.masa;
    p.historial_ax.push_back(p.ax);
    p.historial_ay.push_back(p.ay);

    // Velocidad
    p.vx += p.ax*tiempo;
    p.vy += p.ay*tiempo;
    p.historial_vx.push_back(p.vx);
    p.historial_vy.push_back(p.vy);

    // Posicion
    p.x += p.vx*tiempo ;
    p.y += p.vy*tiempo ;
    p.historial_x.push_back(p.x);
    p.historial_y.push_back(p.y);

    return p;
}



int main()
{
    // Funcion de resolucion si dos particulas se superponen o no mediante metodo de Monte Carlo dentro de un cuadrado
    std::vector <double> R[2];

    Particula P_1;
    Particula P_2;
    int N_steps = 100;
    double t1 = 0.0, t2 = 10.0; // [s] 
    double steps = (double)(t2-t1)/N_steps;
    double tiempo = 0;

    std::ofstream file("Puntos.csv");
    file << "ValoresX,ValoresY, ValoresCentroideX, ValorCentroideY,Part_1.X,P_1.Y,P_2.X,P_2.Y,Tiempo"<< std::endl;

    for(double t = t1; t < N_steps; t ++)
    {
        tiempo += (t2-t1)/N_steps;
        P_1.fx = 0.0; P_1.fy = 0.0;
        P_2.fx = 0.0; P_2.fy = 0.0;


        P_1.vx = 1.0; P_1.vy = 1.0;
        P_2.vx = 0.0; P_2.vy = 0.0;

        // Asignación Puntos 1 y 2
        if(P_1.x == 0.0 && P_1.y == 0.0 && P_2.x == 0.0 && P_2.y == 0.0)
        {
            P_1.x = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);
            P_1.y = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);
            
            P_2.x = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);
            P_2.y = Punto_random(-Lado_Espacio_Total, Lado_Espacio_Total);
        }

        bool Interseccion = true;
        int iter_intersecciones = 0;


        Resultado Datos = Verificador_interseccion(P_1.x, P_1.y, P_2.x, P_2.y);;
        if (Datos.total_hits > 0)
        {
            std::cout << "SUPERPOSICION, Area interseccion: " << Datos.area_interseccion << std::endl;
            std::cout << "Centroide de area : (" << Datos.centroide_x << " , " << Datos.centroide_y << ")" << std::endl;


            for(int i = 0; i< N_steps; i++)
            {
                file << Datos.puntos_x[i] << ","<<Datos.puntos_y[i];
                file << "," << Datos.centroide_x << ","<< Datos.centroide_y;
                file <<"," << P_1.x <<","<<P_1.y<<","<<P_2.x<<","<<P_2.y<< ","<< tiempo ;
                file << std::endl;
            }

            // Calculo de la mecanica
            double delta_Norm = sqrt(Datos.area_interseccion*2/PI);
            std::pair <double,double> vector_normal = Vector_Normal(P_1, P_2);
            std::pair <double,double> vector_tangencial = Vector_Tangencial(P_1, P_2);

            double alpha = atan2(vector_normal.second,vector_normal.first);
            std::vector<double> velocidad = {P_1.vx - P_2.vx, P_1.vy - P_2.vy};

            double k=0.5, gamma_Norm = 1, gamma_Tang = 1, delta_Tang = delta_Norm, u = 0.3;

            std::vector<double> F_T = {T_D_F(P_1, P_2, gamma_Tang, delta_Norm, vector_tangencial.first, vector_tangencial.second, alpha).first + T_E_F(k, delta_Tang, alpha).first, T_D_F(P_1, P_2, gamma_Tang, delta_Norm, vector_tangencial.first, vector_tangencial.second, alpha).second+ T_E_F(k, delta_Tang, alpha).second};
            std::vector<double> F_N = {N_E_F(P_1,P_2, k, delta_Norm,alpha).first + N_D_F(P_1 , P_2, gamma_Norm, delta_Norm, vector_normal.first,vector_normal.second, alpha).first, N_E_F(P_1,P_2, k, delta_Norm,alpha).second + N_D_F(P_1 , P_2, gamma_Norm, delta_Norm, vector_normal.first,vector_normal.second, alpha).second};

            // Condicion de deslizamiento
            std::vector<double> F_Roce = {u*F_N[0], u*F_N[1]};
            
            double R_Roce = sqrt(F_Roce[0]*F_Roce[0]+F_Roce[1]*F_Roce[1]);
            double R_F_T = sqrt(F_T[0]*F_T[0]+F_T[1]*F_T[1]);
            if(R_F_T <= R_Roce)
            {
                F_T = {0.0,0.0};
            }

            // Calculo de Fuerzas
            double Fx = F_N[0] + F_T[0];
            double Fy = F_N[1] + F_T[1];

            P_1.fx = Fx; P_1.fy = Fy; P_2.fx = -Fx; P_2.fy = -Fy;
            P_1.historial_fx.push_back(P_1.fx);
            P_1.historial_fy.push_back(P_1.fy);
            P_2.historial_fx.push_back(P_2.fx);
            P_2.historial_fy.push_back(P_2.fy);

            // Calculo Momentos
            double Moment = M_T(Datos.centroide_x, Datos.centroide_y, F_T) + M_N(Datos.centroide_x, Datos.centroide_y, F_N);
            P_1.historial_M.push_back(Moment);
            P_2.historial_M.push_back(-Moment);

            P_1 = Movimiento_Particula(P_1, Fx, Fy, steps);
            P_2 = Movimiento_Particula(P_2, -Fx, -Fy, steps);

            std::cout << "Posicion (x1,y1) = (" << P_1.x << ", " << P_1.y << ")" << std::endl;
            std::cout << "Velocidad (v1x,v1y) = (" << P_1.vx << ", " << P_1.vy << ")" << std::endl;
            std::cout << "Aceleracion (a1x,a1y) = (" << P_1.ax << ", " << P_1.ay << ")" << std::endl;
            std::cout << "Fuerzas (F1x,F1y) = (" << P_1.fx << ", " << P_1.fy << ")" << std::endl;
            std::cout << "TIEMPO = "<< tiempo<< std::endl;

        }
        else
        {
            std::cout << "NO EXISTE INTERSECION" << std::endl;
            continue;
        }
    }
    file.close();
}
