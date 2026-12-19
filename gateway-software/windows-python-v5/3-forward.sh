#!/bin/sh
# FORWARD: switch on STOCK when you start, flip to LAPTOP when it says so. Engine OFF.
cd "$(dirname "$0")"
sudo python3 gateway.py forward
