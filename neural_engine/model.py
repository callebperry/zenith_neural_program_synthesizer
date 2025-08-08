import torch
import torch.nn as nn

class ProgramSynthesizer(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.LSTM(input_size=256, hidden_size=512, batch_first=True)
        self.decoder = nn.LSTM(input_size=512, hidden_size=256, batch_first=True)
        self.linear = nn.Linear(256, 100)

    def forward(self, x):
        encoded, _ = self.encoder(x)
        decoded, _ = self.decoder(encoded)
        return self.linear(decoded)
