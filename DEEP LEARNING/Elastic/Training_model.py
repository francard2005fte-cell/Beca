import pandas as pd
import torch.nn as nn
import torch
import numpy as np
from torch.utils.data import DataLoader, TensorDataset
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from Model import PropertiesPredict
import matplotlib.pyplot as plt

# Define device
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Device para procesamiento = {device}")
dtype = torch.float32

df = pd.read_csv("DATA/dataset_chamis_1000.csv")

# Seleccion titulos de las variables de entrada y salida
columnas_entradas = ['E1f', 'E2f', 'G12f', 'nu12f', 'nu23f', 'Em', 'num', 'Vf']
columnas_salidas = ['E1_e', 'E2_e', 'E3_e', 'G12_e', 'G13_e', 'G23_e', 'nu12_e', 'nu13_e', 'nu23_e']

X_np = df[columnas_entradas].values
y_np = df[columnas_salidas].values

print(f"X size = {X_np.shape}")
print(f"y size = {y_np.shape}")

# Divididir data de train y de test
X_train_np, X_test_np, y_train_np, y_test_np = train_test_split(
    X_np, y_np, test_size=0.3, random_state=20
)

# Activa funcion para normalizar
scaler_X = StandardScaler()
scaler_y = StandardScaler()

# Ajustar con datos de entrenamiento y transformar ambos conjuntos
X_train_scaled = scaler_X.fit_transform(X_train_np)
X_test_scaled = scaler_X.transform(X_test_np)

y_train_scaled = scaler_y.fit_transform(y_train_np)
y_test_scaled = scaler_y.transform(y_test_np)

# Convertir a tensores de PyTorch
X_train = torch.tensor(X_train_scaled, device=device, dtype=dtype)
X_test = torch.tensor(X_test_scaled, device=device, dtype=dtype)
y_train = torch.tensor(y_train_scaled, device=device, dtype=dtype)
y_test = torch.tensor(y_test_scaled, device=device, dtype=dtype)

# Convertir a datasets
train_dataset = TensorDataset(X_train, y_train)
test_dataset = TensorDataset(X_test, y_test)

# Create dataloader
BATCH_SIZE=200
train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)

# DATOS DE ENTRADA, SALIDA Y NUMERO DE NEURONAS
INPUT_DIM = len(columnas_entradas)
OUTPUT_DIM = len(columnas_salidas)
MID_DIM = 64
print(INPUT_DIM, OUTPUT_DIM)

# DEFINO MODELO
model = PropertiesPredict(INPUT_DIM, MID_DIM, OUTPUT_DIM).to(device)
model.train() # inicio modo entrenamiento


## OPTIMIZER AND LOSS
EPOCHS = 10000
LEARNING_RATE = 0.005
optimizer = torch.optim.Adam(model.parameters(), lr = LEARNING_RATE)
Criterion = nn.MSELoss()

for epoch in range(EPOCHS):
    total_loss = 0.0
    for batch_x, batch_y in train_loader:
        batch_x = batch_x.to(device)
        batch_y = batch_y.to(device)

        pred = model(batch_x)

        loss = Criterion(batch_y, pred)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        # loss estimado
        total_loss += loss.item() * batch_x.size(0)

    # Pérdida promedio del epoch
    epoch_loss = total_loss / len(train_loader.dataset)

    if epoch_loss < 1.e-4:
        print(f"Convergencia alcanzada en la época {epoch+1}. Loss: {epoch_loss:.6f}")
        break

    if (epoch + 1) % 15 == 0:
        print(f"Epoch {epoch+1}/{EPOCHS} -> Loss Promedio: {epoch_loss:.6f}")


print("\n¡Entrenamiento finalizado!")

## GUARDADO DE MODELO
torch.save(model.state_dict(), "Model.pth")
print(f"Modelo guardado exitosamente")


model.eval() ## MODO TEST
with torch.no_grad():
    # prediccion inicial
    pred_test = model(X_test)
    
    mae = torch.mean(torch.abs(pred_test - y_test)).item() # Error absoluto medio
    
    error_relativo = torch.abs(pred_test - y_test) / torch.abs(y_test)

    mape = torch.mean(error_relativo).item()    # Error relativo promedio
    accuracy_aproximado = max(0, (1 - mape) * 100)

    # Normalizacion de data
    pred_normalizada_np = pred_test.cpu().numpy()
    
    pred_real = scaler_y.inverse_transform(pred_normalizada_np)
    y_test_real = scaler_y.inverse_transform(y_test.cpu().numpy())

    print(f"\n--- Métricas en Test ---")
    print(f"MAE (Error Absoluto Medio): {mae:.4f}")
    print(f"Precisión aproximada (basada en MAPE): {accuracy_aproximado:.2f}%")
    print(f"------------------------\n")

    # Mostrar ejemplos
    print("Módulos en escala real: [E1_e E2_e E3_e G12_e G13_e G23_e nu12_e nu13_e nu23_e]")
    for i in range(5):
        print(f"Ejemplo {i+1}:")
        print(f"  Real:     {y_test_real[i].round(2)}")
        print(f"  Predicho: {pred_real[i].round(2)}")




# plt.figure(figsize=(12, 6))
# x_indices = np.arange(len(columnas_salidas))

# plt.scatter(x_indices - 0.1, y_test_real[0], color='blue', label='Real (Target)', marker='o', s=100)
# plt.scatter(x_indices + 0.1, pred_real[0], color='red', label='Predicho (Model)', marker='x', s=100)

# plt.xticks(x_indices, columnas_salidas, rotation=30)
# plt.title('Comparación de Propiedades Reales vs Predichas (Primer Ejemplo del Set de Test)')
# plt.ylabel('Valor en Escala Real')
# plt.legend()
# plt.grid(True, ls="--")
# plt.tight_layout()
# plt.show()