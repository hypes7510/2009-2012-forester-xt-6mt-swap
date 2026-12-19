RomRaider 1.1.0 (NOV26 2025) - local mod: ECU + TCU + CAN logging
===================================================================

This folder is a separate copy of RomRaider. Your normal install in
C:\Program Files\RomRaider is unchanged. Start this one with RomRaider.exe
in THIS folder.

What the mod adds
-----------------
1. "Log ECU + TCU Together (experimental)"  (Logger > Settings menu)
   - Select ECU as the logger target, then tick this menu item.
   - RomRaider asks the TCU and then the ECU for their IDs, and lists the
     ECU parameters plus the TCU parameters (target="2" in the logger
     definition) in one list. Everything you tick goes into ONE CSV log.
   - Each poll cycle reads the ECU, then the TCU, so each one gets
     roughly half the samples per second. Fast polling is turned off in this mode.
   - If the TCU doesn't answer, it logs the ECU only and says so in the
     status bar.
   - The setting is not saved: tick it again each time you open the logger.

2. candleLight CAN capture plugin (External parameters: "CAN ...")
   - Plugs into the USB-CAN adapter (candleLight, USB 1D50:606F) and opens it
     LISTEN-ONLY at 500 kbps. It can never transmit: there is no send code
     at all, and it refuses to start if the adapter can't do listen-only.
   - Tick any "CAN ..." item in the External list (for example "CAN Capture
     State") to start capturing. Untick it to stop.
   - Every CAN frame goes to:
       <logger output folder>\can\candump-YYYYMMDD-HHMMSS.log
     in Linux candump format. It opens in SavvyCAN (File > Load), python-can
     and cantools. Timestamps use the PC clock so they line up with the
     RomRaider CSV.
   - Live values in RomRaider: CAN Frames Per Second, CAN Total Frames,
     CAN Error Frames, CAN RX Overflows, CAN Capture State
     (1 = capturing, 0 = stopped, -1 = adapter error / retrying,
      -2 = refused: no listen-only support).
   - To log decoded CAN signals as RomRaider columns, add lines to
     plugins\candlelight.plugin (the format is explained in that file).
   - Next to each capture there's an info file, candump-...info.txt:
       line 1: date, adapter serial, 500000 bit/s, LISTEN-ONLY, and
               whether RomRaider's ECU/TCU polling (SSM) was on at start
       then:   a timestamped "SSM polling ON / OFF" line each time polling
               starts or stops (to within about 1 s, same clock as the capture)
       last:   frame counts and "SSM polling during capture: NO - CAN-only
               capture" or "YES"
     The capture file itself stays pure candump so tools can read it.
     While SSM polling is ON, the Tactrix's own ECU/TCU requests and replies
     (CAN IDs 0x7E0-0x7EF) appear in the capture.

Recommended capture order
-------------------------
1. CAN-only first: Tactrix UNPLUGGED, only the candleLight on the OBD
   port. In RomRaider, untick the ECU/TCU target box so only external
   items are logged, then tick "CAN Capture State". Do these runs:
     - key on, engine off, TCU plugged in (normal)
     - key on, engine off, TCU unplugged
   Check that each info file ends with "NO - CAN-only capture".
2. Then, PARKED, try the combined mode once (Tactrix + candleLight on a
   Y splitter, ECU target, "Log ECU + TCU Together"). If the connection
   fails, nothing is lost.
3. Only then use combined logging on drives.

Before it can log in the car
----------------------------
- Install the Tactrix OpenPort 2.0 driver. The EcuFlash 1.44 installer in
  Downloads includes it. Right now the J2534 driver is NOT installed, so
  RomRaider can't talk to the OpenPort.
- Logger definition: Desktop\car\subie\logger_STD_EN_v370.xml (official
  v370, standard units, from romraider.com). In the logger choose
  Settings > Logger Definition Location and pick that file. It lists ECU
  and TCU on K-line (0x10/0x18) and CAN (7E0/7E8, 7E1/7E9).
- The corrupted (all-zero) settings file was renamed to
  C:\Users\<user2>\.RomRaider\settings.xml.zeroed-20261209. On the first
  start RomRaider says it can't find settings and uses defaults. That's
  expected; it writes a new settings.xml when you close it.

Wiring
------
Use an OBD-II Y splitter: Tactrix on one leg, the candleLight on the other
(pin 6 CAN-H, pin 14 CAN-L, pins 4/5 ground). The candleLight only listens.
The Tactrix sends normal diagnostic requests, the same as stock RomRaider.

What is tested and what isn't
-----------------------------
Tested on this laptop (no car):
- The ECU+TCU logic against a simulated ECU (0x10) and TCU (0x18) over SSM
  K-line: both IDs read over one connection, each request sent to the right
  module, TCU values read from the TCU, a reply from the wrong module rejected.
- The CAN plugin against the real adapter: it opened, accepted
  listen-only + 500 kbps (48 MHz clock, brp 6, 87.5% sample point),
  captured 0 frames with no bus attached, and closed cleanly.
NOT tested yet:
- Anything in the car. That includes ECU+TCU over CAN (ISO15765): the mod
  opens a second response filter for the TCU, but that path has only been
  compiled, not run, because it needs the Tactrix and the car.
- The new menu item in the running RomRaider window.
- Real CAN frames and high bus load.

Source changes (GPL, from the RomRaider 1.1.0-NOV26-2025 tag)
-------------------------------------------------------------
New:      logger/ecu/comms/manager/DualTarget.java
          logger/ecu/ui/swing/menubar/action/DualTargetLoggingAction.java
          logger/external/candlelight/** (CAN plugin)
          plugins/candlelight.plugin
Changed:  QueryManagerImpl, TransmissionManager(Impl), LoggerDefinitionHandler,
          J2534ConnectionISO15765, EcuLogger, EcuLoggerMenuBar
