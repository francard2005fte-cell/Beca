/* ===================== MACHETE OPENMP (C/C++) ===================== */

#include <omp.h>
#include <stdio.h>

/* OpenMP permite paralelizar programas usando múltiples threads en
   arquitecturas de memoria compartida. Usa el modelo Fork–Join:
   1 thread → fork → varios threads ejecutan → join → 1 thread */

/*---------------------- DEFINIR NUMERO DE THREADS ----------------------*/

omp_set_num_threads(4);   // define cuantos threads usar

/*--------------------------- REGION PARALELA ---------------------------*/

#pragma omp parallel
{
    // codigo ejecutado por todos los threads
}

/*--------------------------- VARIABLES --------------------------------*/

/* shared(x)
   todos los threads comparten la misma variable */

#pragma omp parallel shared(x)

/* private(x)
   cada thread tiene su propia copia */

#pragma omp parallel private(x)

/* firstprivate(x)
   cada thread tiene copia privada inicializada */

#pragma omp parallel firstprivate(x)

/*---------------------- IDENTIFICACION DE THREADS ----------------------*/

int id = omp_get_thread_num();      // ID del thread (0,1,2...)
int nthreads = omp_get_num_threads(); // numero total de threads

/*--------------------------- PARALLEL FOR ------------------------------*/

/* divide automaticamente las iteraciones del loop entre threads */

#pragma omp parallel for
for(int i = 0; i < N; i++)
{
    trabajo(i);
}

/*---------------------------- SECTIONS --------------------------------*/

/* ejecutar tareas diferentes en paralelo */

#pragma omp parallel sections
{
    #pragma omp section
    tarea1();

    #pragma omp section
    tarea2();

    #pragma omp section
    tarea3();
}

/*----------------------------- SINGLE ---------------------------------*/

/* solo un thread ejecuta el bloque */

#pragma omp single
{
    printf("Lo ejecuta un solo thread\n");
}

/*----------------------------- MASTER ---------------------------------*/

/* solo el thread maestro (ID = 0) ejecuta el bloque */

#pragma omp master
{
    printf("Solo el thread master\n");
}

/*---------------------------- CRITICAL --------------------------------*/

/* evita data race: solo un thread entra a la vez */

#pragma omp critical
{
    suma += valor;
}

/*----------------------------- BARRIER --------------------------------*/

/* todos los threads esperan hasta que todos lleguen */

#pragma omp barrier

/*-------------------------- FUNCIONES UTILES --------------------------*/

omp_get_thread_num();      // ID del thread
omp_get_num_threads();     // numero total de threads
omp_set_num_threads(n);    // definir cantidad de threads
omp_get_wtime();           // medir tiempo de ejecucion

/*---------------------- PROBLEMAS COMUNES -----------------------------*/

/* DATA RACE
   dos threads modifican la misma variable al mismo tiempo
   solucion: critical, atomic, reduction */

/* FALSE SHARING
   threads escriben variables distintas pero en la misma cache line
   solucion: padding o variables privadas */

/*----------------------------- REDUCTION ------------------------------*/

/* forma eficiente de acumular resultados */

#pragma omp parallel for reduction(+:sum)
for(int i = 0; i < N; i++)
{
    sum += f(i);
}

/* ==================================================================== */