import torch
import torch.nn as nn
import numpy as np
import os
import scipy
from __init__ import NNLinear

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Utilizando el dispositivo: {device}")
dtype = torch.float32

dog_wave_mat = scipy.io.loadmat(os.path.join("DATA", "dogData_w.mat"))
# print(dog_wave_mat.keys())
cat_wave_mat = scipy.io.loadmat(os.path.join("DATA", "catData_w.mat"))
# print(cat_wave_mat.keys())

dog_wave = dog_wave_mat["dog_wave"]
cat_wave = cat_wave_mat["cat_wave"]

test = np.concatenate(
    (dog_wave[:, 60:80], cat_wave[:, 60:80]),
    axis=1
)


INPUT_DIM = test.shape[0]
OUTPUT_DIM = 1
MID_DIM = 64

X_test = torch.tensor(test.T, dtype=torch.float32).to(device)

model = NNLinear(INPUT_DIM, MID_DIM, OUTPUT_DIM).to(device)
model.load_state_dict(torch.load("DATA/model_weights.pth"))

with torch.no_grad():
    pred = model(X_test)

clase = torch.sign(pred)
print(clase)