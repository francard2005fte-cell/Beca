

import numpy as np
import pandas as pd
from numpy.typing import NDArray
import torch


def chamisModel(
        E1f: torch.Tensor, 
        E2f: torch.Tensor, 
        G12f: torch.Tensor,
        nu12f: torch.Tensor,
        nu23f: torch.Tensor,
        Em: torch.Tensor,
        num: torch.Tensor,
        Vf: torch.Tensor
    ) -> pd.DataFrame:
    
    """
    Computes the macro elastic moduli using the Chamis Model (microstructural voids are neglected, V_v = 0).
    Equations taken from Vignoli, L. L., Savi, M. A., Pacheco, P. M., & Kalamkarov, A. L. (2019).
    Comparative analysis of micromechanical models for the elastic composite laminae. Composites Part B: Engineering, 174, 106961

    Args:
        E1f (NDArray): Young's modulus of the fiber in the longitudinal direction.
        E2f (NDArray): Young's modulus of the fiber in the transverse direction.
        G12f (NDArray): Shear modulus of the fiber in the axial-transverse direction.
        nu12f (NDArray): Poisson's ratio of the fiber.
        nu23f (NDArray): Poisson's ratio of the fiber.
        Em (NDArray): Young's modulus of the matrix.
        num (NDArray): Poisson's ratio of the matrix.
        Vf (NDArray): Fiber volume fraction .

    Returns:
        DataFrame[NDArray, ]:
            - 'E1': Macro Longitudinal Young's modulus.
            - 'E2': Macro Tranverse Young's modulus.
            - 'E3': Macro Tranverse Young's modulus.
            - 'G12': Macro Shear modulus in the axial-transverse direction.
            - 'G13': Macro Shear modulus in the axial-transverse direction.
            - 'G23': Macro Shear modulus in the transverse direction.
            - 'nu12': Macro Poisson's ratio of the fiber.
            - 'nu13': Macro Poisson's ratio of the fiber.
            - 'nu23': Macro Poisson's ratio of the fiber.
    """
    # Ensure valid volume fractions
    if np.any((Vf < 0) | (Vf > 1)):
        raise ValueError("Fiber volume fraction (Vf) must be between 0 and 1.")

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

    


    # Create a DataFrame
    df = pd.DataFrame({
                'E1_e': E1_e.cpu().numpy().flatten(),
                'E2_e': E2_e.cpu().numpy().flatten(),
                'E3_e': E3_e.cpu().numpy().flatten(),
                'G12_e': G12_e.cpu().numpy().flatten(),
                'G13_e': G13_e.cpu().numpy().flatten(),
                'G23_e': G23_e.cpu().numpy().flatten(),
                'nu12_e': nu12_e.cpu().numpy().flatten(),
                'nu13_e': nu13_e.cpu().numpy().flatten(),
                'nu23_e': nu23_e.cpu().numpy().flatten()
                })

    return df