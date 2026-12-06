import torch
# import torchvision
from torch.utils.data import DataLoader, TensorDataset
import torch.nn as nn
import numpy as np
# import math
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
# from dataset import NumbDataset
from model import NumberClassificator
import matplotlib.pyplot as plt

## Establezco device -----------------------------------------------------------
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Utilizando el dispositivo: {device}")
dtype = torch.float32
## ----------------------------------------------------------------------------
## DATASETS
digits = load_digits()

X = torch.tensor(digits.data, dtype=torch.float32)      # (1797, 64)
y = torch.tensor(digits.target, dtype=torch.long)    # etiquetas 0-9


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

train_dataset = TensorDataset(X_train, y_train)
test_dataset = TensorDataset(X_test, y_test)

train_loader = DataLoader(
    train_dataset,
    batch_size=32,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=32,
    shuffle=False
)

## ------------------------------------------------------------------------------------
## TRAINING MODEL
INPUT_DIM = X.shape[1]
MID_DIM = 5
OUTPUT_DIM = 10
EPOCHS = 1000
BATCH_SIZE=3


# Model initialization
model = NumberClassificator(INPUT_DIM, MID_DIM, OUTPUT_DIM).to(device)
model.train()

## optimizer and loss
LEARNING_RATE = 0.01
optimizer = torch.optim.SGD(model.parameters(), lr = LEARNING_RATE)

Criterion = nn.CrossEntropyLoss()

for epoch in range(EPOCHS):
    total_loss = 0.0
    for batch_x, batch_y in train_loader:
        batch_x = batch_x.to(device)
        batch_y = batch_y.to(device)

        #Forward
        Prediction = model(batch_x)
        # print(Prediction.shape)
        # print(batch_y.shape)
        loss = Criterion(Prediction, batch_y)

        # Optimizer and loss
        optimizer.zero_grad()
        loss.backward()

        optimizer.step()

        # Acumular pérdida para el reporte
        total_loss += loss.item() * batch_x.size(0)
        if loss <1.e+4:
            break

    if epoch % 15 == 0:
        print(f"epoch {epoch+1}: loss = {total_loss}")

print("\n¡Entrenamiento finalizado!")

torch.save(model.state_dict(), "Model.pth")
print(f"Modelo guardado exitosamente")



with torch.no_grad():
    pred = model(X_test.to(device))

    # pred = torch.round(pred)
    # plt.plot(pred, o)
    pred_class = torch.argmax(pred, dim=1)
    accuracy = (pred_class.cpu() == y_test).float().mean()

    print(f"Accuracy: {accuracy.item()*100:.2f}%")

    for i in range(10):
        print(
            f"Real: {y_test[i].item()} | "
            f"Predicho: {pred_class[i].cpu().item()}"
        )