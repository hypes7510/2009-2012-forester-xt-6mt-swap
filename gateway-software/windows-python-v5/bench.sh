#!/bin/sh
# BENCH ONLY: the two adapters wired to each other, both terminators ON, NOT on the car
[ -n "$1" ] || { echo 'usage: ./bench.sh <capture.log>'; exit 1; }
CAP="$(realpath "$1")"
cd "$(dirname "$0")"
sudo python3 gateway.py bench --capture "$CAP" --seconds 600
