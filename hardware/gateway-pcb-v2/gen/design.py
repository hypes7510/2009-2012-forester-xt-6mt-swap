"""Gateway carrier board v2 (v1 + pulse relay drive, 2026-12-16): the ONE source of truth for every part and every connection.

Every pin of every symbol must be listed here (net name, or None = deliberately not connected).
build_sch.py turns this into a KiCad schematic; checks.py verifies it against CARRIER-BOARD-SPEC.md.
"""

FP = {
    'R': 'Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder',
    'C': 'Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder',
    'C1206': 'Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder',
    'CP': 'Capacitor_SMD:CP_Elec_8x10.5',   # v2f parts review: Panasonic EEH-ZC1H470P land (size F)
    'LED': 'LED_SMD:LED_0805_2012Metric_Pad1.15x1.40mm_HandSolder',
    'SMC': 'Diode_SMD:D_SMC_Handsoldering',
    'SMA': 'Diode_SMD:D_SMA_Handsoldering',
    'SOD123': 'Diode_SMD:D_SOD-123',
    'SOT23': 'Package_TO_SOT_SMD:SOT-23_Handsoldering',
    'XTAL': 'Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm_HandSoldering',
    'SOIC14': 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm',
    'SOIC8': 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm',
    'PICO': 'Module:RaspberryPi_Pico_Common_THT',
    'FUSE': 'Fuse:Fuseholder_Blade_Mini_Keystone_3568',
    'DIP2': 'Button_Switch_THT:SW_DIP_SPSTx02_Slide_9.78x7.26mm_W7.62mm_P2.54mm',
    'T2': 'Connector_Phoenix_MSTB:PhoenixContact_MSTB_2,5_2-GF-5,08_1x02_P5.08mm_Horizontal_ThreadedFlange',   # v2f review: screw-locking
    'T3': 'Connector_Phoenix_MSTB:PhoenixContact_MSTB_2,5_3-GF-5,08_1x03_P5.08mm_Horizontal_ThreadedFlange',
    'T5': 'Connector_Phoenix_MSTB:PhoenixContact_MSTB_2,5_5-GF-5,08_1x05_P5.08mm_Horizontal_ThreadedFlange',
    'IMRELAY': 'gateway:Relay_IM_THT_Std_D0.85',   # KiCad IM footprint with TE's >= 0.75 mm holes (0.85 mm)
    'H2': 'Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical',
    'H4': 'Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical',
    'HOLE': 'MountingHole:MountingHole_3.2mm_M3',
    'RELAY': 'gateway:Relay_Panasonic_TQ2_THT',
    'POLOLU': 'gateway:Pololu_D36V28Fx_Socket',
}

comps = []


def add(ref, lib_id, value, fp, pins, group, mpn='', dnp=False):
    comps.append(dict(ref=ref, lib_id=lib_id, value=value, fp=fp, pins=pins, group=group, mpn=mpn, dnp=dnp))


def R(ref, value, a, b, group, dnp=False):
    add(ref, 'Device:R', value, FP['R'], {'1': a, '2': b}, group, dnp=dnp)


def C(ref, value, a, b, group, fp='C'):
    add(ref, 'Device:C', value, FP[fp], {'1': a, '2': b}, group)


# ------------------------------------------------------------------ POWER
add('J1', 'Connector_Generic:Conn_01x02', 'PWR IN (+12V key-on, GND)', FP['T2'],
    {'1': 'VIN12', '2': 'GND'}, 'power', 'Phoenix MSTB 2,5/2-GF-5,08 (1776508) + MSTB 2,5/2-STF-5,08 plug (1777989)')
for dom, f, d, cb, ci, u, ds, co in (('M', 'F1', 'D1', 'C1', 'C2', 'U1', 'D3', 'C3'),
                                     ('B', 'F2', 'D4', 'C4', 'C5', 'U2', 'D5', 'C6')):
    add(f, 'Device:Fuse', '1A mini blade' + (' (REMOVABLE: out until backup proven)' if dom == 'B' else ''),
        FP['FUSE'], {'1': 'VIN12P', '2': f'V12_{dom}'}, 'power', 'Keystone 3568 + 1 A mini blade')
    add(d, 'Device:D', 'SMCJ24A (TVS, unidirectional)', FP['SMC'],
        {'1': f'V12_{dom}', '2': 'GND'}, 'power', 'Littelfuse SMCJ24A (LCSC C224045; was TWGMC C4154615)')
    add(cb, 'Device:C_Polarized', '47uF 50V hybrid', FP['CP'], {'1': f'V12_{dom}', '2': 'GND'}, 'power',
        'Panasonic EEH-ZC1H470P hybrid polymer, AEC-Q200, 4000 h @125 C (LCSC C454346)')
    C(ci, '1uF 50V X7R', f'V12_{dom}', 'GND', 'power', fp='C1206')
    add(u, 'gateway:Pololu_D36V28F5', 'Pololu D36V28F5 (socket)', FP['POLOLU'],
        {'1': None, '2': f'V12_{dom}', '3': 'GND', '4': 'GND', '5': f'5V_{dom}', '6': None},
        'power', 'Pololu #3782 + 1x5 + 1x1 female headers')
    C(co, '10uF 25V X7R', f'5V_{dom}', 'GND', 'power')
    add(ds, 'Device:D_Schottky', 'SS14', FP['SMA'], {'1': f'VSYS_{dom}', '2': f'5V_{dom}'}, 'power')

