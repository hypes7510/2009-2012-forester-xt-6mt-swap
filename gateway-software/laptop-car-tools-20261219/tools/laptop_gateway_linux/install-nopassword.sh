#!/bin/sh
# Owner's choice (2026-12-13, option B): no passwords for sudo and login, plus the CAN helper.
# Run once:  sudo sh install-nopassword.sh      Undo:  sudo sh undo-nopassword.sh
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
U=owner

echo "1/3  CAN helper -> /usr/local/sbin/forester-can"
install -o root -g root -m 0755 "$HERE/forester-can" /usr/local/sbin/forester-can
printf '%s ALL=(root) NOPASSWD: /usr/local/sbin/forester-can\n' "$U" > /tmp/forester-can.sudoers
visudo -c -f /tmp/forester-can.sudoers >/dev/null
install -o root -g root -m 0440 /tmp/forester-can.sudoers /etc/sudoers.d/forester-can

echo "2/3  sudo without a password for $U"
grep -qE '^[@#]includedir[[:space:]]+/etc/sudoers.d' /etc/sudoers || { echo "  /etc/sudoers does not read /etc/sudoers.d - stopping"; exit 1; }
printf '%s ALL=(ALL:ALL) NOPASSWD: ALL\n' "$U" > /tmp/nopasswd.sudoers
visudo -c -f /tmp/nopasswd.sudoers >/dev/null
install -o root -g root -m 0440 /tmp/nopasswd.sudoers /etc/sudoers.d/90-$U-nopasswd
rm -f /tmp/nopasswd.sudoers /tmp/forester-can.sudoers

echo "3/3  automatic login ON"
sed -i 's/^AutomaticLoginEnable *= *false/AutomaticLoginEnable=true/' /etc/gdm3/custom.conf
grep -q '^AutomaticLoginEnable=true' /etc/gdm3/custom.conf || echo "  (could not find AutomaticLoginEnable in custom.conf)"

echo
sudo -u "$U" sudo -n true && echo "CHECK: sudo without password works for $U" || echo "CHECK FAILED"
echo "DONE"
