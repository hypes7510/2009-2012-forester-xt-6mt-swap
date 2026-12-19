#!/bin/sh
# Puts the passwords back (sudo + login). Keeps the CAN-only helper rule.
# Run:  sudo sh undo-nopassword.sh   (then: gsettings set org.gnome.desktop.screensaver lock-enabled true)
set -eu
rm -f /etc/sudoers.d/90-owner-nopasswd
sed -i 's/^AutomaticLoginEnable *= *true/AutomaticLoginEnable=false/' /etc/gdm3/custom.conf
echo "Passwords back on for sudo and login."
