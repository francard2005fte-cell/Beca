import torch
import numpy as np

# TENSOR: array also can run on GPU
data = [[1,2],[3,4]]
x_data = torch.tensor(data)

# from Numpy: transfor arrays from numpy to Tensor
np_array = np.array(data)
x_np = torch.from_numpy(np_array)

# copy from another tensors (shape, datatype)
x_ones = torch.ones_like(x_data) # retains the properties of (x_data)
x_rand = torch.rand_line(x_data, dtype=torch.float) # overrides the datatype of x_data

shape = (2,3)
rand_tensor = torch.rand(shape)
ones_tensor = torch.ones(shape)
zeros_tensor = torch.zeros(shape)

# you can know shape, datatype and device on wich they are stored
tensor = torch.rand(3,4)
print(f"shape: {tensor.shape}") 
print(f"datatype: {tensor.datatype}")
print(f"device: {tensor.device}")  

# Move tensor to te current accelerator if avaible 
if torch.accelerator.is_available():
    rensor = tensor.to(torch.accelerator.current_accelerator())