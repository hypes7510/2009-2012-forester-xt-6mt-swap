#!/bin/bash
# Keeps the laptop connected to the car deck (Kenwood DMX110BT) whenever it is in range,
# and makes it the default speaker. Runs as a user service: systemctl --user status car-deck-bt
MAC=00:58:75:8C:43:1A
while true; do
  if ! bluetoothctl info $MAC 2>/dev/null | grep -q 'Connected: yes'; then
    bluetoothctl power on >/dev/null 2>&1
    if timeout 12 bluetoothctl connect $MAC 2>&1 | grep -q 'Connection successful'; then
      echo "$(date +%T) connected to deck"
      sleep 3
      S=$(wpctl status | grep -i 'DMX' | grep -oE '[0-9]+\.' | head -1 | tr -d .)
      [ -n "$S" ] && wpctl set-default "$S" && echo "$(date +%T) deck is default output"
    fi
    sleep 15
  else
    sleep 20
  fi
done
