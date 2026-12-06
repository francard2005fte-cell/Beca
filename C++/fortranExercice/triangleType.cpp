#include <iostream>

int main(){
    int a,b,c;
    std::cout<<"ingrese lados(enteros) a, b, c"<<"\n";
    std::cin>>a>>b>>c;
    if (a==b==c)
    {
        std::cout<<"equilatero";
    }
    else
    {
        if (a==b || a==c || b==c)
        {
            std::cout<<"isoceles";
        }
        else
        {
            std::cout<<"escaleno";
        }
    }
}