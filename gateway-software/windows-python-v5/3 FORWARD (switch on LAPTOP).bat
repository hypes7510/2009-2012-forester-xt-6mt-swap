@echo off
cd /d "%~dp0"
echo FORWARD: the laptop copies every frame between the car and the TCM.
echo Start with the bypass switch on STOCK. Flip it to LAPTOP only after the program says so.
python gateway.py forward
pause
