import numpy as np
import time


def random(seed):
    np.random.seed(seed)
    num_random = np.random.randint(100000)
    return num_random **2
t0= time.time()
res = []
for i in range(10000000):
    res.append(random(i))
t1 = time.time()
print(f"tiempo = {t1 - t0}")
