#include <string>
#include <iostream>

int main(){
    std::string s;
    std::cout<<"ingrese texto";
    std::getline(std::cin, s);
    // char c1 = s[0];
    // char c2 = s.at(1);
    // char c3 = s[2];
    // char c4 = s.at(3);
    // char c5 = s.at(4);

    // std::cout<<c1<<c2<<c3<<c4<<c5;
    if(s == "Hello")
    {
    std::cout<<"\n"<<"son iguales";
    }
    else{
        std::cout<<"incorrecto";
    }
}