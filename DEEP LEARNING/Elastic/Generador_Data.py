import numpy as np
import torch.nn as nn
import torch
import pandas as pd
from chamis import chamisModel

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Device = {device}")

with torch.no_grad():
    N_train = 10000
    Vf = torch.rand(N_train, device=device)

    # Propiedades fibra de carbono
    E1f = torch.full((N_train,), 230.0, device=device) + 10 * torch.rand((N_train,), device=device)
    E2f = torch.full((N_train,), 20.0, device=device) + 1 * torch.rand((N_train,), device=device)
    G12f = torch.full((N_train,), 28.0, device=device) + 1 * torch.rand((N_train,), device=device)
    nu12f = torch.full((N_train,), 0.25, device=device)
    nu23f = torch.full((N_train,), 0.40, device=device)

    # Propuedades Resina epoxi (matriz)
    Em = torch.full((N_train,), 3.50, device=device) + 0.05 * torch.rand((N_train,), device=device)
    num = torch.full((N_train,), 0.35, device=device)

    # Shear modulus of the matrix
    Gm = Em/(2.0*(1.0+num))

    G23f = E2f/(2.0*(1.0+nu23f))

    sqrt_Vf = torch.sqrt(Vf)
    # Moduli
    E1_e = E1f*Vf + (1.0-Vf)*Em
    E2_e = Em/(1.0-sqrt_Vf*(1.0-Em/E2f))
    E3_e = E2_e
    G12_e = Gm/(1.0-sqrt_Vf*(1.0-Gm/G12f))
    G13_e = G12_e

    nu12_e = num+Vf*(nu12f-num)
    G23_e = Gm/(1.0-sqrt_Vf*(1.0-Gm/G23f))
    nu13_e = nu12_e
    nu23_e = E2_e/G23_e/2.0 -1.0


    dataset_dict = {
        # Entradas (Inputs fijos en este caso, pero varían por fila en el tensor)
        'E1f': E1f.cpu().numpy(),
        'E2f': E2f.cpu().numpy(),
        'G12f': G12f.cpu().numpy(),
        'nu12f': nu12f.cpu().numpy(),
        'nu23f': nu23f.cpu().numpy(),
        'Em': Em.cpu().numpy(),
        'num': num.cpu().numpy(),
        'Vf': Vf.cpu().numpy(),
        
        # Salidas calculadas (Outputs)
        # 'Vf': Vf.cpu().numpy(),
        'E1_e': E1_e.cpu().numpy(),
        'E2_e': E2_e.cpu().numpy(),
        'E3_e': E3_e.cpu().numpy(),
        'G12_e': G12_e.cpu().numpy(),
        'G13_e': G13_e.cpu().numpy(),
        'G23_e': G23_e.cpu().numpy(),
        'nu12_e': nu12_e.cpu().numpy(),
        'nu13_e': nu13_e.cpu().numpy(),
        'nu23_e': nu23_e.cpu().numpy()
    }

    df = pd.DataFrame(dataset_dict)

    # Guardar en un archivo CSV listo para usar en redes neuronales u otros modelos
    df.to_csv("DATA/dataset_chamis_1000.csv", index=False)
    print("¡Dataset guardado con éxito como 'dataset_chamis_1000.csv'!")

    # Mostrar las primeras 5 filas para comprobar
    print(df.head())
