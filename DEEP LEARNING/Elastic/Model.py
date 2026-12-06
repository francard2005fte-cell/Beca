import torch.nn as nn

class PropertiesPredict(nn.Module):
    def __init__(self, input_dim, mid_dim, output_dim):
        super(PropertiesPredict, self).__init__()
        ## Defino capas de la red
        self.LinR1 = nn.Linear(input_dim, mid_dim)
        self.relu1 = nn.ReLU()
        # self.sgm = nn.Sigmoid()
        self.LinR2 = nn.Linear(mid_dim, output_dim)

    def forward(self, x):
        ## Ejecuto las capas
        out = self.LinR1(x)
        out = self.relu1(out)
        # out = self.sgm(out)
        out = self.LinR2(out)
        return out