import multiprocessing as mp
import numpy as np
import time

n_cpu = mp.cpu_count()

def random(seed):
    np.random.seed(seed)
    num_random = np.random.randint(0, 100000)
    return num_random**2

if __name__ == "__main__":
    t0 = time.time()
    n_cpu = mp.cpu_count()

    pool = mp.Pool(processes = n_cpu)
    res = pool.map(random, range(10000000))
    pool.close()
    pool.join()

    # res.append(random(i))
    t1 = time.time()
    print(f"tiempo ejecucion {t1 - t0} s")
# print (f"number of Cpu: {mp.cpu_count()}")


