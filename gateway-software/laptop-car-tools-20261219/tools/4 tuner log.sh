#!/bin/bash
# the tuner (the tuner) tuner datalog: ECU-only logging with his 17-parameter profile.
# Sets RomRaider's profile to ~/car/profiles/tuner_17param.xml, then starts the logger.
# Key ON before starting. Click "Start file log" (or ask Claude) to record.
S="$HOME/.RomRaider/settings.xml"
sed -i 's|profile path="[^"]*"|profile path="'"$HOME"'/car/profiles/tuner_17param.xml"|' "$S"
exec "$HOME/car/tools/romraider.sh" -logger --mode=ecu
