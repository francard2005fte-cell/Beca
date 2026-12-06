// --------------- VARIABLES --------------------
// Generalmente si una variable se declara antes de la region paralela es globalñ y si se define dentro es privada

// Compartidas : usa variables globales que usa cada hilo
#pragma omp parallel shared

// Privadas : Crea variables propias de cada hilo
#pragma omp parallel private

// Al ejecutar un fork cada hilo tiene su programa y su memoria (variables privadas) ademas de tener acceso a la memoria del programa completo (variables compartidas)