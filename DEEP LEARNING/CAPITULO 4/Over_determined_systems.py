import matplotlib.pyplot as plt
import torch
import numpy as np

device = "cuda"
dtype = torch.float32

n = 500; m = 100
A = torch.rand((n,m), device=device, dtype=dtype) # Model Terms
b = torch.rand(n, device=device, dtype=dtype)  # Outcomes

xdag = torch.linalg.pinv(A) @ b  # Pseudo-inverse @ b

lams = torch.tensor([0,0.1,0.5], dtype=dtype)  # Penalization

xs = []
for lam in lams:
    # Parametro a optimizar
    x = torch.nn.Parameter(xdag.clone())

    optimizer = torch.optim.Adam([x], lr=0.01)


    for step in range(1000):
        optimizer.zero_grad()

        loss = torch.norm(A@x-b, p=2) + lam*torch.norm(x,p=1)

        loss.backward()

        optimizer.step()

        # if step % 500 == 0:
            # print(step, loss.item())

    # print(f"x optimizado = {x.detach()}")
    xs.append(x.detach().cpu().numpy())

X = np.vstack(xs)


# La figura muestra como con Lasso se mantienen los valores principales y se elimina el ruido
plt.figure(figsize=(12,3))

plt.imshow(
    X,
    aspect='auto',
    cmap='gray'
)

plt.colorbar(label='Intensidad')
plt.yticks(range(len(lams)), [f"λ={lam}" for lam in lams])
plt.xlabel("Coeficiente")
plt.ylabel("Regularización")

plt.savefig("Lasso.pdf")



