double A[10]; // golbal
int main()
{
    int index[10]; //global
    #pragma omp parallel
        work(index) // privada
    std::cout<<index[0];
}

extern double A[10];
void work(int *index)
{
    double temp[10]; // privada
    static int count; // privada
}