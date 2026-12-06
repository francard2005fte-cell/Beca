import torch

x = torch.arange(4.0)
x.requires_grad_()

y = x * x
# Fuerza a tomar y como una constante o una funcion no dependiente de x
u = y.detach()
z = u * x
z1 = x * x * x

z.sum().backward()
print("x**2: ",x.grad)

x.grad.zero_()
y.sum().backward()
print("2x: ",x.grad)

x.grad.zero_()
z1.sum().backward()
print("3x**2: ",x.grad)