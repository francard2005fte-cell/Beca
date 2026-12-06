#include <iostream>
#include <cmath>

int main(){
    float a,b,c;
    std::cout<<"ingrese coeficientes a,b,c: \n";
    std::cin>>a>>b>>c;
    float delta = b*b - 4 * a * c;
    if (delta >= 0){
        float x1 = (-b + sqrt(delta))/(2*a);
        float x2 = (-b - sqrt(delta))/(2*a);
        std::cout<<"raices reales ("<<x1<<","<<x2<<")";
    }
    if (delta<0){
        float x1 = -b/(2*a);
        float x2 = -b/(2*a);
        float x1i = sqrt(-delta)/(2*a);
        float x2i = sqrt(-delta)/(2*a);
        std::cout<<"raices complejas ("<<x1<<"+i"<<x1i<<","<<x2<<"+i"<<x2i<<")";
    }
}