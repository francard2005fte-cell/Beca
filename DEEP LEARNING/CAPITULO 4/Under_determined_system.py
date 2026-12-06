import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import minimize
import torch

device = "cuda"
dtype = torch.float32

n = 20; m = 100
A = torch.rand((n,m), device=device, dtype=dtype) # Model Terms
b = torch.rand(n, device=device, dtype=dtype)  # Outcomes

# def two_norm(x):
#     return np.linalg.norm(x, ord=2)

# def one_norm(x):
#     return np.linalg.norm(x, ord=1)

# constr = ({"type":"eq","fun": lambda x: A @ x - b})

x1 = torch.nn.Parameter(torch.rand(m, device=device, dtype=dtype))
# x2 = torch.rand(m)
# x0 = np.random.rand(m)

# res = minimize(two_norm, x0, method="SLSQP", constraints=constr)
# x2 = res.x

# res = minimize(one_norm, x0, method="SLSQP", constraints=constr)
# x1 = res.x

optimizer1 = torch.optim.Adam([x1], lr = 0.1)

lam1=0.1
lam2=0.1
for step in range(1000):
    optimizer1.zero_grad()

    error_loss = torch.sum((A @ x1 - b) ** 2)
    
    lasso_penalty = lam1 * torch.sum(torch.abs(x1))
    
    ridge_penalty = lam2 * torch.sum(x1 ** 2)
    
    # Pérdida Total (Elastic Net)
    loss1 = error_loss + lasso_penalty + ridge_penalty

    loss1.backward()

    optimizer1.step()

print("\nResultado final de x1:")
print(x1.detach())