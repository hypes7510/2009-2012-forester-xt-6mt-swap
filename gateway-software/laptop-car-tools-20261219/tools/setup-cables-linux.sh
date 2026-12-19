#!/bin/bash
# One-time setup so the modified RomRaider on Linux can use the Tactrix OpenPort 2.0,
# and so the candleLight comes up as a listen-only CAN interface for candump.
# Run with:  sudo bash ~/car/tools/setup-cables-linux.sh
set -e
U=${SUDO_USER:-$USER}
apt-get update
apt-get install -y build-essential git pkg-config libusb-1.0-0-dev can-utils
# J2534 library for the OpenPort 2.0 (open source, by the RomRaider maintainer)
rm -rf /tmp/j2534 && git clone --depth 1 https://github.com/dschultzca/j2534.git /tmp/j2534
make -C /tmp/j2534/j2534
SO=$(find /tmp/j2534 -name '*.so' | head -1)
[ -n "$SO" ] || { echo "Build made no .so file - stopping."; exit 1; }
install -m 755 "$SO" /usr/local/lib/j2534.so
ldconfig
# Remove the Tactrix SD card first (the j2534 readme asks for this).
cat > /etc/udev/rules.d/60-car-cables.rules <<'R'
# Tactrix OpenPort 2.0
SUBSYSTEM=="usb", ATTRS{idVendor}=="0403", ATTR{idProduct}=="cc4d", GROUP="dialout", MODE="0666"
# candleLight USB-CAN (raw USB access)
SUBSYSTEM=="usb", ATTRS{idVendor}=="1d50", ATTR{idProduct}=="606f", GROUP="dialout", MODE="0666"
# candleLight as SocketCAN: bring it up LISTEN-ONLY at 500k whenever it is plugged in (never transmits)
SUBSYSTEM=="net", ACTION=="add", KERNEL=="can*", DRIVERS=="gs_usb", RUN+="/bin/sh -c '/usr/sbin/ip link set %k type can bitrate 500000 listen-only on && /usr/sbin/ip link set %k up'"
R
udevadm control --reload-rules && udevadm trigger
usermod -aG dialout,plugdev "$U"
echo
echo "Done. Take the SD card out of the Tactrix, unplug and replug both cables,"
echo "then log out and back in once."
