import torch.nn as nn
from torchvision import models


def get_model(model_name, num_classes, device):
    model_zoo = {
        "resnet18": models.resnet18,
        "resnet50": models.resnet50,
        "vit_b_16": models.vit_b_16,
        "vit_h_14": models.vit_h_14
    }

    if model_name not in model_zoo:
        raise ValueError("Model not supported")

    model = model_zoo[model_name](weights=None)

    if "resnet" in model_name:
        model.fc = nn.Linear(model.fc.in_features, num_classes)
    else:  
        model.heads.head = nn.Linear(
            model.heads.head.in_features,
            num_classes
        )

    return model.to(device)
