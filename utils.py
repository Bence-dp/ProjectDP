import torch.distributed as dist
import os
import csv

def setup_distributed(device_type):
    #Initialise le groupe de processus distribués
    if device_type == 'gpu':
        backend = 'nccl'
    else:
        backend = 'gloo'
    
    # Initialize process group using environment variables set by torchrun
    dist.init_process_group(backend=backend, init_method='env://')

def cleanup_distributed():
    #Détruit le groupe de processus
    dist.destroy_process_group()

def save_results(csv_file, args, world_size, loading_time, comp_time, comm_time, comp_comm_time):
    #auvegarde les résultats dans un fichier CSV.
    file_exists = os.path.isfile(csv_file)

    with open(csv_file, 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow([
                'model', 'device_type', 'num_devices', 'batch_size',
                'loading_time', 'comp_time', 'comm_time', 'comp_comm_time'
            ])
        writer.writerow([
            args.model, args.device_type, world_size, args.batch_size,
            loading_time, comp_time, comm_time, comp_comm_time
        ])

    print(f"Results saved to {csv_file}")
    print(f"Loading Time: {loading_time:.4f}s")
    print(f"Computation Time: {comp_time:.4f}s")
    print(f"Communication Time: {comm_time:.4f}s")
    print(f"Comp+Comm Time: {comp_comm_time:.4f}s")
