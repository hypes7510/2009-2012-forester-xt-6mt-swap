#!/bin/bash
# Session A: ECU + TCU logging (Tactrix) + CAN capture (candleLight). Same as the Windows .bat.
# Always use the TCU focus profile here (the the tuner launcher switches RomRaider to his list).
sed -i 's|profile path="[^"]*"|profile path="'"$HOME"'/car/profiles/TCU_focus.xml"|' "$HOME/.RomRaider/settings.xml"
exec "$HOME/car/tools/romraider.sh" -logger --mode=combined
