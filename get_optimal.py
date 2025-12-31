import csv
import sys
import os

def get_optimal_gpu(csv_file):
    data = []
    if not os.path.exists(csv_file):
        return

    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['device_type'] == 'gpu':
                try:
                    bs = int(row['batch_size'])
                    dev = int(row['num_devices'])
                    time = float(row['comp_comm_time'])
                    # Throughput = (Batch Size * Num Devices * 20 steps) / Time
                    throughput = (bs * dev * 20) / time
                    data.append({'bs': bs, 'dev': dev, 'throughput': throughput})
                except ValueError:
                    continue

    if not data:
        return

    # Find optimal devices for each batch size
    best_configs = {}
    for entry in data:
        bs = entry['bs']
        if bs not in best_configs or entry['throughput'] > best_configs[bs]['throughput']:
            best_configs[bs] = entry

    # Sort by batch size and print
    print("batch_size,optimal_gpus")
    for bs in sorted(best_configs.keys()):
        print(f"{bs},{best_configs[bs]['dev']}")

if __name__ == "__main__":
    get_optimal_gpu('benchmark_results.csv')
