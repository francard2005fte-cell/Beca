import torch
import numpy as np
import matplotlib.pyplot as plt
fig1 = plt.figure()
ax1 = fig1.add_subplot(121)
#4
x = torch.linspace(0,10,100)
x.requires_grad_()

y = torch.sin(x)
ax1.plot(x.detach().numpy(),y.detach().numpy(),"r")

y.sum().backward()

ax1.plot(x.detach().numpy(),x.grad.detach().numpy(),"g")

# 5
ax2 = fig1.add_subplot(122)
y2 = (torch.log(x*x)*torch.sin(x))+ x**(-1)
ax2.plot(x.detach().numpy(),y2.detach().numpy(),"r")

x.grad.zero_()
y2.sum().backward()

ax2.plot(x.detach().numpy(),x.grad.detach().numpy(),"g")



plt.savefig("exercises.pdf")