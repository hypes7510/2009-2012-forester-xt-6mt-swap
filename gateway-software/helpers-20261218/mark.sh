#!/bin/bash
# Timestamped note into today's drive notes:  mark.sh "owner: felt the pause"
N=~/car/logs/drive-$(date +%Y%m%d)-notes.txt
echo "$(date +%T) $*" >> "$N"; echo "$(date +%T) -> $N"
