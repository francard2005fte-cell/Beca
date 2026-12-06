import numpy as np
import pandas as pd
import torch
import matplotlib.pyplot as plt


Pixeles = 500
data = np.fromfile("Data/Esferas.bin", dtype=np.uint8)
cubo = data.reshape((Pixeles, Pixeles, Pixeles))

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Usando el dispositivo: {device}")
# with torch.no_grad():
#     if torch.accelerator.is_available():
#         Tensor_micro = torch.from_numpy(cubo).to(device)

#         S1 = (Tensor_micro == 1).float().mean().item()
#         print(S1)

#         Longitudes = np.linspace(0,Pixeles//2, 60)
#         Interiores_x = []
#         Interiores_y = []
#         Interiores_z = []
#         for i in Longitudes:
#             shift = int(i)
#             Tx = torch.roll(Tensor_micro, shifts = shift, dims=(0))
#             Interiores_x.append((Tensor_micro & Tx).float().mean().item())

#             Ty = torch.roll(Tensor_micro, shifts = shift, dims=(1))
#             Interiores_y.append((Tensor_micro & Ty).float().mean().item())

#             Tz = torch.roll(Tensor_micro, shifts = shift, dims=(2))
#             Interiores_z.append((Tensor_micro & Tz).float().mean().item())

            
# plt.plot(Longitudes, Interiores_x, label = "Variacion X")
# plt.plot(Longitudes, Interiores_y, label = "Variacion Y")
# plt.plot(Longitudes, Interiores_z, label = "Variacion Z")

# plt.grid()
# plt.legend()
# # plt.show()
# plt.savefig("S2.pdf")


#S2

with torch.no_grad():
    if torch.accelerator.is_available():
        Tensor_micro = torch.from_numpy(cubo).to(device)

        Longitudes = np.linspace(0,Pixeles//2, 20)
        Theta = (2 * torch.pi * torch.rand(1)).item()
        u = (2 * torch.rand(1) - 1).float().item()
        Interiores_x = []
        Interiores_y = []
        Interiores_z = []
        x_dir = np.sqrt(1 - u*u)* np.cos(Theta)
        y_dir = np.sqrt(1 - u*u)* np.sin(Theta)
        z_dir = u

        for i in Longitudes:
            shift_x = int(x_dir * i)
            shift_y = int(y_dir * i)
            shift_z = int(z_dir * i)
            T_copy = torch.roll(Tensor_micro, shifts = (shift_x,shift_y,shift_z), dims=(0,1,2))
            Interiores_x.append((Tensor_micro & T_copy).float().mean().item())
            
plt.plot(Longitudes, Interiores_x, label = "Variacion X")
plt.plot(Longitudes, Interiores_y, label = "Variacion Y")
plt.plot(Longitudes, Interiores_z, label = "Variacion Z")

plt.grid()
plt.legend()
# plt.show()
plt.savefig("S2.pdf")