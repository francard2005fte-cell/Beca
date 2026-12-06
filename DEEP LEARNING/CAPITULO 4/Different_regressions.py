import torch
import matplotlib.pyplot as plt
import numpy as np
device="cuda"
dtype=torch.float32

n = 100; m = 10; L=4
x = torch.linspace(0,L,n, device=device, dtype=dtype)
phi = torch.zeros((n,m), device=device, dtype=dtype)
for i in range(m):
    phi[:, i] = x**i

lam = 0.1
learning_rate = 0.000001
num_test = 100
for jj in range(num_test):
    f = x**2 + 0.2*torch.rand(n, device=device, dtype=dtype)

    w_lasso = torch.zeros(m, device=device, dtype=dtype, requires_grad=True)
    w_ridge = torch.zeros(m, device=device, dtype=dtype, requires_grad=True)
    
    optimizer_lasso = torch.optim.SGD([w_lasso], lr= learning_rate)
    optimizer_ridge = torch.optim.SGD([w_ridge], lr= learning_rate)
    criterio_mse = torch.nn.MSELoss()

    for step in range(100):
        optimizer_lasso.zero_grad()
        optimizer_ridge.zero_grad()

        pred_lasso = phi @ w_lasso
        pred_ridge = phi @ w_ridge

        mse_lasso = criterio_mse(pred_lasso, f)
        mse_ridge = criterio_mse(pred_ridge, f)

        loss_lasso = mse_lasso + lam*torch.norm(w_lasso,p=1)
        loss_ridge = mse_ridge + lam*(torch.norm(w_ridge,p=2)**2)

        loss_lasso.backward()
        loss_ridge.backward()

        optimizer_lasso.step()
        optimizer_ridge.step()
    print(f"Test {jj} | Loss Lasso: {loss_lasso.item():.4f} | Loss Ridge: {loss_ridge.item():.4f}")


x_plot = x.cpu().numpy()
f_plot = f.cpu().numpy()
pred_lasso_plot = pred_lasso.detach().cpu().numpy()
pred_ridge_plot = pred_ridge.detach().cpu().numpy()

plt.figure(figsize=(10, 6))
plt.scatter(x_plot, f_plot, color='black', label='Datos reales (f)', s=10)
plt.plot(x_plot, pred_lasso_plot, color='red', label='Ajuste Lasso (L1)', linewidth=2)
plt.plot(x_plot, pred_ridge_plot, color='blue', label='Ajuste Ridge (L2)', linewidth=2, linestyle='--')
plt.title("Regresión Polinomial: Lasso vs Ridge")
plt.legend()
plt.show()