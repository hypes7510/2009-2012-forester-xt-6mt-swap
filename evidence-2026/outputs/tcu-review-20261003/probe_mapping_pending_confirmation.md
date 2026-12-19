# Front scope mapping pending physical confirmation

## Latest color/socket identification — supersedes earlier pin-16 recollection

User reports the leftmost Zoyi scope input goes to the red wire and the rightmost to the blue wire. With the scope viewed screen upright, the ZT-703S manual labels the left input CH2 and right input CH1. The Subaru B55 wiring diagram identifies front red as 16 and blue as 27. Therefore the current **color/socket-derived mapping is CH1/A (right) → blue/27; CH2/B (left) → red/16**, with both ground clips to chassis. Physical cavity numbers have not been independently traced, so preserve that qualification. This resolves the earlier tentative claim that A/the changing lead might be 16; do not keep that claim as the current mapping.

Under this mapping, the intended pair-voltage orientation is CH1 minus CH2 (27 minus 16), requiring simultaneous captures with channel scaling/attenuation accounted for. The earlier statements below are retained as history, not the current conclusion. No Zoyi on-device math capability is assumed.

Sources: user socket/wire-color clarification; ZT-703S user manual, printed page 3, https://bulcomp-eng.com/datasheet/ZOYI%20ZT-703S%20-%20User%20Manual.pdf#page=7 ; recovered Subaru manual findings in continuation_review.md (WI-74).

User's current recollection: the changing waveform may be on B55-16 and the other oscilloscope probe on B55-27. The user is not certain which channel corresponds to each pin and intends to inspect the setup. They recall attempting a similar channel arrangement for the earlier turbine measurement.

Latest user clarification: **each probe ground clip connects to chassis; channel A is on the sensor lead displaying the changing waveform.** Both probe tips are on the two leads of the same front sensor, B55-16/27. This establishes the user-reported chassis reference and the active-trace channel, but does not confirm whether A is 16 or 27. The earlier A/active-lead-to-16 recollection remains tentative. Channel B is the other lead. Do not assume this setup was unchanged across every earlier recording.

Interpretation: each channel displays its lead relative to chassis, not directly the voltage across the sensor pair. The pair voltage is the difference between simultaneous lead voltages; orient as 27 minus 16 only after confirming channel-to-pin mapping. Channel A's cycle spacing can be used for a provisional frequency/speed check where the repeating signal and timebase are clear. Pair waveform amplitude/common-mode assessment still requires both channels with known scaling and synchronized acquisition. No Zoyi on-device subtraction/export capability is asserted here.

This is provisional recollection, not a verified channel assignment. Do not relabel historical scope measurements, infer differential polarity, or move existing readings to another sensor from this recollection. Front pair identification remains B55-27/16; scope tip and ground/reference mapping remain unconfirmed. The manual's signal/return labels do not establish which wire produced a changing trace relative to the actual scope reference.

Archive cross-check: original user conversation item 59 explicitly said they could not identify which pin was doing what; item 62 identified the pair as 16/27. Those user statements establish the pair but do not resolve channel assignment. A quiet trace was described as ground, but quiet relative to a scope reference does not establish a chassis-ground connection.

Confirm, with the vehicle stationary and ignition off while tracing connections:

- CH1/A probe tip: exact B55 pin.
- CH2/B probe tip: exact B55 pin.
- Each probe ground clip: user reports chassis; note the exact chassis attachment point if inspecting.
- Probe attenuation switches and matching channel settings; channel coupling.
- Sensor/TCU connector state, and whether the Zoyi is connected to USB or a charger.

Record the existing arrangement before changing connections. Channel-to-pin mapping alone does not establish voltage between 27 and 16. Any differential subtraction depends on confirmed common reference, simultaneous acquisition and channel settings.
