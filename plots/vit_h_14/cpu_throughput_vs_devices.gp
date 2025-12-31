set terminal pdfcairo enhanced color font "Arial,10" size 8,6
set output 'plots/vit_h_14/cpu_throughput_vs_devices.pdf'
set datafile separator ","
set style line 1 lc rgb '#009e73' lt 1 lw 2 pt 7 ps 1.5   # Green
set grid
set title "CPU: Throughput vs Number of Devices (ViT-H-14)"
set xlabel "Number of Devices"
set ylabel "Throughput (images/s)"
set key top left
plot \
    "< awk -F, '$2==\"cpu\" && $1==\"vit_h_14\" {print}' results/benchmark_results.csv" using 3:(($4*$3)/$8) title 'Throughput' with linespoints ls 1
