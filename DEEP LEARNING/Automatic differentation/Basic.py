import torch

x = torch.arange(4.0)

# No existe derivada asi que devuelve none
x.requires_grad_(True)
print(x.grad)

# existe derivada asi que devuelve el gradiente de la primer derivada
y = 2 * torch.dot(x,x)
y.backward()
print(x.grad)

# existe derivada asi que devuelve el gradiente de la segunda derivada
x.grad.zero_()
y = x.sum()
y.backward()
print(x.grad)
