CAR TOOLS ON LINUX (copied from the Windows drive 2026-12-13)
Start:      "RomRaider Logger (Forester XT)" = logger (ECU+TCU+CAN)   ~/car/tools/romraider.sh -logger
            "RomRaider (Forester XT)"        = ROM editor          ~/car/tools/romraider.sh
App:        ~/car/tools/RomRaider-ECU-TCU-CAN-v2  (your modified RomRaider v2, ECU + TCU)
Java:       ~/car/tools/jdk8 (Temurin 8, 64-bit, no install needed)
Settings:   ~/.RomRaider/settings.xml  (converted from the Windows one)
ECU defs:   ~/car/subie/ecu_defs.xml     Logger defs: ~/car/subie/logger_STD_EN_v370.xml
ROM:        ~/car/subie/owner-10FXT-St2.52+ewg-1050x-CobbSF-REV4.bin
Profile:    ~/car/profiles/TCU_focus.xml    Logs: ~/car/logs
Steps:      ~/car/CAR_STEPS.txt (written for Windows; the .bat launchers there = romraider.sh here)

Tactrix cable: run once   sudo bash ~/car/tools/setup-cables-linux.sh
CAN capture: ported to run INSIDE RomRaider on Linux (NOT yet tested with the adapter plugged in) (same as Windows: CAN items, capture window, MARKs,
  auto-decode). Linux talks to the candleLight through libusb, listen-only, receive-only.
  While RomRaider captures, the Linux can0 interface goes away; it comes back when the capture stops.
  Linux changes: RomRaider.jar (backup: RomRaider.jar.bak-before-linux); source in ~/car/tools/linuxport/src.
  The jar now accepts 64-bit Java (needed on Linux; this copy is for Linux, keep the Windows one for Windows).
  ~/Desktop/car is a link to ~/car (the mod expects Desktop/car).
Without RomRaider you can also capture with candump:
  sudo ip link set can0 up type can bitrate 500000 listen-only on ; candump -L can0 > ~/car/logs/can/candump-$(date +%Y%m%d-%H%M%S).log
  After the setup script, the candleLight comes up by itself as can0, LISTEN-ONLY, 500k. Capture with:
    mkdir -p ~/car/logs/can; candump -L can0 > ~/car/logs/can/candump-$(date +%Y%m%d-%H%M%S).log
  (same candump format as the Windows captures; Ctrl+C to stop)

Claude Desktop (official Linux beta): sudo bash ~/car/tools/install-claude-desktop.sh
