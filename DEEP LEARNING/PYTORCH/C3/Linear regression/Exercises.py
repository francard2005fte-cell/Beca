import torch
import matplotlib.pyplot as plt

#1.1
x = torch.tensor([1.0, 2.0, 3.0, 4.0, 10.0])
b = torch.rand(1, requires_grad=True)

optimizer = torch.optim.SGD([b], lr = 0.1)

for step in range(100):
    loss = torch.sum((x - b)**2)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

print("b optimizado por SGD:", b.item())
print("b analítico (promedio):", torch.mean(x).item())