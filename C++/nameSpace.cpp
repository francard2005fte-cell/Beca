#include <iostream>

namespace primero{
    int x = 1;
}

int main(){
    int x = 3;
    std::cout<<"X= "<<primero::x<<"\n";
    std::cout<<"X= "<<x;
}