# REVERSE-POLARITY LIGHT (owner, 2026-12-17). Red LED straight across J1, ahead of the fuses, so it keeps glowing
# after a reversed hookup has blown them. Lights ONLY when J1-1 is negative w.r.t. J1-2:
#   GND (+) -> D19 LED -> R84 4.7k 1206 -> D18 1N4148W -> VIN12 (-).  Reversed 12 V: ~2.0 mA; reversed 24 V jump: 4.5 mA,
#   95 mW in a 250 mW 1206 (Codex: 2.2k 0805 would take 204 mW in a 125 mW part).
# Normal polarity: D18 blocks (100 V rating). D22 across the LED clamps its reverse voltage to ~0.7 V: two diodes in
# series do not share reverse voltage reliably (Codex).
# REVERSE-POLARITY PROTECTION (owner, 2026-12-17: "so fuses don't blow"). P-channel MOSFET in the +12 V line, ahead of
# both fuses. Drain = connector side (VIN12), source = protected side (VIN12P), gate pulled to GND by R85.
#   Correct hookup: the body diode conducts first, then Vgs = -12 V turns the FET fully on (~45 mOhm: ~10 mV at 0.2 A,
#   so no cranking headroom is lost, unlike a series diode's ~0.5 V).
#   Reversed: gate and source at ~0 V, so the FET is off and the body diode is reverse-biased. Nothing downstream sees it,
#   the fuses survive, and only the red light (ahead of the FET) comes on.
#   D20 15 V zener clamps Vgs (FET max +/-20 V) on positive surges: VIN12P is held near 38.9 V by D1/D4 (through the
#   fuses), and D21 limits VIN12 to 53.3 V.
# Codex (final input review): D21 clamps at 53.3 V; with Q11's source held at +14.4 V that is 67.7 V across Q11.
# A 60 V FET is not enough -> 100 V part (same DPAK, same G/D-tab/S pinout).
add('Q11', 'Transistor_FET:Q_PMOS_GDS', 'SQD40P10-40L', 'Package_TO_SOT_SMD:TO-252-2',
    {'1': 'RPG', '2': 'VIN12', '3': 'VIN12P'}, 'power',
    'Vishay SQD40P10-40L_GE3 automotive AEC-Q101, -100 V, 48 mOhm at 4.5 V, DPAK (LCSC C141570): reverse-polarity protection')
R('R85', '47k', 'RPG', 'GND', 'power')
# Input TVS AHEAD of Q11, bidirectional. A fast negative car transient (ISO 7637 pulse 1, up to ~-150 V) would otherwise
# land across Q11: the downstream caps hold its source at +12 V, so it is briefly on, then off with the spike across it.
# Standoff 33 V, so it does NOT conduct on a -12 V or -24 V reversed hookup (fuses still survive). Clamp 53.3 V at 28.2 A:
# worst case 53.3 + 14.4 = 67.7 V across Q11, which is rated 100 V.
add('D21', 'Device:D_TVS', 'SMCJ33CA (bidir TVS)', FP['SMC'], {'1': 'VIN12', '2': 'GND'}, 'power',
    'Littelfuse SMCJ33CA, 1500 W, bidirectional, standoff 33 V, clamp 53.3 V at 28.2 A (LCSC C224050; TPSMC33CA-VR had 0 stock)')
add('D20', 'Device:D_Zener', 'BZT52C15Q (15 V Vgs clamp)', FP['SOD123'], {'1': 'VIN12P', '2': 'RPG'}, 'power',
    'Diodes Inc BZT52C15Q-7-F AEC-Q101 (LCSC C507912)')
add('D18', 'Device:D', '1N4148W (rev-pol block)', FP['SOD123'], {'1': 'VIN12', '2': 'RPL_R'}, 'power',
    'Diodes Inc 1N4148W-7-F (LCSC C81598): blocks normal 12 V from the LED')
add('R84', 'Device:R', '4.7k', 'Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder', {'1': 'RPL_K', '2': 'RPL_R'}, 'power')
add('D22', 'Device:D', '1N4148W (LED reverse clamp)', FP['SOD123'], {'1': 'GND', '2': 'RPL_K'}, 'power',
    'Diodes Inc 1N4148W-7-F (LCSC C81598): antiparallel across D19')
add('D19', 'Device:LED', 'red (12V REVERSED)', FP['LED'], {'1': 'RPL_K', '2': 'GND'}, 'power',
    'red 0805 LED (LCSC C84256): lit = power wires swapped')

# power flags (tell ERC these nets are driven)
for i, net in enumerate(('VIN12', 'V12_M', 'V12_B', 'VSYS_M', 'VSYS_B', 'GND', 'VIN12P'), start=1):
    add(f'#FLG0{i}', 'power:PWR_FLAG', 'PWR_FLAG', '', {'1': net}, 'flags')

