#include <iostream>
#include <cmath>


int main()
{
    float x,y;
    std::cout<<"ingrese coordenadas (x,y): "<<"\n";
    std::cin>>x>>y;
    double r = sqrt(x*x+y*y);
    if (r!=0)
    {
        double theta =  atan2(y,x);
        double pi = 3.14159;
        std::cout<<"Angulo: "<<theta*180./pi<<"\n"<<"Radio: "<<r;
    }
    return 0;
}