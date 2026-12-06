import torch

if torch.cuda.is_available(): device = "cuda"
else:
    print(f"Device CPU")
    device = "cpu"
dtype = torch.float32

#initial points
x = torch.tensor(3, device=device, dtype=dtype, requires_grad=True)
y = torch.tensor(2, device=device, dtype=dtype, requires_grad=True)

# Learning Rate
Learning_rate = 0.3
optimizer = torch.optim.Adam([x,y], lr=Learning_rate)

for step in range(1,11):
    # Funcion a optimizar
    loss = x**2 + 3*y**2

    # Borramos Gradiente del paso anterior
    optimizer.zero_grad()

    # Calculamos derivadas
    loss.backward()

    # Damos el paso
    optimizer.step()
    print(f"Paso {step}: x = {x.item():.4f}, y = {y.item():.4f} | Pérdida = {loss.item():.4f}")