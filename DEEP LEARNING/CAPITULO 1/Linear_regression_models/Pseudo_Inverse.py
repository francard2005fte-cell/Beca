import numpy as np
import torch
import matplotlib.pyplot as plt

A = [[1, 1, 1, 1],
     [1, 1, 1, 1]]

kappanew = 1.e-7
U, S, V = torch.linalg.svd(A, full_matrices = False)

r = torch.max()