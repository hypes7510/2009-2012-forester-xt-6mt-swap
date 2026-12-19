"""Recreate B1 from the sibling snapshot. Run KiCad refill/DRC after generating.
Replaces B1 files; preserve any subsequent manual edits separately before running.
"""
from pathlib import Path
import csv, json, re, uuid

here = Path(__file__).resolve().parent
old = here.parent / 'Gateway-Original-Snapshot'
def get(name):
    return (old/name).read_text(encoding='utf8').replace('/atq209','/atq206')
def put(name, content):
    (here/name).write_text(content,encoding='utf8')
def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'forester/b1/'+key))

# net, legend, pad XY (board top view), origin of optional short back trace,
# label XY. Relay coil low is already on a track endpoint.
points = [
 ('RELAY_DRV','CMD',71.5216,69.5,(71.5216,66.108),71.52,72),
 ('COIL_P','K+',117.6,8.05,(117.6,4.24),112.2,8.05),
 ('COIL_N','K-',117.6,15.9457,None,123,15.95),
 ('RUN_M','RUN',69.48,33.4,(72.78,33.4),64.5,33.4),
 ('ALIVE_M','ALIVE',60.5878,62,None,65.7,62),
 ('GND','GND',69.48,25.78,(72.78,25.78),64.5,25.78),
 ('3V3_M','3V3 M',69.48,18.16,(72.78,18.16),64.5,18.16),
 ('3V3_B','3V3 B',103.08,18.16,(99.78,18.16),103.9,20.6),
 ('HBTX_M','TX M',55,4.7,(55,8),50.25,4.7),
 ('HBTX_B','TX B',59.72,6.4637,(56.4211,6.4637),64.5,6.46),
 ('GND','GND',82.5,69.5,None,82.5,72),
 ('GND','GND',107.1448,22.1,(107.1448,24.4415),111.9,22.1),
]
b = get('gateway_carrier.kicad_pcb')
s = get('gateway_carrier.kicad_sch')
s = s.replace('Gateway carrier board v1 (draft)','Forester gateway | Codex B1 bench prototype').replace('2026-12-11','2026-12-16').replace('v1-draft','B1').replace('Generated from gen/design.py - edit there, not here','Derived from v1 by derive_b1.py | bench use only').replace('ALL DNP on v1','ALL DNP on B1')
put('gateway.kicad_sym',get('gateway.kicad_sym'))
# Keep service labels on silk. Move crowded small passive refs to the assembly layer.
report=json.loads(get('out/drc.json'))
crowded={i['description'].split()[-1] for v in report['violations'] for i in v['items'] if i['description'].startswith('Reference field of ')}
offsets={'H1':(4,0),'H2':(-4,0),'J3':(-2.9,1.27),'SW1':(11.4,1.3),'SW2':(11.4,-1.8),
         'SW3':(11.4,1.3),'SW4':(11.4,1.3)}
def ref_text(m):
    ref=m[1]
    if ref in offsets:
        x,y=offsets[ref]
        return re.sub(r'\(at [^)]*\)',f'(at {x} {y} 0)',m[0],count=1)
    if ref in crowded:
        return m[0].replace('F.SilkS','F.Fab')
    return m[0]
b=re.sub(r'\(property "Reference" "([^"]+)".*?\n\t\t\)',ref_text,b,flags=re.S)
# Change the project library and both placed copies in step.
def regmark(m):
    return m[0].replace('F.SilkS','F.Fab')
pat=r'\(fp_text user "(?:VOUT|GND|VIN|EN|PG)"\s*\(at [^)]+\)\s*\(layer "F.SilkS"\)'
b=re.sub(pat,regmark,b).replace('(at 1.9 -1.4 0)\n\t\t\t(layer "F.SilkS")','(at 3 -1.4 0)\n\t\t\t(layer "F.SilkS")')
pol='gateway.pretty/Pololu_D36V28Fx_Socket.kicad_mod'
relay='gateway.pretty/Relay_Panasonic_TQ2_THT.kicad_mod'
put(pol,re.sub(pat,regmark,get(pol)))
put(relay,get(relay).replace('(at 1.900 -1.400 0)','(at 3.000 -1.400 0)'))
legend=[
 'TP01   Relay request          TP02 / 03   K1 coil + / -',
 'TP04   Main RUN               TP05   Backup alive at main',
 'TP07 / 08   3V3 main / backup',
 'TP09 / 10   Heartbeat TX main / backup',
 'TP06 / 11 / 12   GND          Probe pads on reverse',
 'J3 OPEN   Coil disabled       SW5 OFF   AT fitted',
 'J6   GP5   GP6   3V3   GND   (pin 1 first)',
 'SW1 A    SW2 B    SW3 C    SW4 D    Termination',
 'Q2 + R16 / 17 / 18   DNP     No external reset fitted',
 'Measure K1 contacts separately from coil command.',
 'FXT   /   CODEX B1      BENCH ONLY     2026-12-16']
oldtexts=re.findall(r'\(gr_text "([^"]+)"',b)[13:24]
assert oldtexts[-1].startswith('WIRING')
for prev,cur in zip(oldtexts,legend):
    b=b.replace('(gr_text "'+prev+'"','(gr_text "'+cur+'"')

def silk(txt,x,y,back=True,h=0.9):
    layer='B' if back else 'F'
    mirror='(justify mirror)' if back else ''
    return f'(gr_text "{txt}" (at {x} {y} 0) (layer "{layer}.SilkS") (uuid "{uid(txt+str(x)+str(y))}") (effects (font (size {h} {h}) (thickness 0.15)) {mirror}))\n'
