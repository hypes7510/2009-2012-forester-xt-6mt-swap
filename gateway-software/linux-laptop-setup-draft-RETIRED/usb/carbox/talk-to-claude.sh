#!/bin/bash
# "Talk to Claude": opens on every login and from the desktop icon.
# Waits for the first-boot setup, installs Claude Code once, then starts it with Remote Control on.
clear
echo "=============================================="
echo "  Car laptop - Talk to Claude"
echo "=============================================="

if ! ping -c1 -W3 claude.ai >/dev/null 2>&1; then
  echo
  echo "  No internet yet."
  echo "  Click the top-right corner of the screen -> Wi-Fi -> pick your network."
  echo
  until ping -c1 -W3 claude.ai >/dev/null 2>&1; do sleep 5; done
fi
echo "  Internet OK."

if [ ! -f /opt/carbox/.firstboot-done ]; then
  echo "  First-time setup is running (updates, CAN tools). This takes 5-20 minutes."
  echo "  Leave this window open."
  until [ -f /opt/carbox/.firstboot-done ]; do sleep 10; printf '.'; done
  echo
fi

export PATH="$HOME/.local/bin:$PATH"
if ! command -v claude >/dev/null 2>&1; then
  echo "  Installing Claude Code (one time)..."
  curl -fsSL https://claude.ai/install.sh | bash
fi

# Work on Linux's own drive (ext4). The master copies live here. SHARED (NTFS) is for
# passing files to and from Windows only (laptop fork review: ntfs3 is not trusted with masters).
WORK="$HOME/car"
mkdir -p "$WORK"
[ -e "$HOME/Shared" ] || ln -s /mnt/shared "$HOME/Shared" 2>/dev/null
cd "$WORK"

echo
echo "  Starting Claude. The first time it asks you to sign in: follow the link."
echo "  Remote Control is on, so you can also talk to it from your phone."
echo
claude --remote-control
echo
read -rp "Claude closed. Press Enter to close this window."
