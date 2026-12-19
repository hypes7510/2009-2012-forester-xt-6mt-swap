#!/bin/sh
# both adapters listen-only: nothing is sent
cd "$(dirname "$0")"
sudo python3 gateway.py listen
