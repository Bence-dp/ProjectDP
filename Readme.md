# Distributed Training Benchmark Project

This project benchmarks the performance of various PyTorch models (ResNet, ViT) in a distributed setting (DistributedDataParallel) on both CPU and GPU.

## Prerequisites

### 1. Python Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
# Create a virtual environment
python3 -m venv venv

# Activate the environment
source venv/bin/activate
```

### 2. Dependencies

Install PyTorch and Torchvision.

```bash
pip install torch torchvision
```

## Running the Benchmark

We use `torchrun` (included with PyTorch) to launch the distributed processes.

### Torchrun Arguments

- `--nproc_per_node`: Number of processes to launch.
  - For **GPU**: Set this to the number of GPUs you want to use (e.g., `2` for 2 GPUs).
  - For **CPU**: Set this to the number of processes/cores you want to use (e.g., `4` for 4 CPU processes).

### Script Arguments

- `--model`: Model name to benchmark. Options: `resnet18`, `resnet50`, `vit_b_16`, `vit_h_14`.
- `--device_type`: Device to use. Options: `cpu` or `gpu`.
- `--batch_size`: Batch size per device.

### Examples

#### Run on CPU (2 processes) with ViT-H/14

```bash
torchrun --nproc_per_node=2 benchmark.py --model vit_h_14 --device_type cpu --batch_size 4
```

#### Run on GPU (2 GPUs) with ViT-H/14

```bash
torchrun --nproc_per_node=2 benchmark.py --model vit_h_14 --device_type gpu --batch_size 16
```

#### Run on CPU (2 processes) with ResNet18

```bash
torchrun --nproc_per_node=2 benchmark.py --model resnet18 --device_type cpu --batch_size 32
```

## Output

The script will download the Imagenette dataset automatically on the first run.
Benchmark results (loading time, computation + communication time) are automatically appended to `benchmark_results.csv`.
