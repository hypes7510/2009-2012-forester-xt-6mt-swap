"""Gateway carrier board v1: the ONE source of truth for every part and every connection.

Every pin of every symbol must be listed here (net name, or None = deliberately not connected).
build_sch.py turns this into a KiCad schematic; checks.py verifies it against CARRIER-BOARD-SPEC.md.
"""

FP = {
    'R': 'Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder',
    'C': 'Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder',
    'C1206': 'Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder',
    'CP': 'Capacitor_SMD:CP_Elec_8x10',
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
    'T2': 'Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_2-G-5,08_1x02_P5.08mm_Horizontal',
    'T3': 'Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_3-G-5,08_1x03_P5.08mm_Horizontal',
    'T5': 'Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_5-G-5,08_1x05_P5.08mm_Horizontal',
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
    {'1': 'VIN12', '2': 'GND'}, 'power', 'Phoenix MSTBA 2,5/2-G-5,08 + plug')
for dom, f, d, cb, ci, u, ds, co in (('M', 'F1', 'D1', 'C1', 'C2', 'U1', 'D3', 'C3'),
                                     ('B', 'F2', 'D4', 'C4', 'C5', 'U2', 'D5', 'C6')):
    add(f, 'Device:Fuse', '1A mini blade' + (' (REMOVABLE: out until backup proven)' if dom == 'B' else ''),
        FP['FUSE'], {'1': 'VIN12', '2': f'V12_{dom}'}, 'power', 'Keystone 3568 + 1 A mini blade')
    add(d, 'Device:D', 'SMCJ24A (TVS, unidirectional)', FP['SMC'],
        {'1': f'V12_{dom}', '2': 'GND'}, 'power', 'Vishay SMCJ24A')
    add(cb, 'Device:C_Polarized', '47uF 50V', FP['CP'], {'1': f'V12_{dom}', '2': 'GND'}, 'power')
    C(ci, '1uF 50V X7R', f'V12_{dom}', 'GND', 'power', fp='C1206')
    add(u, 'gateway:Pololu_D36V28F5', 'Pololu D36V28F5 (socket)', FP['POLOLU'],
        {'1': None, '2': f'V12_{dom}', '3': 'GND', '4': 'GND', '5': f'5V_{dom}', '6': None},
        'power', 'Pololu #3782 + 1x5 + 1x1 female headers')
    C(co, '10uF 25V X7R', f'5V_{dom}', 'GND', 'power')
    add(ds, 'Device:D_Schottky', 'SS14', FP['SMA'], {'1': f'VSYS_{dom}', '2': f'5V_{dom}'}, 'power')

# power flags (tell ERC these nets are driven)
for i, net in enumerate(('VIN12', 'V12_M', 'V12_B', 'VSYS_M', 'VSYS_B', 'GND'), start=1):
    add(f'#FLG0{i}', 'power:PWR_FLAG', 'PWR_FLAG', '', {'1': net}, 'flags')

# ------------------------------------------------------------------ PICOS
PICO_FREE = dict.fromkeys(['30', '35', '37', '40'])  # RUN, ADC_VREF, 3V3_EN, VBUS not used
GNDS = {p: 'GND' for p in ('3', '8', '13', '18', '23', '28', '33', '38')}
main = {
    '1': 'HBTX_M', '2': 'HBRX_M', '4': 'RELAY_DRV', '5': 'LED_M', '6': 'ALIVE_M',
    '7': 'GP5_M', '9': 'GP6_M',                               # spare, on J6
    '10': 'STRAP_M', '11': 'IN1_M', '12': 'IN2_M',            # GP7 6MT strap, GP8/GP9 12 V inputs (review 2026-12-12)
    '14': 'STBY_B', '15': 'INT_B', '16': 'MISO1_M', '17': 'CS_B', '19': 'SCK1_M', '20': 'MOSI1_M',
    '21': 'MISO0_M', '22': 'CS_A', '24': 'SCK0_M', '25': 'MOSI0_M', '26': 'INT_A', '27': 'STBY_A',
    '29': 'CS_D', '31': 'SENSE_M', '32': 'INT_D', '34': 'STBY_D',
    '36': '3V3_M', '39': 'VSYS_M',
}
main.update(GNDS)
main.update(PICO_FREE)
main['30'] = 'RUN_M'   # RUN: only the DNP open-drain reset from the backup (Q2) may pull it
add('U3', 'MCU_Module:RaspberryPi_Pico', 'MAIN Pico 2 (socket)', FP['PICO'], main, 'pico_main',
    'Raspberry Pi Pico 2 + 2x 1x20 female headers')

