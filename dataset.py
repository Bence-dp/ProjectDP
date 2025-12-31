import torchvision.transforms as transforms
from torchvision.datasets import ImageFolder
from torchvision.datasets.utils import download_url
from torch.utils.data import DataLoader
from torch.utils.data.distributed import DistributedSampler
import os
import tarfile

DATASET_URL = "https://s3.amazonaws.com/fast-ai-imageclas/imagenette2-160.tgz"
DOWNLOAD_ROOT = "./"
DATASET_FOLDER = "imagenette2-160"

def download_dataset():
    #Télécharge et extrait le dataset si nécessaire.
    folder_path = os.path.join(DOWNLOAD_ROOT, DATASET_FOLDER)
    if not os.path.exists(folder_path):
        print("Downloading Imagenette...")
        download_url(DATASET_URL, DOWNLOAD_ROOT)
        print("Extracting...")
        with tarfile.open(os.path.join(DOWNLOAD_ROOT, "imagenette2-160.tgz")) as tar:
            tar.extractall(path=DOWNLOAD_ROOT)
        print("Dataset ready.")

def get_dataloader(batch_size, rank, size):
    dataset_path = os.path.join(DOWNLOAD_ROOT, DATASET_FOLDER, "train")
    
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at {dataset_path}. Please ensure download_dataset() is called.")

    transform = transforms.Compose([
        transforms.Resize((224, 224)),  #for vit_h_14
        transforms.ToTensor(),
    ])

    dataset = ImageFolder(dataset_path, transform=transform)

    sampler = DistributedSampler(
        dataset,
        num_replicas=size,
        rank=rank,
        shuffle=True
    )

    loader = DataLoader(
        dataset,
        batch_size=batch_size,
        sampler=sampler,
        num_workers=4,
        pin_memory=True
    )

    return loader, len(dataset.classes)
