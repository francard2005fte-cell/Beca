#include <iostream>
#include <cmath>
#include <fstream>
#include <vector>
#include <omp.h>

// Funciones de entorno del rectangulo
// 1 <= j <= m-1
double front_izquierda(double y){return 0;}
double front_derecha(double y){return 100;}
// 1 <= i <= n-1
double front_arriba(double x){return 90;}
double front_abajo(double x){return 200;}

int main()
{
    double x1=0,x2=1.5,y1=0,y2=1.5,h=0.005,tol = 1.e-7;
    const int m = (int)(y2-y1)/h, n = (int)(x2-x1)/h, Maxit = 10000;
    const double pi = 3.141592653589793;
    // Conjuntos longitud x, y y solucion 
    double X[n], Y[m];
    std::vector <std::vector <double>> U( m, std::vector <double> (n,0.0));
    for(int i=0; i<n; i++){X[i]=x1+i*h;};
    for(int i=0; i<m; i++){Y[i]=y1+i*h;};
    
    // Defino entornos de U
    for(int i=0; i<m;i++)
    {
        U[i][0] = front_izquierda(Y[i]);
        U[i][n-1] = front_derecha(Y[i]);
    }
    for(int i=0; i<n; i++)
    {
        U[0][i] = front_arriba(X[i]);
        U[m-1][i] = front_abajo(X[i]);
    }
    U[0][0] = (U[0][1]+U[1][0])/2;          // Esquina arriba izquierda
    U[0][n-1] = (U[0][n-2]+U[1][n-1])/2;       // Esquina arriba derecha
    U[m-1][0] = (U[m-1][1]+U[m-2][0])/2;       // Esquina abajo izquierda
    U[m-1][n-1] = (U[m-1][n-2]+U[m-2][n-1])/2;    // Esquina abajo derecha

    // Parametro de sobrerelajacion
    double w = 4/(2 + sqrt(4 - (cos(pi/(n-1)) + pow(cos(pi/(m-1)),2.))));

    double Err = 1, cnt = 0;
    while(cnt<Maxit && Err>tol)
    {
        Err = 0;
        #pragma omp parallel for reduction(max:Err)
        for(int j = 1; j<m-1; j++)
        {
            //Defino variables para cada hilo
            double u_anterior, promedio, u_nuevo, diferencia;
            for(int i = 1; i<n-1; i++)
            {
                // Tomo el punto a aproximar
                u_anterior = U[j][i];
                // promedio con los 4 aledaños
                promedio = (U[j-1][i]+U[j+1][i]+U[j][i-1]+U[j][i+1])/4;
                // Realizo la correccion
                u_nuevo = (1-w)* u_anterior + w*promedio;  
                // Reemplazo el punto con la correccion
                U[j][i] = u_nuevo;
                
                diferencia = u_nuevo - u_anterior;
                
                if (std::abs(diferencia)> Err)
                {
                    Err = std::abs(diferencia);
                }

            }
        }// end parallel region
    cnt += 1;
    }
    // Guardado de datos para graficar
    std::ofstream file("EcuacionEliptica.csv");
    for(int j=0; j<m; j++)
    {
        for(int i=0; i<n; i++)
        {
            file << U[j][i];
            if(i<n){file<<",";}
        }
        file << "\n";
    }
    file.close();
}
