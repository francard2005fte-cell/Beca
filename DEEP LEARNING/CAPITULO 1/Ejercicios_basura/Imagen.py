import matplotlib.pyplot as plt
from matplotlib.image import imread
import torch
import numpy as np
import os

if torch.cuda.is_available():
    device = torch.device("cuda")
    A_np = imread(os.path.join("mai.jpg"))
    A = torch.tensor(A_np, dtype=torch.float32, device=device)

    X = torch.mean(A,-1) # Convert RGB to grayscale
    img = plt.imshow(X.cpu())

    # Selecciona mapa de colores
    img.set_cmap("gray")
    plt.axis("off")
    plt.show()

    U, S, VT = torch.linalg.svd(X)

    S = torch.diag(S)

    for r in (5,20,100):
        Xapprox = U[:,:r] @ S[0:r,:r] @ VT[:r,:]
        img = plt.imshow(Xapprox.cpu())
        img.set_cmap("gray")
        plt.axis("off")
        plt.show()

    # diag_np = torch.diag(S).cpu()
    # plt.semilogy(diag_np)
    # plt.plot(torch.cumsum(torch.diag(S))/torch.sum(torch.diag(S)))

    S_np = S.cpu().numpy()

    plt.figure()
    plt.semilogy(S_np)
    plt.title("Decaimiento S")
    
    plt.figure()
    plt.plot(np.cumsum(S_np) / np.sum(S_np))
    plt.title("Energía Acumulada")
    plt.show()
