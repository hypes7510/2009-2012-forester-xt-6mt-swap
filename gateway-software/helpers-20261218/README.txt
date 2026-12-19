Claude's helper tools for the car laptop (kept here so a reboot never loses them).

screenshot.sh            Full-screen screenshot on Wayland (desktop portal). Prints the PNG path.
wl_input.py  (sudo)      Virtual mouse + keyboard through /dev/uinput. Works on any window, Wayland included.
                         sudo python3 wl_input.py "click X Y ; scroll X Y -5 ; type text ; key ctrl+s"
                         Coordinates match the 1920x1080 screenshot.
rr_start_file_log.py     Clicks RomRaider's "Start file log" (same click stops it). RomRaider is on XWayland.
rr_status.py             Newest RomRaider log: latest values + alerts (knock, lean under boost, rpm dips,
                         big fuel trims, heat).  --all for the whole file, --since HH:MM:SS.
mark.sh "text"           Timestamped line into ~/car/logs/drive-YYYYMMDD-notes.txt.
bt_deck_autoconnect.sh   Keeps Bluetooth audio on the car deck (DMX110BT). Runs as the user service
                         car-deck-bt:  systemctl --user status|stop|disable car-deck-bt
memtest: rebuild from notes if needed (the pattern tester was lost in a reboot).

Launchers (in ~/car/tools, also on the Desktop):
  "3 ECU+TCU+CAN combined.sh"   TCU focus profile, ECU+TCU+CAN.
  "4 the tuner (the tuner) tuner log.sh"   the tuner's 17-parameter list, ECU only.

Rules: Claude never uses wl_input.py to approve permission prompts, sign in, type passwords,
flash ECUs/TCUs, or press send/submit/buy without the owner's say-so.