# ------------------------------------------------------------------ PICOS
PICO_FREE = dict.fromkeys(['30', '35', '37', '40'])  # RUN, ADC_VREF, 3V3_EN, VBUS not used
GNDS = {p: 'GND' for p in ('3', '8', '13', '18', '23', '28', '33', '38')}
main = {
    '1': 'HBTX_M', '2': 'HBRX_M', '4': 'RELAY_DRV', '5': 'LED_M', '6': 'ALIVE_M',
    '7': 'GP5_M', '9': 'GP6_M',                               # spare, on J6
    '10': 'STRAP_M', '11': 'IN1_M', '12': 'IN2_M',            # GP7 6MT strap, GP8/GP9 12 V inputs (review 2026-12-12)
    '14': 'STBYG_B', '15': 'INT_B', '16': 'MISO1_M', '17': 'CS_B', '19': 'SCK1_M', '20': 'MOSI1_M',
    '21': 'MISO0_M', '22': 'CS_A', '24': 'SCK0_M', '25': 'MOSI0_M', '26': 'INT_A', '27': 'STBYG_A',
    '29': 'CS_D', '31': 'SENSE_M', '32': 'INT_D', '34': 'STBYG_D',
    '36': '3V3_M', '39': 'VSYS_M',
}
main.update(GNDS)
main.update(PICO_FREE)
main['30'] = 'RUN_M'   # RUN: only the DNP open-drain reset from the backup (Q2) may pull it
add('U3', 'MCU_Module:RaspberryPi_Pico', 'MAIN Pico 2 (socket)', FP['PICO'], main, 'pico_main',
    'Raspberry Pi Pico 2 + 2x 1x20 female headers')

backup = {
    '1': 'HBTX_B', '2': 'HBRX_B', '5': 'LED_B', '6': 'ALIVE_B', '7': 'RLYCMD_B',
    '21': 'MISO0_B', '22': 'CS_C', '24': 'SCK0_B', '25': 'MOSI0_B', '26': 'INT_C', '27': 'STBYG_C',
    '31': 'SENSE_B', '36': '3V3_B', '39': 'VSYS_B',
    '4': 'RSTCMD_B',                                          # GP2: drives the DNP open-drain reset of the main
    '9': 'STRAP_B', '10': 'IN1_B', '11': 'IN2_B',             # GP6 6MT strap, GP7/GP8 12 V inputs
}
backup['12'] = 'CPULSE_B'   # v2c: GP9 pulse for channel C's automatic TX inhibit
for p in ('14', '15', '16', '17', '19', '20', '29', '32', '34'):
    backup[p] = None  # backup spare GPIOs: not used
backup.update(GNDS)
backup.update(PICO_FREE)
add('U4', 'MCU_Module:RaspberryPi_Pico', 'BACKUP Pico 2 (socket)', FP['PICO'], backup, 'pico_backup',
    'Raspberry Pi Pico 2 + 2x 1x20 female headers')

# Pico <-> Pico links: series resistor on every wire (no back-feeding a powered-off Pico).
# UART lines (R1/R2) have no pull-down, so 4.7k is fine there. The two lines with an 8.2k pull-down
# use 2.2k: 3.3 V * 8.2/(2.2+8.2) = 2.6 V high (4.7k gave only 2.10 V vs RP2350 VIH 2.0 V min).
# Back-feed into a powered-off Pico stays <= 3.3/2.2k = 1.5 mA. (Review 1, 2026-12-11.)
R('R1', '4.7k', 'HBTX_M', 'HBRX_B', 'links')       # main GP0 -> backup GP1
R('R2', '4.7k', 'HBTX_B', 'HBRX_M', 'links')       # backup GP0 -> main GP1
R('R3', '2.2k', 'ALIVE_B', 'ALIVE_M', 'links')     # backup GP4 -> main GP4
R('R4', '8.2k', 'ALIVE_M', 'GND', 'links')         # pull-down at main (E9-safe <= 8.2k)
R('R5', '2.2k', 'RELAY_DRV', 'RLYCMD_B', 'links')  # main GP2 -> backup GP5
R('R6', '8.2k', 'RLYCMD_B', 'GND', 'links')        # pull-down at backup

# status LEDs
R('R7', '1k', 'LED_M', 'LEDM_A', 'leds')
add('D6', 'Device:LED', 'green (main status)', FP['LED'], {'1': 'GND', '2': 'LEDM_A'}, 'leds')
R('R8', '470', 'LED_B', 'LEDB_A', 'leds')
add('D7', 'Device:LED', 'green (backup alive)', FP['LED'], {'1': 'GND', '2': 'LEDB_A'}, 'leds')

# 12 V sense, one per Pico: 100k / 15k + BAT54S clamp + 100 nF
for dom, ra, rb, cf, dc in (('M', 'R9', 'R10', 'C7', 'D8'), ('B', 'R11', 'R12', 'C8', 'D9')):
    R(ra, '100k', f'V12_{dom}', f'SENSE_{dom}', 'sense')
    R(rb, '15k', f'SENSE_{dom}', 'GND', 'sense')
    C(cf, '100nF', f'SENSE_{dom}', 'GND', 'sense')
    add(dc, 'Diode:BAT54S', 'BAT54S (clamp)', FP['SOT23'],
        {'1': 'GND', '2': f'3V3_{dom}', '3': f'SENSE_{dom}'}, 'sense')

# spare GPIO header (main GP5, GP6; GP7-9 now carry the strap and the 12 V inputs)
add('J6', 'Connector_Generic:Conn_01x04', 'SPARE GPIO (main GP5, GP6)', FP['H4'],
    {'1': 'GP5_M', '2': 'GP6_M', '3': '3V3_M', '4': 'GND'}, 'conn')

