import torch
import torch.nn as nn
import numpy as np
import os
import scipy
from __init__ import NNLinear
# Establezco device
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Utilizando el dispositivo: {device}")
dtype = torch.float32

dog_wave_mat = scipy.io.loadmat(os.path.join("DATA", "dogData_w.mat"))
# print(dog_wave_mat.keys())
cat_wave_mat = scipy.io.loadmat(os.path.join("DATA", "catData_w.mat"))
# print(cat_wave_mat.keys())

dog_wave = dog_wave_mat["dog_wave"]
cat_wave = cat_wave_mat["cat_wave"]
# print(dog_wave.shape)
# print(cat_wave.shape)


train = np.concatenate(
    (dog_wave[:, :60], cat_wave[:, :60]),
    axis=1
)


## Los paso a torch
X_train = torch.tensor(train.T, dtype=torch.float32)

label = np.repeat(np.array([1,-1]), 60)
y_train = torch.tensor(label, dtype=torch.float32).reshape(-1,1)

INPUT_DIM = X_train.shape[1]
OUTPUT_DIM = 1
MID_DIM = 64
LEARNING_RATE = 0.01
NEPOCH = 15000
    
model = NNLinear(INPUT_DIM, MID_DIM, OUTPUT_DIM).to(device)

optimizer = torch.optim.Adam(model.parameters(), lr = LEARNING_RATE)

criterion = nn.MSELoss()

model.train()
for epoch in range(NEPOCH):
    X = X_train.to(device)
    y = y_train.to(device)

    prediction = model(X)
    loss = criterion(prediction, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if(loss.item()<1.e-4):
        break

    if epoch % 100 == 0:
        print(f"Epoch {epoch}: {loss.item():.6e}")



with torch.no_grad():
    pred = model(X_train.to(device))
    clase = torch.sign(pred)

aciertos = (clase.cpu() == y_train).sum()
print(f"Aciertos: {aciertos}/{len(y_train)}")

torch.save(model.state_dict(), "DATA/model_weights.pth")