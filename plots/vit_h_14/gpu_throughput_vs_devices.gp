set terminal pdfcairo enhanced color font "Arial,10" size 8,6
set output 'plots/vit_h_14/gpu_throughput_vs_devices.pdf'
set datafile separator ","
set style line 1 lc rgb '#009e73' lt 1 lw 2 pt 7 ps 1.5   # Green
set style line 2 lc rgb '#0060ad' lt 1 lw 2 pt 5 ps 1.5   # Blue
set style line 3 lc rgb '#dd181f' lt 1 lw 2 pt 9 ps 1.5   # Red
set grid
set title "GPU: Throughput vs Number of Devices (ViT-H-14, All Batch Sizes)"
set xlabel "Number of Devices"
set ylabel "Throughput (images/s)"
set key top left
plot \
    "< awk -F, '$2==\"gpu\" && $1==\"vit_h_14\" && $4==16 {print}' results/benchmark_results.csv" using 3:(($4*$3)/$8) title 'Batch size 16' with linespoints ls 2, \
    "< awk -F, '$2==\"gpu\" && $1==\"vit_h_14\" && $4==64 {print}' results/benchmark_results.csv" using 3:(($4*$3)/$8) title 'Batch size 64' with linespoints ls 1, \
    "< awk -F, '$2==\"gpu\" && $1==\"vit_h_14\" && $4==128 {print}' results/benchmark_results.csv" using 3:(($4*$3)/$8) title 'Batch size 128' with linespoints ls 3