# ------------------------------------------------------------------ RELAY K1 (TQ2-4.5V)
# v2f parts review (Claude + Codex, 2026-12-17): TQ2 is rated only -40..+70 C. Now TE Axicom IM03TS (1-1462037-8):
# THT standard (rows 5.08 mm), 5 V coil 178 ohm / 28 mA (operate >= 3.75 V), gold-covered PdRu twin contacts, -40..+85 C.
# TE datasheet 108-98001 pinout (top view, at rest): coil 1(+) / 8(-); pole A 3 COM, 2 NC, 4 NO; pole B 6 COM, 7 NC, 5 NO.
add('K1', 'Relay:IM00', 'IM03TS', FP['IMRELAY'],   # base IM symbol (IM03 'extends' it and trips ERC)
    {'1': 'COIL_P', '8': 'COIL_N',
     '3': 'TCM_H', '2': 'CAR_H', '4': 'B_H',     # pole A: COM / NC / NO
     '6': 'TCM_L', '7': 'CAR_L', '5': 'B_L'},    # pole B: COM / NC / NO
    'relay', 'TE Axicom IM03TS 1-1462037-8 (DigiKey PB1094-ND, LCSC C1560489)')
# v2c: J3 is 2-POLE. Pole 1 (pins 1-2) is the coil supply, as before. Pole 2 (pins 3-4) carries TXOK_M to the gates.
# Opening it (2-pole switch, or remove both jumpers) = forced bypass AND main transmitters silent (Codex v2b review).
add('J3', 'Connector_Generic:Conn_01x04', 'FORCE BYPASS 2-pole (1-2 coil, 3-4 TX-OK; closed = normal)', FP['H4'],
    {'1': '5V_M', '2': 'COIL_P', '3': 'TXOK_M', '4': 'TXJ_M'}, 'relay')
add('D2', 'Device:D', '1N4148W (flyback)', FP['SOD123'], {'1': 'COIL_P', '2': 'COIL_N'}, 'relay')
R('R13', '1k', 'COIL_P', 'LED1_A', 'relay')
add('D10', 'Device:LED', 'green (relay on)', FP['LED'], {'1': 'COIL_N', '2': 'LED1_A'}, 'relay')
# v2 (2026-12-16): PULSE DRIVE. K1 holds only while the main Pico keeps TOGGLING GP2 (2-5 kHz, foreground loop only).
# GP2 stuck high/low, floating or unpowered -> C48 passes no edges -> R15 empties C49 -> QG decays.
# v2c: QG feeds a Schmitt buffer U5 (74LVC1G17) -> TXOK_M (clean logic). Through J3 3-4 it becomes TXEN_M, which drives
# the TX-inhibit pass switches DIRECTLY (silence the instant TXEN_M falls) and Q1 only through R73/C52 (tau 10 ms),
# so the transmitters are ALWAYS silent before K1 can release, whatever the MOSFET threshold spread (Codex v2b review).
# D15 (BAT54S) is a diode charge pump: pin1 GND -> pin3 PUMP_A clamps the falling edge, PUMP_A -> pin2 QG charges the hold node.
R('R14', '470', 'RELAY_DRV', 'PUMP_IN', 'relay')               # limits GPIO edge current into the pump
C('C48', '22nF', 'PUMP_IN', 'PUMP_A', 'relay')                 # v2b: 22n (was 100n): one stray edge lifts QG only ~0.5 V (Codex: 1.5 V)
add('D15', 'Diode:BAT54S', 'BAT54S (charge pump)', FP['SOT23'],
    {'1': 'GND', '2': 'QG', '3': 'PUMP_A'}, 'relay')
C('C49', '100nF', 'QG', 'GND', 'relay')                        # hold capacitor
R('R15', '220k', 'QG', 'GND', 'relay')                         # v2b: 220k + C49 100n: tau 22 ms (27 ms if GP2 frozen high)
add('U5', '74xGxx:74LVC1G17', '74LVC1G17 (Schmitt, pulse OK)', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering',
    {'1': None, '2': 'QG', '3': 'GND', '4': 'TXOK_M', '5': '3V3_M'}, 'relay', 'TI SN74LVC1G17QDBVRQ1 AEC-Q100 (LCSC C202202)')
C('C53', '100nF', '3V3_M', 'GND', 'relay')                     # U5 decoupling
# v2d (Codex v2c review): the supervisor U7 (TPS3824-33) forces TXEN_M low (Q7) when 3V3_M < 2.93 V, for ~200 ms after
# power-up, and if GP2 has had no edge for ~1.6 s (WDI). R77 1k lets Q7 win over U5's output.
R('R77', '1k', 'TXJ_M', 'TXEN_M', 'relay')
R('R72', '100k', 'TXEN_M', 'GND', 'relay')                     # J3 pole 2 open -> TXEN_M low -> silent + bypass
add('Q7', 'Transistor_FET:Q_NMOS_GSD', 'AO3400A', FP['SOT23'], {'1': 'RSTH_M', '2': 'GND', '3': 'TXEN_M'}, 'relay',
    'Alpha & Omega AO3400A (supervisor clamp on TXEN_M)')
add('U7', 'gateway:TPS3824-33', 'TPS3824-33 (supervisor + watchdog)', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering',
    {'5': '3V3_M', '2': 'GND', '4': 'WDI_M', '1': 'RSTN_M', '3': 'RSTH_M'}, 'relay', 'TI TPS3824-33DBVR (LCSC C85018)')
