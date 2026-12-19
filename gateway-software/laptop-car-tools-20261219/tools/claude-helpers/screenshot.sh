#!/bin/bash
# Full-screen screenshot on Wayland via the desktop portal (non-interactive).
# Saves to ~/Pictures/Screenshot*.png and prints the newest path.
before=$(ls -t ~/Pictures/Screenshot*.png 2>/dev/null | head -1; stat -c %Y "$(ls -t ~/Pictures/Screenshot*.png 2>/dev/null | head -1)" 2>/dev/null)
gdbus call --session --dest org.freedesktop.portal.Desktop \
  --object-path /org/freedesktop/portal/desktop \
  --method org.freedesktop.portal.Screenshot.Screenshot '' '{"interactive": <false>}' >/dev/null
for i in $(seq 1 20); do
  sleep 0.5
  now=$(ls -t ~/Pictures/Screenshot*.png 2>/dev/null | head -1; stat -c %Y "$(ls -t ~/Pictures/Screenshot*.png 2>/dev/null | head -1)" 2>/dev/null)
  [ "$now" != "$before" ] && break
done
ls -t ~/Pictures/Screenshot*.png | head -1