backup = {
    '1': 'HBTX_B', '2': 'HBRX_B', '5': 'LED_B', '6': 'ALIVE_B', '7': 'RLYCMD_B',
    '21': 'MISO0_B', '22': 'CS_C', '24': 'SCK0_B', '25': 'MOSI0_B', '26': 'INT_C', '27': 'STBY_C',
    '31': 'SENSE_B', '36': '3V3_B', '39': 'VSYS_B',
    '4': 'RSTCMD_B',                                          # GP2: drives the DNP open-drain reset of the main
    '9': 'STRAP_B', '10': 'IN1_B', '11': 'IN2_B',             # GP6 6MT strap, GP7/GP8 12 V inputs
}
for p in ('12', '14', '15', '16', '17', '19', '20', '29', '32', '34'):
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
add('K1', 'gateway:TQ2-4.5V', 'TQ2-4.5V', FP['RELAY'],
    {'1': 'COIL_P', '10': 'COIL_N',
     '3': 'TCM_H', '2': 'CAR_H', '4': 'B_H',     # pole 1: COM / NC / NO
     '8': 'TCM_L', '9': 'CAR_L', '7': 'B_L',     # pole 2: COM / NC / NO
     '5': None, '6': None}, 'relay', 'Panasonic TQ2-4.5V (ATQ20x, single side stable)')
add('J3', 'Connector_Generic:Conn_01x02', 'FORCE BYPASS sw (closed = normal)', FP['H2'],
    {'1': '5V_M', '2': 'COIL_P'}, 'relay')
add('D2', 'Device:D', '1N4148W (flyback)', FP['SOD123'], {'1': 'COIL_P', '2': 'COIL_N'}, 'relay')
R('R13', '1k', 'COIL_P', 'LED1_A', 'relay')
add('D10', 'Device:LED', 'green (relay on)', FP['LED'], {'1': 'COIL_N', '2': 'LED1_A'}, 'relay')
add('Q1', 'Transistor_BJT:Q_NPN_BEC', 'MMBT3904', FP['SOT23'], {'1': 'QB', '2': 'GND', '3': 'COIL_N'}, 'relay')
R('R14', '680', 'RELAY_DRV', 'QB', 'relay')
R('R15', '2.2k', 'QB', 'GND', 'relay')

# ------------------------------------------------------------------ CONNECTORS
add('J2', 'Connector_Generic:Conn_01x05', 'X1 CABLE (car H/L, TCM H/L, GND)', FP['T5'],
    {'1': 'CAR_H', '2': 'CAR_L', '3': 'TCM_H', '4': 'TCM_L', '5': 'GND'}, 'conn', 'Phoenix MSTBA 2,5/5-G-5,08 + plug')
add('J4', 'Connector_Generic:Conn_01x03', 'CAN D expansion (H, L, GND)', FP['T3'],
    {'1': 'D_H', '2': 'D_L', '3': 'GND'}, 'conn', 'Phoenix MSTBA 2,5/3-G-5,08 + plug')