R('R78', '100k', 'RSTH_M', '3V3_M', 'relay')                   # works with a push-pull or an open-drain output option
R('R76', '470', 'RELAY_DRV', 'WDIS_M', 'relay')                # watchdog sees the same GP2 edges ... (v2f: 470 so LOW = 0.58 V with 2.2k)
# v2e (Codex v2d review): non-A TPS382x LATCH reset if WDI toggles while RESET is asserted. TI's fix: an N-FET in series
# with WDI, gate = active-low RESET (pin 1): off during reset -> WDI held static high by R82. Also no floating WDI.
# Final review 2026-12-17 (Codex): TPS3824 WDI needs edges faster than 100 ns/V. With the AO3400A (Coss ~75 pF) the
# 2.2k pull-up gave ~165 ns RC on the rising edge. BSS138BK: Coss ~6 pF, so RC ~ 2.2k x ~15 pF = ~35 ns. Same SOT-23 pinout.
add('Q9', 'Transistor_FET:Q_NMOS_GSD', 'BSS138BK', FP['SOT23'], {'1': 'RSTN_M', '2': 'WDIS_M', '3': 'WDI_M'}, 'relay',
    'Nexperia BSS138BK,215 AEC-Q101 (LCSC C282529) (WDI isolation during reset, TI SLVS165 7.3.4)')
R('R82', '2.2k', 'WDI_M', '3V3_M', 'relay')                    # v2f (Codex): WDI may draw 190 uA; 2.2k gives ~450 uA at VIH 2.31 V
C('C55', '100nF', '3V3_M', 'GND', 'relay')
# relay RELEASE DELAY, isolated by D17 so C52 can never back-feed TXEN_M (Codex v2c: it held ~1.65 V for ~20 ms)
add('D17', 'Diode:BAT54S', 'BAT54S (delay isolation, one diode used)', FP['SOT23'], {'1': 'TXEN_M', '3': 'QRA', '2': None}, 'relay')  # v2f: Schottky
R('R73', '1k', 'QRA', 'QR', 'relay')                            # v2f: QR ~ (3.27-0.25)*100/101 = 3.0 V (AO3400A spec point 2.5 V)
R('R75', '100k', 'QR', 'GND', 'relay')                          # discharge alone: tau 10 ms AFTER TXEN_M has fallen
C('C52', '100nF', 'QR', 'GND', 'relay')
add('Q1', 'Transistor_FET:Q_NMOS_GSD', 'AO3400A', FP['SOT23'], {'1': 'QR', '2': 'GND', '3': 'COIL_N'}, 'relay',
    'Alpha & Omega AO3400A (Vth 0.65-1.45 V, 48 mOhm at Vgs 2.5 V)')

# v2c: channel C (backup domain, on the TCM side) gets the SAME automatic inhibit from the backup Pico's own pulse
# (backup GP9, pin 12): no relay here, only its TX pass switch Q6. Backup not toggling -> C silent.
R('R70', '470', 'CPULSE_B', 'CPUMP_IN', 'cpulse')
C('C50', '22nF', 'CPUMP_IN', 'CPUMP_A', 'cpulse')
add('D16', 'Diode:BAT54S', 'BAT54S (charge pump C)', FP['SOT23'], {'1': 'GND', '2': 'QG_B', '3': 'CPUMP_A'}, 'cpulse')
C('C51', '100nF', 'QG_B', 'GND', 'cpulse')
R('R71', '220k', 'QG_B', 'GND', 'cpulse')
add('U6', '74xGxx:74LVC1G17', '74LVC1G17 (Schmitt, backup pulse OK)', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering',
    {'1': None, '2': 'QG_B', '3': 'GND', '4': 'TXOK_B', '5': '3V3_B'}, 'cpulse', 'TI SN74LVC1G17QDBVRQ1 AEC-Q100 (LCSC C202202)')
R('R79', '1k', 'TXOK_B', 'TXEN_B', 'cpulse')
R('R74', '100k', 'TXEN_B', 'GND', 'cpulse')                     # v2d: TXEN_B pull-down (Codex)
add('Q8', 'Transistor_FET:Q_NMOS_GSD', 'AO3400A', FP['SOT23'], {'1': 'RSTH_B', '2': 'GND', '3': 'TXEN_B'}, 'cpulse',
    'Alpha & Omega AO3400A (supervisor clamp on TXEN_B)')
add('U8', 'gateway:TPS3824-33', 'TPS3824-33 (backup supervisor + watchdog)', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering',
    {'5': '3V3_B', '2': 'GND', '4': 'WDI_B', '1': 'RSTN_B', '3': 'RSTH_B'}, 'cpulse', 'TI TPS3824-33DBVR (LCSC C85018)')
R('R80', '100k', 'RSTH_B', '3V3_B', 'cpulse')
R('R81', '470', 'CPULSE_B', 'WDIS_B', 'cpulse')
add('Q10', 'Transistor_FET:Q_NMOS_GSD', 'BSS138BK', FP['SOT23'], {'1': 'RSTN_B', '2': 'WDIS_B', '3': 'WDI_B'}, 'cpulse',
    'Nexperia BSS138BK,215 AEC-Q101 (LCSC C282529) (WDI isolation during reset, TI SLVS165 7.3.4)')
R('R83', '2.2k', 'WDI_B', '3V3_B', 'cpulse')
C('C56', '100nF', '3V3_B', 'GND', 'cpulse')
C('C54', '100nF', '3V3_B', 'GND', 'cpulse')

