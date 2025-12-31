set terminal pdfcairo enhanced color font "Arial,10" size 8,6
set output 'plots/gpu_optimal_devices_vs_batchsize.pdf'
set datafile separator ","
set style line 1 lc rgb '#e69f00' lt 1 lw 2 pt 7 ps 1.5   # Orange
set grid
set title "GPU: Optimal Number of Devices vs Batch Size (ResNet18)"
set xlabel "Batch Size"
set ylabel "Optimal Number of Devices"
set key top left
# This plot expects a preprocessed file 'results/optimal_devices_vs_batchsize.csv' with columns: batch_size,optimal_num_devices
plot 'results/optimal_devices_vs_batchsize.csv' using 1:2 title 'Optimal Devices' with linespoints ls 1