for i, xy in enumerate(('H1', 'H2', 'H3', 'H4')):
    add(xy, 'Mechanical:MountingHole', 'M3', FP['HOLE'], {}, 'mech')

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
    add(u, 'Interface_CAN_LIN:MCP2517FD-xSL', f'MCP2518FDT-E/SL (CAN {ch})', FP['SOIC14'], {
        '14': v3, '7': 'GND',
        '13': cs, '10': sck, '11': mosi, '12': miso, '4': it,
        '1': f'TX_{ch}', '2': f'RX_{ch}',
        '6': f'OSC1_{ch}', '5': f'OSC2_{ch}',
        '3': None, '8': None, '9': None,      # CLKO, nINT1, nINT0/XSTBY unused (S is driven by the Pico)
    }, g, 'Microchip MCP2518FDT-E/SL (SOIC-14; LCSC C626758; DS20006027B). KiCad symbol MCP2517FD-xSL: identical pinout')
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
    add(e, 'gateway:CAN_ESD_SOT23', 'ESD2CAN24-Q1 (DBZ)', FP['SOT23'], {'1': H, '2': L, '3': 'GND'}, g,
        'TI ESD2CAN24QDBZRQ1 (3 pF); alt Nexperia PESD2CAN24LT-Q (25 pF). Pin 1 CANH, 2 CANL, 3 GND on both')
    sw = f'SW{n["SW"]}'; n['SW'] += 1
    add(sw, 'Switch:SW_DIP_x02', f'TERM {ch} (default {term})', FP['DIP2'],
        {'1': H, '4': f'TH_{ch}', '2': L, '3': f'TL_{ch}'}, g, '2-pole DIP switch, both poles = termination')
    R(f'R{n["R"]}', '60.4 1%', f'TH_{ch}', f'TM_{ch}', g); n['R'] += 1
    R(f'R{n["R"]}', '60.4 1%', f'TM_{ch}', f'TL_{ch}', g); n['R'] += 1
    C(f'C{n["C"]}', '4.7nF', f'TM_{ch}', 'GND', g); n['C'] += 1

# ================================================================== REVIEW CHANGES (3-way review, owner OK 2026-12-12)
# A. STBY pull-ups: a Pico in reset (pins floating or pulled down) must leave its transceiver in STANDBY (silent).
#    The CAN controller does not reset with the Pico, so without this a reset Pico could leave frames going out.
#    (With the TJA1051 the pin is S: HIGH = silent; its internal pull-down would otherwise mean "transmit allowed".)
for i, (ch, dom) in enumerate((('A', 'M'), ('B', 'M'), ('C', 'B'), ('D', 'M'))):
    R(f'R{50 + i}', '10k', f'STBY_{ch}', f'3V3_{dom}', f'can_{ch}')

# B. Backup -> main reset, OPEN-DRAIN ONLY, all parts DNP on v1 (pads only). Never a direct GPIO -> RUN:
#    with F2 out the unpowered backup's pin would clamp RUN low and hold the main in reset.
#    Unpowered backup = Q2 off = main untouched. Main held in reset = RELAY_DRV floats = R15 drops K1.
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
    {'1': 'STRAPS_M', '4': 'GND', '2': 'STRAPS_B', '3': 'GND'}, 'strap', '2-pole DIP; pole 1 main, pole 2 backup')
R('R19', '10k', 'STRAP_M', '3V3_M', 'strap')
R('R20', '1k', 'STRAP_M', 'STRAPS_M', 'strap')
R('R21', '10k', 'STRAP_B', '3V3_B', 'strap')
R('R22', '1k', 'STRAP_B', 'STRAPS_B', 'strap')

# D. Two spare 12 V-tolerant inputs (12 V = active), read by BOTH Picos through separate dividers and clamps.
#    22k / 6.8k: 12 V -> 2.83 V, 9 V -> 2.13 V (>= 2.0 V VIH), 14.4 V -> clamped. 6.8k <= 8.2k keeps the pin E9-safe.
add('J7', 'Connector_Generic:Conn_01x03', 'SPARE 12V INPUTS (IN1, IN2, GND)', FP['T3'],
    {'1': 'IN1_12V', '2': 'IN2_12V', '3': 'GND'}, 'inputs', 'Phoenix MSTBA 2,5/3-G-5,08 + plug')
k = 60
for j, inp in enumerate(('IN1', 'IN2')):
    for dom in ('M', 'B'):
        node = f'{inp}_{dom}'
        R(f'R{k}', '22k', f'{inp}_12V', node, 'inputs'); k += 1
        R(f'R{k}', '6.8k', node, 'GND', 'inputs'); k += 1
        C(f'C{9 + 2 * j + (dom == "B")}', '100nF', node, 'GND', 'inputs')
        add(f'D{11 + 2 * j + (dom == "B")}', 'Diode:BAT54S', 'BAT54S (clamp)', FP['SOT23'],
            {'1': 'GND', '2': f'3V3_{dom}', '3': node}, 'inputs')