# ------------------------------------------------------------------ CONNECTORS
add('J2', 'Connector_Generic:Conn_01x05', 'X1 CABLE (car H/L, TCM H/L, GND)', FP['T5'],
    # *J = connector side of the ESD net ties (flow-through ESD, v2f-P)
    {'1': 'CAR_HJ', '2': 'CAR_LJ', '3': 'TCM_HJ', '4': 'TCM_LJ', '5': 'GND'}, 'conn', 'Phoenix MSTB 2,5/5-GF-5,08 (1776537) + MSTB 2,5/5-STF-5,08 plug (1778014)')
add('J4', 'Connector_Generic:Conn_01x03', 'CAN D expansion (H, L, GND)', FP['T3'],
    {'1': 'D_HJ', '2': 'D_LJ', '3': 'GND'}, 'conn', 'Phoenix MSTB 2,5/3-GF-5,08 (1776511) + MSTB 2,5/3-STF-5,08 plug (1777992)')
for i, xy in enumerate(('H1', 'H2', 'H3', 'H4')):
    add(xy, 'Mechanical:MountingHole', 'M3', FP['HOLE'], {}, 'mech')
# Final review 2026-12-17: the Picos sit in sockets, held only by header friction. Under a dash that is a vibration
# risk, so the carrier now has holes under each Pico's own four 2.1 mm mounting holes (11.4 x 47 mm pattern).
# Fit M2 standoffs whose height matches the socket stack (measure: female header + Pico pin plastic, ~11 mm).
for i in range(8):
    add(f'H{5 + i}', 'Mechanical:MountingHole', 'M2 (Pico hold-down)', 'MountingHole:MountingHole_2.2mm_M2', {}, 'mech')

# ------------------------------------------------------------------ CAN CHANNELS (MCP2518FD + TJA1051T/3)
# Changed 2026-12-12 (owner): the MCP251863 (controller + transceiver in one SSOP-28) had too little stock.
# Each channel is now the same CAN-FD controller as a separate chip, MCP2518FDT-E/SL (SOIC-14), plus an
# NXP TJA1051T/3 transceiver (SOIC-8). Pinouts checked against DS20006027B Table 1-1 and the TJA1051 data sheet:
#   MCP2518FD SOIC-14: 1 TXCAN, 2 RXCAN, 3 CLKO/SOF, 4 nINT, 5 OSC2, 6 OSC1, 7 VSS, 8 nINT1/GPIO1,
#                      9 nINT0/GPIO0/XSTBY, 10 SCK, 11 SDI, 12 SDO, 13 nCS, 14 VDD
#   TJA1051T/3 SO8:    1 TXD, 2 GND, 3 VCC (5 V), 4 RXD, 5 VIO (3.3 V logic), 6 CANL, 7 CANH,
#                      8 S (HIGH = Silent: transmitter off; internal pull-DOWN, so our 10k pull-up makes "floating" = silent)
# channel: (letter, domain, H net, L net, CS, INT, STBY(->S), SCK, MOSI, MISO, termination default)
CHANNELS = [
    ('A', 'M', 'CAR_H', 'CAR_L', 'CS_A', 'INT_A', 'STBY_A', 'SCK0_M', 'MOSI0_M', 'MISO0_M', 'OFF'),
    ('B', 'M', 'B_H', 'B_L', 'CS_B', 'INT_B', 'STBY_B', 'SCK1_M', 'MOSI1_M', 'MISO1_M', 'ON'),
    ('C', 'B', 'TCM_H', 'TCM_L', 'CS_C', 'INT_C', 'STBY_C', 'SCK0_B', 'MOSI0_B', 'MISO0_B', 'OFF'),
    ('D', 'M', 'D_H', 'D_L', 'CS_D', 'INT_D', 'STBY_D', 'SCK0_M', 'MOSI0_M', 'MISO0_M', 'user'),
]
n = {'U': 10, 'C': 20, 'R': 30, 'Y': 1, 'E': 1, 'SW': 1}
for (ch, dom, H, L, cs, it, sb, sck, mosi, miso, term) in CHANNELS:
    g = f'can_{ch}'
    v3, v5 = f'3V3_{dom}', f'5V_{dom}'
    u = f'U{n["U"]}'                                  # controller U10..U13
    t = f'U{n["U"] + 10}'; n['U'] += 1                # transceiver U20..U23
    add(u, 'Interface_CAN_LIN:MCP2517FD-xSL', f'MCP2518FDT-E/SLVAO (CAN {ch})', FP['SOIC14'], {
        '14': v3, '7': 'GND',
        '13': cs, '10': sck, '11': mosi, '12': miso, '4': it,
        '1': f'TX_{ch}', '2': f'RX_{ch}',
        '6': f'OSC1_{ch}', '5': f'OSC2_{ch}',
        '3': None, '8': None, '9': None,      # CLKO, nINT1, nINT0/XSTBY unused (S is driven by the Pico)
    }, g, 'Microchip MCP2518FDT-E/SLVAO automotive (SOIC-14; LCSC C5122743; DS20006027B). KiCad symbol MCP2517FD-xSL: identical pinout')
    add(t, 'Interface_CAN_LIN:TJA1051T-3', f'TJA1051T/3 (CAN {ch})', FP['SOIC8'], {
        '1': f'TX_{ch}', '2': 'GND', '3': v5, '4': f'RX_{ch}', '5': v3,
        '6': L, '7': H, '8': sb,
    }, g, 'NXP TJA1051T/3/1J (SO8; LCSC C38695). VIO = 3.3 V logic, VCC = 5 V, S HIGH = silent')
    # decoupling: 100nF at MCP VDD, 100nF at TJA VIO, 100nF + 10uF at TJA VCC
    for val, net in (('100nF', v3), ('100nF', v3), ('100nF', v5), ('10uF 25V', v5)):
        C(f'C{n["C"]}', val, net, 'GND', g); n['C'] += 1
    y = f'Y{n["Y"]}'; n['Y'] += 1
    add(y, 'Device:Crystal_GND24', '40MHz ABM8G CL18', FP['XTAL'],
        {'1': f'OSC1_{ch}', '3': f'OSC2_{ch}', '2': 'GND', '4': 'GND'}, g, 'Abracon ABM8G-40.000MHZ-18-D2Y-T (Microchip AN4560 tested; pads 1/3 xtal, 2/4 GND)')
    for osc in (f'OSC1_{ch}', f'OSC2_{ch}'):
        C(f'C{n["C"]}', '18pF C0G', osc, 'GND', g); n['C'] += 1
    R(f'R{n["R"]}', '10k', it, v3, g); n['R'] += 1          # INT pull-up
    R(f'R{n["R"]}', '10k', cs, v3, g); n['R'] += 1          # CS pull-up (deselected while Pico boots)
    if ch in ('A', 'B', 'C'):                                # one MISO pull-up per SPI bus (A and D share SPI0)
        R(f'R{n["R"]}', '10k', miso, v3, g); n['R'] += 1
    e = f'E{n["E"]}'; n['E'] += 1
    # v2f-P final review (Codex): FLOW-THROUGH ESD for every line that leaves the board (A at J2-1/2, C at J2-3/4,
    # D at J4-1/2): connector -> ESD pad -> net tie -> rest of the board, on short locked tracks (build_pcb esd_flow).
    # Channel B never leaves the board, so its ESD stays on the internal net.
    eh, el = (f'{H}J', f'{L}J') if ch in ('A', 'C', 'D') else (H, L)
    if ch in ('A', 'C', 'D'):
        for k, (net_in, net) in enumerate(((eh, H), (el, L))):
            # 0R link (not a KiCad net tie: the router dropped vias against a net tie's internal copper)
            R(f'R{ {"A": 90, "C": 92, "D": 94}[ch] + k}', '0R', net_in, net, 'nettie')
    add(e, 'gateway:CAN_ESD_SOT23', 'PESD2CAN24LT-Q (Nexperia)', FP['SOT23'], {'1': eh, '2': el, '3': 'GND'}, g,
        'Nexperia PESD2CAN24LT-QR AEC-Q101 (LCSC C41956256). Pin 1 CANH, 2 CANL, 3 GND. (TI ESD2CAN24DBZRQ1 had no stock.)')
    sw = f'SW{n["SW"]}'; n['SW'] += 1
    add(sw, 'Switch:SW_DIP_x02', f'TERM {ch} (default {term})', FP['DIP2'],
        {'1': H, '4': f'TH_{ch}', '2': L, '3': f'TL_{ch}'}, g, 'CTS 206-2ST (gold, sealed; DigiKey CT2062ST-ND); both poles = termination')
    R(f'R{n["R"]}', '60.4 1%', f'TH_{ch}', f'TM_{ch}', g); n['R'] += 1
    R(f'R{n["R"]}', '60.4 1%', f'TM_{ch}', f'TL_{ch}', g); n['R'] += 1
    C(f'C{n["C"]}', '4.7nF', f'TM_{ch}', 'GND', g); n['C'] += 1

