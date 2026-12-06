#include <iostream>

int main(double r){
    std::cout<<"ingrese radio :";
    std::cin>>r;
    
    const double PI = 3.14159;
    double A = 2 * PI * r;

    std::cout<<A<<" cm";
    

}