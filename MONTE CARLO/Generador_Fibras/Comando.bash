g++ -fopenmp Generador_Fibras.cpp -o Generador_Fibras
./Generador_Fibras

g++ -fopenmp Coorelacion_S2_Variando_L.cpp -o Coorelacion
./Coorelacion

g++ -fopenmp Coorelacion_S3_Variando_L.cpp -o Coorelacion_S3
./Coorelacion_S3
python Graficador_S3.py