extra=silk('CODEX  /  B1     BENCH PROBES',88,80,True,1.6)
extra+=silk('U1   MAIN   5V',35,50,False,1.1)+silk('U2   BACKUP   5V',35,101.8,False,1.1)
for y in (34,86):
    extra+=silk('OUT  G  G  IN  EN',35,y,False)
mod='B1_Probe_1p5'
foot='gateway:'+mod
def shapes(side,net=''):
    bind=f'(net "/{net}") (pinfunction "TP") (pintype "passive")' if net else ''
    return f'''(attr exclude_from_pos_files exclude_from_bom)
 (fp_circle (center 0 0) (end 1 0) (stroke (width 0.12) (type solid)) (fill no) (layer "{side}.SilkS"))
 (fp_circle (center 0 0) (end 1.15 0) (stroke (width 0.05) (type solid)) (fill no) (layer "{side}.CrtYd"))
 (pad "1" smd circle (at 0 0) (size 1.5 1.5) (layers "{side}.Cu" "{side}.Mask") {bind})'''
put('gateway.pretty/'+mod+'.kicad_mod',f'''(footprint "{mod}" (version 20260206) (generator "pcbnew") (layer "F.Cu")
 (property "Reference" "REF**" (at 0 -1.9) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))
 (property "Value" "{mod}" (at 0 1.9) (layer "F.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15))))
 {shapes('F')})''')
sym='''(symbol "B1_Probe" (pin_numbers (hide yes)) (pin_names (offset 0) (hide yes))
 (exclude_from_sim yes) (in_bom no) (on_board yes)
 (property "Reference" "TP" (at 3.81 3.81 0) (effects (font (size 1.27 1.27))))
 (property "Value" "B1_Probe" (at 0 6.35 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Footprint" "gateway:B1_Probe_1p5" (at 0 0 0) (hide yes) (effects (font (size 1.27 1.27))))
 (symbol "B1_Probe_0_1" (circle (center 0 3.81) (radius 1.27) (stroke (width 0.254) (type default)) (fill (type none))))
 (symbol "B1_Probe_1_1" (pin passive line (at 0 0 90) (length 2.54) (name "TP" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))))'''
put('gateway.kicad_sym', get('gateway.kicad_sym').rstrip()[:-1]+sym+')\n')
s=s.replace('(lib_symbols','(lib_symbols\n '+sym.replace('(symbol "B1_Probe"', '(symbol "gateway:B1_Probe"'),1)
root=re.search(r'\(uuid "([^"]+)"',s)[1]
def note(txt,x,y,h):
    return f'(text "{txt}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {h} {h})) (justify left bottom)) (uuid "{uid(txt)}"))\n'
sch=note('B1    /    Rear probe pads',640.08,354.33,2.54)+note('No paste or parts. K1 contact position requires an independent check.',640.08,361.95,1.5)
for i,(net,name,x,y,start,lx,ly) in enumerate(points,1):
    r=f'TP{i:02}'; key=uid(r)
    extra+=silk(f'{i:02} {name}',lx,ly)
    extra+=f'''(footprint "{foot}" (layer "B.Cu") (uuid "{uid(r+'fp')}") (at {x} {y})
 (property "Reference" "{r}" (at 0 -1.9) (layer "B.Fab") (effects (font (size 1 1) (thickness 0.15)) (justify mirror)))
 (property "Value" "B1_Probe" (at 0 1.9) (layer "B.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15)) (justify mirror)))
 (path "/{key}") {shapes('B',net)})\n'''
    if start:
        extra+=f'(segment (start {start[0]} {start[1]}) (end {x} {y}) (width 0.25) (layer "B.Cu") (net "/{net}") (uuid "{uid(r+"trace")}"))\n'
    a=round(646.43+((i-1)%3)*54.61,2); v=round(377.19+((i-1)//3)*20.32,2)
    sch+=f'''(symbol (lib_id "gateway:B1_Probe") (at {a} {v} 0) (unit 1) (exclude_from_sim yes) (in_bom no) (on_board yes) (dnp no) (uuid "{key}")
 (property "Reference" "{r}" (at {a+6.35:.2f} {v-3.81:.2f} 0) (effects (font (size 1.27 1.27))))
 (property "Value" "B1_Probe" (at {a} {v} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Footprint" "{foot}" (at {a} {v} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (pin "1" (uuid "{uid(r+'pin')}"))
 (instances (project "gateway_carrier" (path "/{root}" (reference "{r}") (unit 1)))))
 (wire (pts (xy {a} {v}) (xy {a+5.08:.2f} {v})) (stroke (width 0) (type default)) (uuid "{uid(r+'wire')}"))
 (label "{net}" (at {a+5.08:.2f} {v} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid(r+'label')}"))\n'''
put('gateway_carrier.kicad_sch',s.replace('(sheet_instances',sch+' (sheet_instances'))
put('gateway_carrier.kicad_pcb',b.rstrip()[:-1]+extra+')\n')
with (here/'reports/probes.csv').open('w',newline='') as f:
    w=csv.writer(f); w.writerow(['Ref','Net','Mark','X_mm_from_left_top_view','Y_mm_from_top'])
    for i,p in enumerate(points,1):w.writerow([f'TP{i:02}',*p[:4]])
