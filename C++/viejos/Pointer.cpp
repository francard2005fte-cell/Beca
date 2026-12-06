#include <iostream>

int main(){
    int x = 3;
    int* y = &x;
    std::cout<<y<<"\n";
    std::cout<<*y<<"\n";
    std::cout<<x;
}