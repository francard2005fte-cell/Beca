#include <iostream>
#include <cmath>
#include <fstream>
#include <vector>

std::vector<double> sistrigonal(double A[], double B[], double C[], double D[], int N);

double p(double t);
double q(double t);
double r(double t);

int main()
{
/** 
*    Resolucion Ecuaciones diferenciales de 2do orden del tipo X" = p(t) * x' + q(t) * x + r(t) mediante metodo de diferencias finitas.
*    X' = (x(t(i+1))-x(t(i)))/2*h  #derivada en el punto central mediante los puntos de alrededor
*    X" = (x(t(i-1)) - 2*x(t(i)) + x(t(i+1))) / h**2 #diferencia entre pendientes hacia delante y atras
*    se resuleve sistema matricial trigonal con coedicientes
*    A(i) = -1 - h/2 * P(i)      #x(i-1)
*    B(i) = 2 - h**2 * q(i)      #x(i)
*    C(i) = h/2 * p(i) -1        #x(i+1)
*    D(i) = -h**2 * r(t)
*/
    std::ofstream file("DiferenciasFinitas.csv");
    file << "Tiempo" << "," << "Funcion" << "\n";


    const int  M =20 , N = M-1;
    double a = 0, b = 4, alpha = 1.25, beta = -0.95, h = (b-a)/M;
    double Va[N], Vb[N], Vc[N], Vd[N], T[N+1];
    T[0] = a+h;

    for(int i = 0; i<N; i++)
    {
        T[i+1] = T[i] + h;

        Va[i] = -1 - h/2 * p(T[i]);
        Vb[i] = 2 + h*h * q(T[i]);
        Vc[i] = h/2 * p(T[i]) - 1;
        Vd[i] = -h*h * r(T[i]);
    }
    // Ajuste de fronteras
    Vd[0] -= Va[0] * alpha;
    Vd[N-1] -= Vc[N-1] * beta;

    std::vector <double> resultado = sistrigonal(Va,Vb,Vc,Vd,N);
    for(int i=0; i<N ; i++)
    {
        file << T[i] << "," << resultado[i] <<"\n";
    }
    file.close();

}

double p(double t){return (2*t)/(1+t*t);}
double q(double t){return -2/(1+t*t);}
double r(double t){return 1;}

std::vector<double> sistrigonal (double A[], double B[], double C[], double D[], int N)
{
/**
*    Resolucion sistema matricial trigonal mediante eliminacion de la diagonal inferior y normalizacion de la diagonal principal
*    @param A Diagonal inferior
*    @param B: Ciagonal intermedia
*    @param C: Diagonal superior
*    @param D: Vector de terminos independientes
*    @param X: Vecrot solucion
*/
    std::vector <double> Ac(N) , Bc(N) , Cc(N) , Dc(N) , X(N);

    for(int i =0; i<N;i++)
    {
        Ac[i] = A[i];
        Bc[i] = B[i];
        Cc[i] = C[i];
        Dc[i] = D[i];
    }

    for(int i=1; i<N; i++)
    {
        double multi = Ac[i] / Bc[i-1];
        Bc[i] = Bc[i] - multi * Cc[i-1];
        Dc[i] = Dc[i] - multi * Dc[i-1];
    }
    X[N-1] = Dc[N-1]/Bc[N-1];

    for(int i = N-2; i>-1; i--)
    {
        X[i] = (Dc[i] - Cc[i] * X[i+1])/Bc[i];
    }
    return X;
}