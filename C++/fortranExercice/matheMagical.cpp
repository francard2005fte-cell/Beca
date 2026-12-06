#include <iostream>

int main()
{
    std::cout<<"ingrese numero(entero): ";
    int a;
    std::cin>>a;
    while(a!=1)
    {
        std::cout<<a<<"\n";
        if (a%2==0){
            a/=2;
        }
        else{
            a = 3*a + 1;
        }
    }
    std::cout<<a;
}