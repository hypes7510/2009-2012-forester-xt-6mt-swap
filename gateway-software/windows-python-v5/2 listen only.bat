@echo off
cd /d "%~dp0"
echo LISTEN-ONLY: both adapters can only listen. Nothing is sent to the car.
python gateway.py listen
pause
