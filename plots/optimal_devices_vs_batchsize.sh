# Pour générer le fichier optimal_devices_vs_batchsize.csv automatiquement (bash/awk)
gawk -F, '$2=="gpu" && $1=="resnet18" {throughput=($4*$3)/$8; key=$4; if (!(key in max) || throughput>max[key]) {max[key]=throughput; opt[key]=$3}} END {for (k in max) print k "," opt[k]}' results/benchmark_results.csv | sort -n > results/optimal_devices_vs_batchsize.csv
