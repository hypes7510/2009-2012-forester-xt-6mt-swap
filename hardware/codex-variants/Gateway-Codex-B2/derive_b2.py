"""Recreate B2 from the sibling snapshot. Run KiCad refill/DRC after generating.
Replaces B2 files; preserve any subsequent manual edits separately before running.
"""
from pathlib import Path
import csv, json, re, uuid

here = Path(__file__).resolve().parent
old = here.parent / 'Gateway-v2-review/source-r2'
def get(name):
    return (old/name).read_text(encoding='utf8').replace('/atq209','/atq206')
def put(name, content):
    (here/name).write_text(content,encoding='utf8')
def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'forester/b2/'+key))

# net, legend, pad XY (board top view), origin of optional short back trace,
# label XY. Pads without new tracks sit on existing back copper.
points = [
 ('RELAY_DRV','CMD',73.1,60.5,(74.8351,60.5),68.2,60.5),
 ('COIL_P','K+',115.95,9.4941,(114.5,8.0441),110.2,8.04),
 ('COIL_N','K-',110.4895,20.4,None,115.2,20.4),
 ('RUN_M','RUN',104.0336,31.1928,(107.0336,31.1928),104.0,28.9),
 ('ALIVE_M','ALIVE',61.9699,62.423,(59.7699,64.623),61.97,59.95),
 ('GND','GND',58.5,13.08,(55,13.08),63.0,13.08),
 ('3V3_M','3V3 M',103.715,69.895,None,109,69.895),
 ('3V3_B','3V3 B',103.08,18.16,(99.78,18.16),103.9,20.6),
 ('HBTX_M','TX M',55,4.7,(55,8),50.25,4.7),
 ('HBTX_B','TX B',85.5,8,(82,8),90.5,8),
 ('GND','GND',86,65.5,(86,68.0194),90.5,65.5),
 ('GND','GND',122.3,22.227,(124.7577,22.227),122.3,19.85),
 ('QG','QG',118.23,25.6,(115.6,25.6),122.0,25.6),
 ('PUMP_A','PA',112.6525,23.85,None,115.9,23.85),
]
b = get('gateway_carrier.kicad_pcb')
s = get('gateway_carrier.kicad_sch')
s = s.replace('Gateway carrier board v2 (pulse relay drive)','Forester gateway | Codex B2 bench prototype').replace('2026-12-11','2026-12-16').replace('v2-draft','B2').replace('Generated from gen/design.py - edit there, not here','Derived from v2 by derive_b2.py | bench use only').replace('ALL DNP on v1','ALL DNP on B2')
put('gateway.kicad_sym',get('gateway.kicad_sym'))
# Keep service labels on silk. Move crowded small passive refs to the assembly layer.
report=json.loads(get('out/drc.json'))
crowded={i['description'].split()[-1] for v in report['violations'] for i in v['items'] if i['description'].startswith('Reference field of ')}
offsets={'H1':(4,0),'H2':(-4,0),'J3':(-2.9,1.27),'SW1':(11.4,1.3),'SW2':(11.4,-1.8),
         'SW3':(11.4,1.3),'SW4':(11.4,1.3)}
crowded.update(['R15','C48'])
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
 'TP01   Pulse drive            TP02 / 03   K1 coil + / -',
 'TP04   Main RUN               TP05   Backup alive at main',
 'TP07 / 08   3V3 main / backup',
 'TP09 / 10   Heartbeat TX main / backup',
 'TP06 / 11 / 12   GND          TP01-12 on reverse',
 'J3 OPEN   Coil disabled       SW5 OFF   AT fitted',
 'J6   GP5   GP6   3V3   GND   (pin 1 first)',
 'SW1 A    SW2 B    SW3 C    SW4 D    Termination',
 'Q2 + R16 / 17 / 18   DNP     No external reset fitted',
 'FRONT    TP13  QG       TP14  PA = PUMP_A',
 'FXT   /   CODEX B2      PULSE BENCH ONLY    2026-12-16']
oldtexts=re.findall(r'\(gr_text "([^"]+)"',b)[13:24]
assert oldtexts[-1].startswith('WIRING')
for prev,cur in zip(oldtexts,legend):
    b=b.replace('(gr_text "'+prev+'"','(gr_text "'+cur+'"')

def silk(txt,x,y,back=True,h=0.9):
    layer='B' if back else 'F'
    mirror='(justify mirror)' if back else ''
    return f'(gr_text "{txt}" (at {x} {y} 0) (layer "{layer}.SilkS") (uuid "{uid(txt+str(x)+str(y))}") (effects (font (size {h} {h}) (thickness 0.15)) {mirror}))\n'
extra=silk('CODEX  /  B2     BENCH PROBES',88,80,True,1.6)
extra+=silk('U1   MAIN   5V',35,50,False,1.1)+silk('U2   BACKUP   5V',35,101.8,False,1.1)
for y in (34,86):
    extra+=silk('OUT  G  G  IN  EN',35,y,False)
