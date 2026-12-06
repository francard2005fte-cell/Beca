import torch
import torchvision
from torch.utils.data import DataLoader, Dataset
import numpy as np
import math
from sklearn.datasets import load_digits

class NumbDataset(Dataset):
    def __init__(self, X, y):
        # Data loading
        self.X = X
        self.y = y

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]
    
    def __len__(self):
        return len(self.X)