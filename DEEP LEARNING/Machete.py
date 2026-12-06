import torch
import numpy as np
from d2l import torch as d2l
from matplotlib_inline import backend_inline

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

# MULTIPLICATOR 
A = torch.arange(6, dtype=torch.float).reshape(2,3)
B = A.clone()

#Punto
Producto_Punto =  A * B

# Cruz
Producto_Cruz = torch.mm(A, B); A@B

# Visualition

from d2l import torch as d2l
from matplotlib_inline import backend_inline

# Matplotlib
def use_svg_display():
    """Determina el formato de imagen"""
    backend_inline.set_matplotlib_formats('svg')

def set_figsize():
    """Tamaño grafico"""
    use_svg_display()
    d2l.plt.rcParams["figure.figure"] = figsize

def set_axes(axes, xlabel, ylabel, xlim, ylim, xscale, yscale, legend):
"""Set the axes for matplotlib."""
axes.set_xlabel(xlabel), axes.set_ylabel(ylabel)
axes.set_xscale(xscale), axes.set_yscale(yscale)
axes.set_xlim(xlim),     axes.set_ylim(ylim)
if legend:
    axes.legend(legend)
axes.grid()