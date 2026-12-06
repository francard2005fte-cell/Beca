g++ -fopenmp Condiciones_Esferas.cpp -Iinclude -o Condiciones
Condiciones

g++ -fopenmp Generador_Esferas.cpp -Iinclude -o Generador
./Generador

python Graficador.py