# ================================================================== REVIEW CHANGES (3-way review, owner OK 2026-12-12)
# A. STBY pull-ups: a Pico in reset (pins floating or pulled down) must leave its transceiver in STANDBY (silent).
#    The CAN controller does not reset with the Pico, so without this a reset Pico could leave frames going out.
#    (With the TJA1051 the pin is S: HIGH = silent; its internal pull-down would otherwise mean "transmit allowed".)
for i, (ch, dom) in enumerate((('A', 'M'), ('B', 'M'), ('C', 'B'), ('D', 'M'))):
    # v2: 4.7k (was 10k). The TJA1051 S pull-down is ~20-50k (NXP forum figure, unverified), so 10k could leave S
    # only ~2.2 V, near VIH; 4.7k gives >= 2.6 V. A GPIO holding S low then sinks only 0.7 mA.
    R(f'R{50 + i}', '4.7k', f'STBY_{ch}', f'3V3_{dom}', f'can_{ch}')

# C. v2 (2026-12-16, owner: add it, all automatic): HARDWARE TRANSMIT INHIBIT tied to the relay pulse.
#    Each main-domain transceiver's S pin (A car side, B relay side, D expansion) reaches its Pico GPIO only through
#    an N-MOSFET pass switch whose gate is the pump hold node QG. Pulses stop -> QG decays -> the switch opens ->
#    the 4.7k pull-up forces S HIGH = SILENT, even if the frozen main Pico is still driving its STBY pin LOW.
#    Source = Pico side, drain = S side: the body diode blocks a LOW GPIO from pulling S down when the switch is off.
#    v2c: channel C uses the backup Pico's own pulse (CPULSE_B -> pump -> U6 -> TXEN_B -> Q6), see the relay section.
for q, ch, en in (('Q3', 'A', 'TXEN_M'), ('Q4', 'B', 'TXEN_M'), ('Q5', 'D', 'TXEN_M'), ('Q6', 'C', 'TXEN_B')):
    add(q, 'Transistor_FET:Q_NMOS_GSD', 'AO3400A', FP['SOT23'], {'1': en, '2': f'STBYG_{ch}', '3': f'STBY_{ch}'},
        f'can_{ch}', 'Alpha & Omega AO3400A (TX-inhibit pass switch, gate = Schmitt pulse-OK TXEN)')

