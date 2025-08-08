from model import ProgramSynthesizer
import torch

def train(dataset):
    model = ProgramSynthesizer()
    loss_fn = torch.nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters())

    for epoch in range(10):
        for data, target in dataset:
            optimizer.zero_grad()
            output = model(data)
            loss = loss_fn(output.view(-1, 100), target.view(-1))
            loss.backward()
            optimizer.step()
