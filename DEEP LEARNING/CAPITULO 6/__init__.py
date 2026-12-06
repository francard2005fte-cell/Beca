import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import numpy as np
import os
import time

## Establezco device
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Utilizando el dispositivo: {device}")
dtype = torch.float32

## Tamañoz iniciales
PIXELES = 100
n_test = 4000
tamano_test = PIXELES * PIXELES * PIXELES
BATCH_SIZE = 32      # Tamaño del lote de datos
LEARNING_RATE = 0.0005  # Un LR inicial conservador para evitar el estancamiento (0.51)
EPOCHS = 150        # Cuántas veces va a revisar todo el dataset
MID_DIM = 64           # Dimensión de la capa oculta

# Datos de entrada
datos_micro = np.fromfile("Data/Esferas_train.bin", dtype=np.uint8)
Data = datos_micro.reshape((n_test, tamano_test))

datos_Fracciones = torch.tensor(np.loadtxt(os.path.join("DATA",'Fracciones_train.csv'), delimiter=','), dtype=dtype)

x_data = torch.tensor(Data[:,:], dtype=dtype)
y_data = torch.tensor(datos_Fracciones, dtype=dtype )

# Creo Dataloaders dividiendo en batchs
dataset = TensorDataset(x_data, y_data)
train_loader = DataLoader(dataset, batch_size=BATCH_SIZE, shuffle=True)

class RedEsferas(nn.Module):
    def __init__(self, input_dim, mid_dim, output_dim):
        super(RedEsferas, self).__init__()

        # Capa 1
        self.capa_lineal1 = nn.Linear(input_dim, mid_dim)
        # Funcion de activacion
        self.relu = nn.ReLU()

        self.dropout = nn.Dropout(p=0.5)
        # Capa 2
        self.capa_lineal2 = nn.Linear(mid_dim, output_dim)
        # self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        # Flujo hacia delante
        out = self.capa_lineal1(x)
        out = self.relu(out)
        out = self.dropout(out)
        out = self.capa_lineal2(out)
        # uot = self.sigmoid(out)
        return out
    
# 6. Inicializar dimensiones dinámicamente basados en tus tensores
INPUT_DIM = x_data.shape[1] 
# Si y_data es un vector unidimensional, la salida es 1. Si es matriz, tomamos sus columnas.
OUTPUT_DIM = y_data.shape[1] if len(y_data.shape) > 1 else 1

# Instanciar modelo y pasar a GPU si aplica
model = RedEsferas(INPUT_DIM, MID_DIM, OUTPUT_DIM).to(device)

# 7. Pérdida y Optimización
criterion = nn.MSELoss() 
optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE, weight_decay=1e-5)
# El Scheduler reduce el LR a la mitad si la pérdida de entrenamiento se estanca por 5 épocas
# Sacamos 'verbose=True' para que sea compatible con tu versión de PyTorch
scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=5)


# ==========================================
#  BUCLE DE ENTRENAMIENTO (Training Loop)
# ==========================================

model.train()

t_inicio_total = time.time()
print("\nIniciando el entrenamiento...")

for epoch in range(EPOCHS):
    total_loss = 0.0

    for batch_x, batch_y in train_loader:

        # Pasamos el lote actual al dispositivo activo (VRAM de GPU de forma eficiente)
        batch_x = batch_x.to(device)
        batch_y = batch_y.to(device)

        pred = model(batch_x)

        # Ajuste por si las dimensiones de y_data quedan desalineadas (ej: [16] vs [16, 1])
        if OUTPUT_DIM == 1:
            pred = pred.squeeze()
        
        # loss
        loss = criterion(pred, batch_y)

        # optimizer
        optimizer.zero_grad()
        loss.backward()

        # step
        optimizer.step()

        # Acumular pérdida para el reporte
        total_loss += loss.item() * batch_x.size(0)

    loss_promedio = total_loss / len(train_loader.dataset)
    print(f"Époch [{epoch+1}/{EPOCHS}] - Pérdida Promedio (MSE): {loss_promedio:.6f}")

    scheduler.step(loss_promedio)

print("\n¡Entrenamiento finalizado!")

final_time = time.time()
print(f"Tiempo total: {final_time-t_inicio_total}")
# Definís la ruta donde querés guardarlo
ruta_guardado = "DATA/red_esferas_pesos.pth"

# Guardás el diccionario de estados (pesos)
torch.save(model.state_dict(), ruta_guardado)
print(f"Modelo guardado exitosamente en: {ruta_guardado}")
          
