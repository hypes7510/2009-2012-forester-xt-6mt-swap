#!/bin/bash
# Runs every gateway self-test on the virtual buses. test_cli needs config.json on vcan0/vcan1:
# the real config is saved first and ALWAYS put back (trap), even if a test crashes.
cd "$(dirname "$0")"
cp config.json config.json.real-during-tests
restore() { cp config.json.real-during-tests config.json && rm -f config.json.real-during-tests; echo "config.json restored: $(tr -d '\n ' < config.json)"; }
trap restore EXIT
sudo -n /usr/local/sbin/forester-can vcan
for t in test_gateway.py test_socketcan.py test_reset_race.py test_mirror.py; do
  echo "=== $t"; timeout 300 python3 "$t" 2>&1 | tail -2
done
printf '{\n  "car": "vcan0",\n  "tcm": "vcan1"\n}\n' > config.json
echo "=== test_cli.py"; timeout 300 python3 test_cli.py 2>&1 | tail -2
[ -f test_app.py ] && { echo "=== test_app.py"; timeout 300 python3 test_app.py 2>&1 | tail -2; }
