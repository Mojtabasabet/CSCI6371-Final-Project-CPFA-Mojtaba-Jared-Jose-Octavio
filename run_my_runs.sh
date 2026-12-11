#!/bin/bash
# Runs several CPFA GA training runs one after another, with the group's settings.
# Usage:   ./run_my_runs.sh <distribution> <number_of_runs>
# Example: ./run_my_runs.sh clustered 3
# <distribution> is random, powerlaw or clustered.
# Each run is saved in its own folder inside gapy_saves/. The log of each run is run_<distribution>_<n>.txt

DIST=$1
N=$2
if [ -z "$DIST" ] || [ -z "$N" ]; then
  echo "Usage: ./run_my_runs.sh <random|powerlaw|clustered> <number_of_runs>"
  exit 1
fi
if [ ! -f "experiments/CPFA_${DIST}_10by10.xml" ]; then
  echo "Missing experiments/CPFA_${DIST}_10by10.xml. Copy the 3 XML files into the experiments folder first."
  exit 1
fi
mkdir -p results

for i in $(seq 1 "$N"); do
  echo "Starting $DIST run $i of $N at $(date)"
  python3 ga.py -f "CPFA_${DIST}_10by10.xml" -g 50 -p 20 -k 5 > "run_${DIST}_${i}.txt" 2>&1
  echo "Finished $DIST run $i of $N at $(date)"
done
echo "All $N $DIST runs finished."
