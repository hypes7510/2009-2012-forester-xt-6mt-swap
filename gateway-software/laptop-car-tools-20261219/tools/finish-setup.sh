#!/bin/bash
# Clears the stuck first run of setup-cables-linux.sh and runs it again cleanly (no pipe).
# Run with:  sudo bash ~/car/tools/finish-setup.sh
LOG=/home/<user>/car/logs/setup-cables.log
echo "Clearing the stuck run..."
pkill -9 -f '^bash /home/<user>/car/tools/setup-cables-linux.sh' 2>/dev/null
for p in $(pgrep -x apt-get); do kill -CONT "$p"; done
sleep 8
for p in $(pgrep -x apt-get); do kill -TERM "$p"; done
sleep 2
dpkg --configure -a
echo "Running the cable setup again (about a minute)..."
bash /home/<user>/car/tools/setup-cables-linux.sh > "$LOG" 2>&1 < /dev/null
RC=$?
tail -6 "$LOG"
echo
if [ $RC -eq 0 ]; then echo "SETUP OK."; else echo "SETUP FAILED (code $RC) - tell Claude."; fi
echo "RESULT=$RC" >> "$LOG"
