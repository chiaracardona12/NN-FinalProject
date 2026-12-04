import numpy as np
import torch
from torch.utils.data import TensorDataset, DataLoader

def create_loaders(batch_size=64):

    # Load prepared data
    data = np.load("prepared_data.npz")

    # Convert training data into tensors
    train_dataset = TensorDataset(
        torch.tensor(data["X_train"], dtype=torch.float32),
        torch.tensor(data["y_train"], dtype=torch.float32)
    )

    # Convert validation data into tensors
    val_dataset = TensorDataset(
        torch.tensor(data["X_val"], dtype=torch.float32),
        torch.tensor(data["y_val"], dtype=torch.float32)
    )

    # Set seed for batch shuffling
    generator = torch.Generator()
    generator.manual_seed(23)

    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        generator=generator
    )

    val_loader = DataLoader(
        val_dataset, batch_size=batch_size, shuffle=False
    )

    return train_loader, val_loader