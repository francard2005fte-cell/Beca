import torch.nn as nn

class NNLinear(nn.Module):
    def __init__(self, input_dim, mid_dim, output_dim):
        super(NNLinear, self).__init__()

        self.capa_lineal = nn.Linear(input_dim, output_dim)
        # self.relu = nn.ReLU()
        # self.capa_lineal2 = nn.Linear(mid_dim, output_dim)

    def forward(self, x):
        out = self.capa_lineal(x)
        # out = self.relu(out)
        # out = self.capa_lineal2(out)
        return out