# B. Backup -> main reset, OPEN-DRAIN ONLY, all parts DNP on v1 (pads only). Never a direct GPIO -> RUN:
#    with F2 out the unpowered backup's pin would clamp RUN low and hold the main in reset.
#    Unpowered backup = Q2 off = main untouched. Main held in reset = GP2 stops toggling = the v2 pulse drive drops K1.
#    R16 (8.2k) keeps the GPIO low on RP2350 A2 (erratum E9). FIT ALL FOUR TOGETHER or none.
R('R16', '8.2k (DNP)', 'RSTCMD_B', 'GND', 'reset', dnp=True)
R('R17', '4.7k (DNP)', 'RSTCMD_B', 'RSTQB', 'reset', dnp=True)
R('R18', '10k (DNP)', 'RSTQB', 'GND', 'reset', dnp=True)
add('Q2', 'Transistor_BJT:Q_NPN_BEC', 'MMBT3904 (DNP)', FP['SOT23'], {'1': 'RSTQB', '2': 'GND', '3': 'RUN_M'}, 'reset',
    'DNP on v1: open-drain backup->main RUN reset', dnp=True)

# C. "6MT FITTED" strap: one DIP pole per Pico (separate poles, so neither Pico's pull-up reaches the other domain).
#    OFF (open) = pulled high = AUTOMATIC still fitted = the backup must never send stand-in frames. ON = 6MT fitted.
#    A broken wire or missing switch reads as "AT fitted", the safe state.
add('SW5', 'Switch:SW_DIP_x02', '6MT FITTED (OFF = AT fitted)', FP['DIP2'],
    {'1': 'STRAPS_M', '4': 'GND', '2': 'STRAPS_B', '3': 'GND'}, 'strap', 'CTS 206-2ST (gold, sealed); pole 1 main, pole 2 backup')
R('R19', '10k', 'STRAP_M', '3V3_M', 'strap')
R('R20', '1k', 'STRAP_M', 'STRAPS_M', 'strap')
R('R21', '10k', 'STRAP_B', '3V3_B', 'strap')
R('R22', '1k', 'STRAP_B', 'STRAPS_B', 'strap')

# D. Two spare 12 V-tolerant inputs (12 V = active), read by BOTH Picos through separate dividers and clamps.
#    22k / 6.8k: 12 V -> 2.83 V, 9 V -> 2.13 V (>= 2.0 V VIH), 14.4 V -> clamped. 6.8k <= 8.2k keeps the pin E9-safe.
add('J7', 'Connector_Generic:Conn_01x03', 'SPARE 12V INPUTS (IN1, IN2, GND)', FP['T3'],
    {'1': 'IN1_12V', '2': 'IN2_12V', '3': 'GND'}, 'inputs', 'Phoenix MSTB 2,5/3-GF-5,08 (1776511) + MSTB 2,5/3-STF-5,08 plug (1777992)')
k = 60
for j, inp in enumerate(('IN1', 'IN2')):
    for dom in ('M', 'B'):
        node = f'{inp}_{dom}'
        R(f'R{k}', '22k', f'{inp}_12V', node, 'inputs'); k += 1
        R(f'R{k}', '6.8k', node, 'GND', 'inputs'); k += 1
        C(f'C{9 + 2 * j + (dom == "B")}', '100nF', node, 'GND', 'inputs')
        add(f'D{11 + 2 * j + (dom == "B")}', 'Diode:BAT54S', 'BAT54S (clamp)', FP['SOT23'],
            {'1': 'GND', '2': f'3V3_{dom}', '3': node}, 'inputs')

# ================================================================== v2f-P TEST POINTS (owner: build v2f-P, 2026-12-17)
# Same 19 signals and numbering as Codex's Gateway-v2f-Probe (TP01-14 from B2, TP15-19 Claude's extras), but as real
# footprints so the router wires them and every rebuild keeps them. 1.5 mm F.Cu pads, mask opening, NO paste, not in BOM/CPL.
TESTPOINTS = [('TP01', 'RELAY_DRV', 'CMD'), ('TP02', 'COIL_P', 'K+'), ('TP03', 'COIL_N', 'K-'), ('TP04', 'RUN_M', 'RUN'),
              ('TP05', 'ALIVE_M', 'ALIVE'), ('TP06', 'GND', 'GND'), ('TP07', '3V3_M', '3V3M'), ('TP08', '3V3_B', '3V3B'),
              ('TP09', 'HBTX_M', 'TXM'), ('TP10', 'HBTX_B', 'TXB'), ('TP11', 'GND', 'GND'), ('TP12', 'GND', 'GND'),
              ('TP13', 'QG', 'QG'), ('TP14', 'PUMP_A', 'PA'), ('TP15', 'TXEN_M', 'ENM'), ('TP16', 'QR', 'QR'),
              ('TP17', 'QG_B', 'QGB'), ('TP18', 'TXEN_B', 'ENB'), ('TP19', 'RSTH_M', 'RSTM')]
for ref, net, mark in TESTPOINTS:
    add(ref, 'Connector:TestPoint', mark, 'TestPoint:TestPoint_Pad_D1.5mm', {'1': net}, 'testpoints', 'bare pad, not assembled')
