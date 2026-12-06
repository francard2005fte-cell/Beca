import torch
import torch.nn as nn
dtype = torch.float32

X = torch.tensor([[1], [2], [3], [4]], dtype=dtype)
Y = torch.tensor([[2], [4], [6], [8]], dtype=dtype)
n_samples, n_features = X.shape
input_size = n_features
output_size = n_features

X_test = torch.tensor([5], dtype=dtype)
model = nn.Linear(input_size, output_size)
print(f"Prediction before trainin: {model(X_test).item():.3f}")

loss = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr = 0.01)

for epoch in range(1000):
    y_pred = model(X)

    l = loss(Y, y_pred)

    l.backward()

    optimizer.step()
   
    optimizer.zero_grad()

    if epoch %10 == 0:
        [w, b] = model.parameters()
        print(f"epoch {epoch+1}: w {w[0][0].item():.3f}, loss {l:.8f}")
