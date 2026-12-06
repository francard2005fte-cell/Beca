import matplotlib.pyplot as plt
import numpy as np
import torch 
from torch.distributions.multinomial import Multinomial
from d2l import torch as d2l
import random

# Generador random de tiros de monedas
num_tosses = 100
heads = sum([random.random()>0.5 for _ in range(num_tosses)])
tails = num_tosses - heads
print("heads, tails: ", [heads, tails])

# Prueba para ejecutar multinomial con condiciones
fair_probs = torch.tensor([0.5,0.5])
multi = Multinomial(100, fair_probs).sample() / 100 # .sample() hace que se ejecute
print(multi)

# Test del metodo multinomial
counts = Multinomial(1,fair_probs).sample((10000,))
cum_counts = counts.cumsum(dim=0)
estimates = cum_counts/cum_counts.sum(dim=1, keepdims=True)
estimates = estimates.numpy()

plt.plot(estimates[:,0], label=("P(coin=heads)"))
plt.plot(estimates[:,1], label=("P(coin=tails)"))
plt.axhline(y=0.5,color="black", linestyle='dashed')
plt.xlabel("Samples")
plt.ylabel("Estimated Probability")
plt.legend()
plt.show()