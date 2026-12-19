#!/bin/bash
# Starts the modified RomRaider (ECU + TCU logging) for the 2010 Forester XT on Linux.
cd "$HOME/car/tools/RomRaider-ECU-TCU-CAN-v2" || exit 1
exec "$HOME/car/tools/jdk8/bin/java" -Xmx1024m \
  -Djava.library.path="$HOME/car/tools/lib:/usr/local/lib:/usr/lib" \
  -Dawt.useSystemAAFontSettings=on -Dswing.aatext=true \
  -jar RomRaider.jar "$@" >> "$HOME/car/logs/romraider-launch.log" 2>&1
