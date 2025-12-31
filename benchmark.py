import argparse
import torch
import torch.distributed as dist
import os
import time
import torch.nn as nn
import torch.optim as optim
from models import get_model
from dataset import get_dataloader, download_dataset
from utils import setup_distributed, cleanup_distributed, save_results

def run_benchmark(args):
    setup_distributed(args.device_type)
    
    rank = dist.get_rank()
    world_size = dist.get_world_size()
    local_rank = int(os.environ.get("LOCAL_RANK", 0))

    # Download dataset rank 0 only
    if rank == 0:
        download_dataset()
    
    # Wait for rank 0 to finish downloading
    dist.barrier()

    # Measure Loading Time 
    start_load = time.time()
    
    # Dataset Dataloader
    loader, num_classes = get_dataloader(args.batch_size, rank, world_size)
    
    # Model
    if args.device_type == 'gpu':
        device = torch.device(f"cuda:{local_rank}")
        torch.cuda.set_device(device)
    else:
        device = torch.device("cpu")
        
    model = get_model(args.model, num_classes, device)
    
    if args.device_type == 'gpu':
        model = nn.parallel.DistributedDataParallel(model, device_ids=[local_rank], output_device=local_rank)
    else:
        model = nn.parallel.DistributedDataParallel(model)
        
    end_load = time.time()
    loading_time = end_load - start_load
    
    # Measure Computation & Communication Time Separately
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.SGD(model.parameters(), lr=0.01)

    model.train()

    # Synchronization before starting timer
    if args.device_type == 'gpu':
        torch.cuda.synchronize(device)

    # Mesure computation time (forward + backward)
    steps_to_run = 1
    steps = 0
    comp_time = 0.0
    comm_time = 0.0

    for inputs, labels in loader:
        inputs, labels = inputs.to(device), labels.to(device)

        optimizer.zero_grad()
        start_comp = time.time()
        outputs = model.module(inputs) if isinstance(model, nn.parallel.DistributedDataParallel) else model(inputs)
        loss = criterion(outputs, labels)
        loss.backward()
        end_comp = time.time()
        comp_time += end_comp - start_comp

        # Mesure communication time (synchronisation gradients)
        start_comm = time.time()
        optimizer.step()
        if args.device_type == 'gpu':
            torch.cuda.synchronize(device)
        dist.barrier()  # Synchronisation explicite
        end_comm = time.time()
        comm_time += end_comm - start_comm

        steps += 1
        if steps >= steps_to_run:
            break

    comp_comm_time = comp_time + comm_time

    cleanup_distributed()

    if rank == 0:
        save_results('results/benchmark_results.csv', args, world_size, loading_time, comp_time, comm_time, comp_comm_time)

def main():
    parser = argparse.ArgumentParser(description='Benchmark PyTorch Models')
    parser.add_argument('--model', type=str, required=True, help='Model name (e.g., resnet18)')
    parser.add_argument('--device_type', type=str, choices=['cpu', 'gpu'], required=True, help='Device type')
    parser.add_argument('--batch_size', type=int, required=True, help='Batch size per device')
    # num_devices is removed because it's handled by torchrun
    args = parser.parse_args()
    
    run_benchmark(args)

if __name__ == "__main__":
    main()
