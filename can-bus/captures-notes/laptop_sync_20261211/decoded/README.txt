DECODED CAN DATA - review folder (made automatically by RomRaider v2)
=====================================================================
Every CAN capture is decoded automatically when it stops. For each capture there is a
sub-folder here:
  report.txt              what the decoder found (IDs, matches with SSM values,
                          selector range, what changed at each MARK)
  candidates.signals.txt  candidate signals (already imported into the library)
  candidates.dbc          the same for SavvyCAN (File > Load DBC)
  marks.info.txt          MARK lines (manual + AUTO range/gear/lock-up)
  ssm-values.csv          ECU/TCU values read at the same time (combined mode only)
  datalog.csv             EVERYTHING in one table, 10 rows/s: every library CAN signal
                          (incl. ones just found), every ECU/TCU value, range, MARKs.
                          Opens in MegaLogViewer or Excel. [candidate] = unconfirmed.

summary-all-captures.txt  all captures compared (IDs per capture, IDs that vanish with the
                          TCM unplugged, candidates found in more than one capture)
library-all-signals.dbc   every signal in the library, for SavvyCAN

The signal library itself: C:\Users\<user>\Desktop\car\can-signals.txt
Imported signals start as status=candidate. Change them to status=confirmed once a second
capture agrees (summary-all-captures.txt lists those). Wrong ones: delete the line.

RULE: CANDIDATES STAY CANDIDATES. Nothing with status=candidate may ever feed anything that
transmits on the car (e.g. the planned Pico CAN node). Only signals confirmed against
multiple captures and agreed by the user (reviewed by both Claude sessions) get promoted
to status=confirmed. The decoder never promotes anything by itself.

Hints printed in the reports (0x422 shift position D=4 N=5 R=6 P=7, 8 = manual mode and between detents,
sport gate without a +/- tap = 4 like D, seen only on 0x421 b5 / 0x420 b2; expected
ECM/TCM/VDC/BIU IDs) are community notes, UNCONFIRMED on this SH Forester.

To get help decoding further: give Claude this folder (and the raw candump logs in
Desktop\car\logs\can if asked). CAN data is not encrypted - it is undocumented bytes,
and the decoder does the first pass. Nothing here is ever sent to the car.
