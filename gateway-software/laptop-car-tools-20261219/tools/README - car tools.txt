CAR TOOLS - 2010 Forester XT logging (made 2026-12-09)
=====================================================

RomRaider-ECU-TCU-CAN\   Modified RomRaider 1.1.0. Run RomRaider.exe in THIS folder,
                         not the stock RomRaider in Program Files.
                         Full instructions: RomRaider-ECU-TCU-CAN\README-ECU-TCU-CAN.txt
SavvyCAN\                SavvyCAN V243 for VIEWING saved CAN captures (File > Load).
                         It can't use the USB-CAN adapter directly.
installers\              ecuflash_1444870_win.exe - Tactrix EcuFlash 1.44 + OpenPort 2.0
                           J2534 driver (signed by Tactrix Inc.). Run it once on each
                           Windows install and keep the OpenPort 2.0 driver option ticked.
                         logger_v370.zip - official RomRaider logger definitions.
                           The standard-units file is ..\subie\logger_STD_EN_v370.xml
RomRaider-mod-source.zip Source of the changes (GPL), for rebuilding later.

Setup on a Windows install
--------------------------
1. 32-bit Java 8 must be installed (RomRaider doesn't support 64-bit Java).
2. Run installers\ecuflash_1444870_win.exe (OpenPort 2.0 driver ticked).
   Check: C:\Windows\SysWOW64\op20pt32.dll exists.
3. Start RomRaider-ECU-TCU-CAN\RomRaider.exe and open the logger. Then:
   - Settings > Logger Definition Location -> Desktop\car\subie\logger_STD_EN_v370.xml
   - Settings > Log File Output Location -> a folder like Desktop\car\logs
     (the default is the root of your user folder, which is easy to lose).
     CAN captures go into a "can" subfolder of that location.
4. The USB-CAN adapter (candleLight) needs no driver; Windows sets it up.

4 the tuner (the tuner) tuner log.sh  - ECU-only RomRaider log with the tuner's 17-parameter list (profiles/tuner_17param.xml). Desktop: "4 the tuner (the tuner) tuner log".