mod='B2_Probe_1p5'
foot='gateway:'+mod
def shapes(side,net='',small=False):
    ring,cy,diam=(.62,.72,.9) if small or net=='PUMP_A' else (1,1.15,1.5)
    bind=f'(net "/{net}") (pinfunction "TP") (pintype "passive")' if net else ''
    return f'''(attr exclude_from_pos_files exclude_from_bom)
 (fp_circle (center 0 0) (end {ring} 0) (stroke (width 0.12) (type solid)) (fill no) (layer "{side}.SilkS"))
 (fp_circle (center 0 0) (end {cy} 0) (stroke (width 0.05) (type solid)) (fill no) (layer "{side}.CrtYd"))
 (pad "1" smd circle (at 0 0) (size {diam} {diam}) (layers "{side}.Cu" "{side}.Mask") {bind})'''
for mod in ['B2_Probe_1p5','B2_Probe_0p9']:
    put('gateway.pretty/'+mod+'.kicad_mod',f'''(footprint "{mod}" (version 20260206) (generator "pcbnew") (layer "F.Cu")
 (property "Reference" "REF**" (at 0 -1.9) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))
 (property "Value" "{mod}" (at 0 1.9) (layer "F.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15))))
 {shapes('F',small=mod.endswith('0p9'))})''')
sym='''(symbol "B2_Probe" (pin_numbers (hide yes)) (pin_names (offset 0) (hide yes))
 (exclude_from_sim yes) (in_bom no) (on_board yes)
 (property "Reference" "TP" (at 3.81 3.81 0) (effects (font (size 1.27 1.27))))
 (property "Value" "B2_Probe" (at 0 6.35 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Footprint" "gateway:B2_Probe_1p5" (at 0 0 0) (hide yes) (effects (font (size 1.27 1.27))))
 (symbol "B2_Probe_0_1" (circle (center 0 3.81) (radius 1.27) (stroke (width 0.254) (type default)) (fill (type none))))
 (symbol "B2_Probe_1_1" (pin passive line (at 0 0 90) (length 2.54) (name "TP" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))))'''
put('gateway.kicad_sym', get('gateway.kicad_sym').rstrip()[:-1]+sym+')\n')
s=s.replace('(lib_symbols','(lib_symbols\n '+sym.replace('(symbol "B2_Probe"', '(symbol "gateway:B2_Probe"'),1)
root=re.search(r'\(uuid "([^"]+)"',s)[1]
def note(txt,x,y,h):
    return f'(text "{txt}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {h} {h})) (justify left bottom)) (uuid "{uid(txt)}"))\n'
sch=note('B2    /    Probe pads 01-12 back, 13-14 front',640.08,354.33,2.54)+note('No paste or parts. K1 contact position requires an independent check.',640.08,361.95,1.5)
for i,(net,name,x,y,start,lx,ly) in enumerate(points,1):
    r=f'TP{i:02}'; key=uid(r)
    side='F' if net in ('QG','PUMP_A') else 'B'
    foot='gateway:B2_Probe_0p9' if net=='PUMP_A' else 'gateway:B2_Probe_1p5'
    extra+=silk(f'{i:02} {name}',lx,ly,side=='B',.8 if net=='PUMP_A' else .9)
    mirror='(justify mirror)' if side=='B' else ''
    extra+=f'''(footprint "{foot}" (layer "{side}.Cu") (uuid "{uid(r+'fp')}") (at {x} {y})
 (property "Reference" "{r}" (at 0 -1.9) (layer "{side}.Fab") (effects (font (size 1 1) (thickness 0.15)) {mirror}))
 (property "Value" "B2_Probe" (at 0 1.9) (layer "{side}.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15)) {mirror}))
 (path "/{key}") {shapes(side,net)})\n'''
    if start:
        extra+=f'(segment (start {start[0]} {start[1]}) (end {x} {y}) (width 0.25) (layer "{side}.Cu") (net "/{net}") (uuid "{uid(r+"trace")}"))\n'
    a=round(646.43+((i-1)%3)*54.61,2); v=round(377.19+((i-1)//3)*20.32,2)
    sch+=f'''(symbol (lib_id "gateway:B2_Probe") (at {a} {v} 0) (unit 1) (exclude_from_sim yes) (in_bom no) (on_board yes) (dnp no) (uuid "{key}")
 (property "Reference" "{r}" (at {a+6.35:.2f} {v-3.81:.2f} 0) (effects (font (size 1.27 1.27))))
 (property "Value" "B2_Probe" (at {a} {v} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Footprint" "{foot}" (at {a} {v} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (pin "1" (uuid "{uid(r+'pin')}"))
 (instances (project "gateway_carrier" (path "/{root}" (reference "{r}") (unit 1)))))
 (wire (pts (xy {a} {v}) (xy {a+5.08:.2f} {v})) (stroke (width 0) (type default)) (uuid "{uid(r+'wire')}"))
 (label "{net}" (at {a+5.08:.2f} {v} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid(r+'label')}"))\n'''
put('gateway_carrier.kicad_sch',s.replace('(sheet_instances',sch+' (sheet_instances'))
put('gateway_carrier.kicad_pcb',b.rstrip()[:-1]+extra+')\n')
with (here/'reports/probes.csv').open('w',newline='') as f:
    w=csv.writer(f); w.writerow(['Ref','Net','Mark','X_mm_from_left_top_view','Y_mm_from_top','Face','Diameter_mm'])
    for i,p in enumerate(points,1):w.writerow([f'TP{i:02}',*p[:4],'front' if i>=13 else 'rear',.9 if i==14 else 1.5])
