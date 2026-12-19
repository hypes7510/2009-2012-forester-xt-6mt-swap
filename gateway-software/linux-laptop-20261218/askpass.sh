#!/bin/sh
# Password box for sudo -A (used by gateway_app.py). The password goes straight to sudo.
exec zenity --password --title="Forester Gateway - laptop password"
