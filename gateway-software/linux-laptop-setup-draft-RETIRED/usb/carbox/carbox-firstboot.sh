#!/bin/bash
# Runs ONCE as root after the first boot, as soon as there is internet.
# Installs the basics, makes the SHARED partition, then marks itself done.
# Log: /var/log/carbox-firstboot.log
set -u
exec >>/var/log/carbox-firstboot.log 2>&1
echo "=== carbox first boot $(date) ==="

DONE=/opt/carbox/.firstboot-done
[ -f "$DONE" ] && { echo "already done"; exit 0; }

# 1. Wait for internet (the owner connects Wi-Fi from the top-right corner).
until ping -c1 -W3 archive.ubuntu.com >/dev/null 2>&1; do sleep 5; done
echo "internet OK"

# 2. Updates and the basic tools.
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get -y full-upgrade
apt-get -y install \
  can-utils \
  git curl python3-venv python3-pip \
  default-jre \
  ntfs-3g parted \
  gnome-terminal

# 2b. Clock: Windows keeps the hardware clock in local time. Make Linux do the same,
#     so the time doesn't jump when switching OS (log timestamps stay right).
timedatectl set-local-rtc 1 --adjust-system-clock || true

# 3. CAN: load the drivers for the candleLight (gs_usb) adapters at every boot.
printf 'can\ncan_raw\ncan_gw\ngs_usb\n' > /etc/modules-load.d/carbox-can.conf

# 4. SHARED partition (partition 3 on the SanDisk): NTFS so Windows can use it too.
ROOTDISK=$(lsblk -no PKNAME "$(findmnt -no SOURCE /)")
case "$ROOTDISK" in *[0-9]) SHARED="/dev/${ROOTDISK}p3" ;; *) SHARED="/dev/${ROOTDISK}3" ;; esac   # partition 3
echo "root disk=$ROOTDISK shared=$SHARED"
if [ -b "$SHARED" ] && [ -z "$(blkid -o value -s TYPE "$SHARED")" ]; then
  mkfs.ntfs -Q -L SHARED "$SHARED"
  parted -s "/dev/$ROOTDISK" set 3 msftdata on || true
fi
if [ "$(blkid -o value -s LABEL "$SHARED")" = "SHARED" ]; then
  mkdir -p /mnt/shared
  grep -q 'LABEL=SHARED' /etc/fstab || \
    echo 'LABEL=SHARED /mnt/shared ntfs3 defaults,uid=1000,gid=1000,umask=022,nofail 0 0' >> /etc/fstab
  systemctl daemon-reload
  mount /mnt/shared || true
fi

touch "$DONE"
echo "=== done $(date) ==="
