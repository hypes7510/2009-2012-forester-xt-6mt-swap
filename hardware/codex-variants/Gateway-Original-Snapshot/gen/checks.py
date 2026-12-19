"""Independent checks on KiCad's EXPORTED netlist (out/gateway_carrier.net).

1. Round-trip: every pin in the exported netlist is on the net design.py says (catches generator/label mistakes).
2. Spec: critical connections typed in again from CARRIER-BOARD-SPEC.md (not copied from design.py).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import design

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
txt = open(os.path.join(PROJ, 'out', 'gateway_carrier.net'), encoding='utf-8').read()

pin_net = {}
for m in re.finditer(r'\(net \(code "?\d+"?\) \(name "([^"]*)"\)(.*?)\n\s*\)', txt, re.S):
    name = m.group(1).lstrip('/')
    for nm in re.finditer(r'\(node \(ref "([^"]+)"\) \(pin "([^"]+)"\)', m.group(2)):
        pin_net[(nm.group(1), nm.group(2))] = name
if not pin_net:  # multi-line node format fallback
    for m in re.finditer(r'\(net\s+\(code "?\d+"?\)\s+\(name "([^"]*)"\)(.*?)\)\s*\)\s*(?=\(net|\)\s*\)\s*$)', txt, re.S):
        name = m.group(1).lstrip('/')
        for nm in re.finditer(r'\(ref "([^"]+)"\)\s*\(pin "([^"]+)"\)', m.group(2)):
            pin_net[(nm.group(1), nm.group(2))] = name

errors = []
# ---------------- 1. round trip
for c in design.comps:
    if c['ref'].startswith('#'):
        continue
    for p, n in c['pins'].items():
        got = pin_net.get((c['ref'], p))
        if n is None:
            if got and not got.startswith('unconnected-'):
                errors.append(f"{c['ref']}.{p} should be unconnected but is on {got}")
        elif got != n:
            errors.append(f"{c['ref']}.{p} expected {n}, KiCad has {got}")
print(f'round-trip: {len(pin_net)} pin entries checked')

# ---------------- 2. spec assertions (typed from CARRIER-BOARD-SPEC.md)
spec = {
    # main Pico U3 (spec "Main Pico" table)
    ('U3', '1'): 'HBTX_M', ('U3', '2'): 'HBRX_M', ('U3', '4'): 'RELAY_DRV', ('U3', '5'): 'LED_M', ('U3', '6'): 'ALIVE_M',
    ('U3', '14'): 'STBY_B', ('U3', '15'): 'INT_B', ('U3', '16'): 'MISO1_M', ('U3', '17'): 'CS_B', ('U3', '19'): 'SCK1_M',
    ('U3', '20'): 'MOSI1_M', ('U3', '21'): 'MISO0_M', ('U3', '22'): 'CS_A', ('U3', '24'): 'SCK0_M', ('U3', '25'): 'MOSI0_M',
    ('U3', '26'): 'INT_A', ('U3', '27'): 'STBY_A', ('U3', '29'): 'CS_D', ('U3', '31'): 'SENSE_M', ('U3', '32'): 'INT_D',
    ('U3', '34'): 'STBY_D', ('U3', '36'): '3V3_M', ('U3', '39'): 'VSYS_M', ('U3', '38'): 'GND', ('U3', '3'): 'GND',
    # backup Pico U4
    ('U4', '1'): 'HBTX_B', ('U4', '2'): 'HBRX_B', ('U4', '5'): 'LED_B', ('U4', '6'): 'ALIVE_B', ('U4', '7'): 'RLYCMD_B',
    ('U4', '21'): 'MISO0_B', ('U4', '22'): 'CS_C', ('U4', '24'): 'SCK0_B', ('U4', '25'): 'MOSI0_B', ('U4', '26'): 'INT_C',
    ('U4', '27'): 'STBY_C', ('U4', '31'): 'SENSE_B', ('U4', '36'): '3V3_B', ('U4', '39'): 'VSYS_B',
    # relay K1 (Panasonic: 1 coil+, 10 coil-, 3/2/4 COM/NC/NO, 8/9/7 COM/NC/NO)
    ('K1', '1'): 'COIL_P', ('K1', '10'): 'COIL_N', ('K1', '3'): 'TCM_H', ('K1', '2'): 'CAR_H', ('K1', '4'): 'B_H',
    ('K1', '8'): 'TCM_L', ('K1', '9'): 'CAR_L', ('K1', '7'): 'B_L',
    # X1 cable J2: 1 CAR_H, 2 CAR_L, 3 TCM_H, 4 TCM_L, 5 GND
    ('J2', '1'): 'CAR_H', ('J2', '2'): 'CAR_L', ('J2', '3'): 'TCM_H', ('J2', '4'): 'TCM_L', ('J2', '5'): 'GND',
    ('J1', '1'): 'VIN12', ('J1', '2'): 'GND',
    # power: fuses, TVS cathode on the 12 V side, regulators, Schottky into VSYS
    ('F1', '1'): 'VIN12', ('F1', '2'): 'V12_M', ('F2', '1'): 'VIN12', ('F2', '2'): 'V12_B',
    ('D1', '1'): 'V12_M', ('D1', '2'): 'GND', ('D4', '1'): 'V12_B', ('D4', '2'): 'GND',
    ('U1', '2'): 'V12_M', ('U1', '5'): '5V_M', ('U1', '3'): 'GND', ('U2', '2'): 'V12_B', ('U2', '5'): '5V_B',
    ('D3', '2'): '5V_M', ('D3', '1'): 'VSYS_M', ('D5', '2'): '5V_B', ('D5', '1'): 'VSYS_B',
    # relay drive
    ('J3', '1'): '5V_M', ('J3', '2'): 'COIL_P', ('D2', '1'): 'COIL_P', ('D2', '2'): 'COIL_N',
    ('Q1', '3'): 'COIL_N', ('Q1', '2'): 'GND', ('Q1', '1'): 'QB',
    # CAN channels (spec "CAN chip change"): MCP2518FD SOIC-14 per DS20006027B Table 1-1
    #   1 TXCAN, 2 RXCAN, 4 nINT, 5 OSC2, 6 OSC1, 7 VSS, 10 SCK, 11 SDI, 12 SDO, 13 nCS, 14 VDD
    # TJA1051T/3 SO8 per NXP data sheet Table 3: 1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO, 6 CANL, 7 CANH, 8 S
    ('U10', '14'): '3V3_M', ('U10', '7'): 'GND', ('U10', '1'): 'TX_A', ('U10', '2'): 'RX_A', ('U10', '4'): 'INT_A',
    ('U10', '13'): 'CS_A', ('U10', '12'): 'MISO0_M', ('U10', '11'): 'MOSI0_M', ('U10', '10'): 'SCK0_M',
    ('U10', '6'): 'OSC1_A', ('U10', '5'): 'OSC2_A',
    ('U20', '1'): 'TX_A', ('U20', '4'): 'RX_A', ('U20', '3'): '5V_M', ('U20', '5'): '3V3_M', ('U20', '2'): 'GND',
    ('U20', '7'): 'CAR_H', ('U20', '6'): 'CAR_L', ('U20', '8'): 'STBY_A',
    ('U11', '10'): 'SCK1_M', ('U11', '13'): 'CS_B', ('U11', '12'): 'MISO1_M', ('U11', '14'): '3V3_M',
    ('U21', '7'): 'B_H', ('U21', '6'): 'B_L', ('U21', '3'): '5V_M', ('U21', '8'): 'STBY_B',
    ('U12', '14'): '3V3_B', ('U12', '13'): 'CS_C', ('U12', '10'): 'SCK0_B', ('U12', '12'): 'MISO0_B',
    ('U22', '7'): 'TCM_H', ('U22', '6'): 'TCM_L', ('U22', '3'): '5V_B', ('U22', '5'): '3V3_B', ('U22', '8'): 'STBY_C',
    ('U13', '13'): 'CS_D', ('U13', '10'): 'SCK0_M', ('U13', '12'): 'MISO0_M', ('U13', '14'): '3V3_M',
    ('U23', '7'): 'D_H', ('U23', '6'): 'D_L', ('U23', '3'): '5V_M', ('U23', '8'): 'STBY_D',
    ('J4', '1'): 'D_H', ('J4', '2'): 'D_L', ('J4', '3'): 'GND',
    # ESD: 1 CANH, 2 CANL, 3 GND
    ('E1', '1'): 'CAR_H', ('E1', '2'): 'CAR_L', ('E1', '3'): 'GND', ('E3', '1'): 'TCM_H', ('E3', '2'): 'TCM_L',
    # review changes (spec "Changes from the three-way review")
    ('U3', '30'): 'RUN_M', ('U3', '10'): 'STRAP_M', ('U3', '11'): 'IN1_M', ('U3', '12'): 'IN2_M',
    ('U4', '4'): 'RSTCMD_B', ('U4', '9'): 'STRAP_B', ('U4', '10'): 'IN1_B', ('U4', '11'): 'IN2_B',
    ('Q2', '3'): 'RUN_M', ('Q2', '2'): 'GND',
    ('J7', '1'): 'IN1_12V', ('J7', '2'): 'IN2_12V', ('J7', '3'): 'GND',
    ('J6', '1'): 'GP5_M', ('J6', '2'): 'GP6_M', ('J6', '3'): '3V3_M', ('J6', '4'): 'GND',
}
# STBY pull-ups: every STBY net must have a resistor to its own channel's 3V3 (spec change A)
_stby = {'STBY_A': '3V3_M', 'STBY_B': '3V3_M', 'STBY_C': '3V3_B', 'STBY_D': '3V3_M'}
for sn, rail in _stby.items():
    rs = {r for (r, p), n in pin_net.items() if n == sn and r.startswith('R')}
    if not any(pin_net.get((r, '1')) == rail or pin_net.get((r, '2')) == rail for r in rs):
        errors.append(f'SPEC {sn}: no pull-up to {rail}')
# reset path: RUN_M may touch only the main Pico and Q2 (never a backup GPIO directly)
for (r, p), n in pin_net.items():
    if n == 'RUN_M' and r not in ('U3', 'Q2'):
        errors.append(f'SPEC RUN_M touches {r}.{p}: only the open-drain Q2 may drive RUN')
# DNP: the reset parts must all be DNP on v1
for c in design.comps:
    if c['ref'] in ('Q2', 'R16', 'R17', 'R18') and not c.get('dnp'):
        errors.append(f'SPEC {c["ref"]} must be DNP on v1')
for (ref, pin), net in spec.items():
    got = pin_net.get((ref, pin))
    if got != net:
        errors.append(f'SPEC {ref}.{pin}: spec says {net}, KiCad has {got}')
# no CAN pair on the backup domain may touch the main 3V3/5V and vice versa
for (ref, pin), net in pin_net.items():
    if ref in ('U12', 'U22') and net in ('3V3_M', '5V_M'):
        errors.append(f'{ref} (backup CAN) on main supply {net}')
    if ref in ('U10', 'U11', 'U13', 'U20', 'U21', 'U23') and net in ('3V3_B', '5V_B'):
        errors.append(f'{ref} (main CAN) on backup supply {net}')
print(f'spec assertions: {len(spec)}')
if errors:
    print('ERRORS:'); print('\n'.join(errors)); sys.exit(1)
print('ALL CHECKS PASSED')
