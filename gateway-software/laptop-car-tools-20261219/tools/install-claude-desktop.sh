#!/bin/bash
# Installs the official Claude Desktop app for Linux (beta) from Anthropic's apt repository.
# Steps from https://code.claude.com/docs/en/desktop-linux
# Run with:  sudo bash ~/car/tools/install-claude-desktop.sh
set -e
U=${SUDO_USER:-$USER}
apt-get update
apt-get install -y curl gnupg
KEY=/usr/share/keyrings/claude-desktop-archive-keyring.asc
curl -fsSLo "$KEY" https://downloads.claude.ai/claude-desktop/key.asc
if ! gpg --show-keys --with-colons "$KEY" | grep -q '^fpr:::::::::31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE:'; then
  echo "Signing key fingerprint does NOT match Anthropic's - stopping."; rm -f "$KEY"; exit 1
fi
echo "deb [arch=amd64,arm64 signed-by=$KEY] https://downloads.claude.ai/claude-desktop/apt/stable stable main" > /etc/apt/sources.list.d/claude-desktop.list
apt-get update
apt-get install -y claude-desktop
# Cowork (longer tasks) needs the kvm group
usermod -aG kvm "$U" || true
echo
echo "Claude Desktop installed. Open 'Claude' from the app menu and sign in."
echo "Log out and back in once so Cowork can use virtualization."
