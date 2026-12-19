"""Generate an OPTIONAL rear-pad variant from the frozen post-label v2f snapshot.
This overwrites generated working files beside this script. Run KiCad zone refill,
DRC with schematic parity, ERC, netlist export and verify_nets.py after rebuilding.
"""
from pathlib import Path
import csv, hashlib, re, uuid
here=Path(__file__).resolve().parent
old=here/'baseline'
assert hashlib.sha256((old/'gateway_carrier.kicad_pcb').read_bytes()).hexdigest().upper()=='0EFF5AB87AD0E6012DA3F7B5FA5B276A5B90088157A043FE9F58D173DF6503E7'
def get(name):return (old/name).read_text(encoding='utf-8')
def put(name,content):(here/name).write_text(content,encoding='utf-8')
def uid(key):return str(uuid.uuid5(uuid.NAMESPACE_URL,'forester/v2f-probes/'+key))
# Net, rear legend, XY (front view), optional rear branch origin, legend XY.
points=[
 ('RELAY_DRV','CMD',79.3433,16.3,None,77.35,18.9),
 ('COIL_P','K+',116.3483,8.4,None,120.5,8.4),
 ('COIL_N','K-',112.8,18.95,None,117.1,18.95),
 ('RUN_M','RUN',111.5648,61.6622,None,116.1,61.6622),
 ('ALIVE_M','ALIVE',60.7,57.882,None,66.2,57.882),
 ('GND','GND',49,18,None,44.5,18),
 ('3V3_M','3V3 M',107.6878,73.196,None,113,73.196),
 ('3V3_B','3V3 B',103.12,21.5,None,106,19.3),
 ('HBTX_M','TX M',52.28,10.72,None,47.4,10.72),
 ('HBTX_B','TX B',79.27,10.73,None,77.35,8.3),
 ('GND','GND',86,74,None,90.5,74),
 ('GND','GND',118.2,27.2956,None,122.7,27.2956),
 ('QG','QG',111.1,27.95,(113.24,27.95),106.9,27.95),
 ('PUMP_A','PA',114.6525,23.85,(112.6525,23.85),118.8,23.85),
 ('TXEN_M','EN M',152.7,44.1378,None,147.8,44.1378),
 ('QR','QR',106.7396,33.34,None,102.6,33.34),
 ('QG_B','QG B',75.68,69.4985,None,70.9,69.4985),
 ('TXEN_B','EN B',78.34,77.4155,None,73.5,77.4155),
 ('RSTH_M','RSTH M',111.98,33.6947,(110.4897,34.725),117.5,33.6947),
]
b=get('gateway_carrier.kicad_pcb')
s=get('gateway_carrier.kicad_sch')
s=s.replace('Gateway carrier board v2d (pulse relay drive + automatic TX inhibit)','Forester gateway v2f | optional rear probes | isolated bench').replace('2026-12-16','2026-12-17').replace('v2d-draft','v2f-P').replace('Generated from gen/design.py - edit there, not here','Derived by derive_v2f.py from v2f 0EFF5AB8')
b=b.replace('WIRING - carrier v2f (pulse relay + auto TX silence)','v2f-P   /   BENCH ONLY   /   TP01-19 on rear')
def silk(txt,x,y,back=True,h=0.9):
    layer='B' if back else 'F'
    mirror='(justify mirror)' if back else ''
    return f'(gr_text "{txt}" (at {x} {y} 0) (layer "{layer}.SilkS") (uuid "{uid(txt+str(x)+str(y))}") (effects (font (size {h} {h}) (thickness 0.15)) {mirror}))\n'
extra=silk('FORESTER   /   v2f-P      ISOLATED BENCH',73,93,True,1.4)
extra+=silk('PA = PUMP_A      EN = TXEN      M = MAIN      B = BACKUP',73,96,True,.95)
extra+=silk('J3 inhibits MAIN only. Check C separately.',73,99,True,.95)
mod='Bench_Probe_1p5'
foot='gateway:'+mod
def shapes(side,net='',small=False):
    ring,cy,diam=(1,1.15,1.5)
    bind=f'(net "/{net}") (pinfunction "TP") (pintype "passive")' if net else ''
    return f'''(attr exclude_from_pos_files exclude_from_bom)
 (fp_circle (center 0 0) (end {ring} 0) (stroke (width 0.12) (type solid)) (fill no) (layer "{side}.SilkS"))
 (fp_circle (center 0 0) (end {cy} 0) (stroke (width 0.05) (type solid)) (fill no) (layer "{side}.CrtYd"))
 (pad "1" smd circle (at 0 0) (size {diam} {diam}) (layers "{side}.Cu" "{side}.Mask") {bind})'''
for mod in ['Bench_Probe_1p5']:
    put('gateway.pretty/'+mod+'.kicad_mod',f'''(footprint "{mod}" (version 20260206) (generator "pcbnew") (layer "F.Cu")
 (property "Reference" "REF**" (at 0 -1.9) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))
 (property "Value" "{mod}" (at 0 1.9) (layer "F.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15))))
 {shapes('F',small=mod.endswith('0p9'))})''')
sym='''(symbol "Bench_Probe" (pin_numbers (hide yes)) (pin_names (offset 0) (hide yes))
 (exclude_from_sim yes) (in_bom no) (on_board yes)
 (property "Reference" "TP" (at 3.81 3.81 0) (effects (font (size 1.27 1.27))))
 (property "Value" "Bench_Probe" (at 0 6.35 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Footprint" "gateway:Bench_Probe_1p5" (at 0 0 0) (hide yes) (effects (font (size 1.27 1.27))))
 (symbol "Bench_Probe_0_1" (circle (center 0 3.81) (radius 1.27) (stroke (width 0.254) (type default)) (fill (type none))))
 (symbol "Bench_Probe_1_1" (pin passive line (at 0 0 90) (length 2.54) (name "TP" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))))'''
put('gateway.kicad_sym', get('gateway.kicad_sym').rstrip()[:-1]+sym+')\n')
s=s.replace('(lib_symbols','(lib_symbols\n '+sym.replace('(symbol "Bench_Probe"', '(symbol "gateway:Bench_Probe"'),1)
root=re.search(r'\(uuid "([^"]+)"',s)[1]
def note(txt,x,y,h):
    return f'(text "{txt}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {h} {h})) (justify left bottom)) (uuid "{uid(txt)}"))\n'
sch=note('v2f-P    /    TP01-19 rear bench probes',640.08,410.21,2.54)+note('No paste or parts. K1 contact position requires an independent check.',640.08,417.83,1.5)
for i,(net,name,x,y,start,lx,ly) in enumerate(points,1):
    r=f'TP{i:02}'; key=uid(r)
    side='B'
    foot='gateway:Bench_Probe_1p5'
    extra+=silk(f'{i:02} {name}',lx,ly,side=='B',.9)
    mirror='(justify mirror)' if side=='B' else ''
    extra+=f'''(footprint "{foot}" (layer "{side}.Cu") (uuid "{uid(r+'fp')}") (at {x} {y})
 (property "Reference" "{r}" (at 0 -1.9) (layer "{side}.Fab") (effects (font (size 1 1) (thickness 0.15)) {mirror}))
 (property "Value" "Bench_Probe" (at 0 1.9) (layer "{side}.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15)) {mirror}))
 (path "/{key}") {shapes(side,net)})\n'''
    if i in (13,14):
        extra+=f'(via (at {start[0]} {start[1]}) (size 0.6) (drill 0.3) (layers "F.Cu" "B.Cu") (net "/{net}") (uuid "{uid(r+"via")}"))\n'
    if i==19:
        extra+=f'(segment (start 110.4897 34.725) (end 111.52 33.6947) (width 0.2) (layer "B.Cu") (net "/RSTH_M") (uuid "{uid("rsth-corner")}"))\n'
        start=(111.52,33.6947)
    if start:
        extra+=f'(segment (start {start[0]} {start[1]}) (end {x} {y}) (width 0.25) (layer "{side}.Cu") (net "/{net}") (uuid "{uid(r+"trace")}"))\n'
    a=round(646.43+((i-1)%3)*54.61,2); v=round(433.07+((i-1)//3)*20.32,2)
    sch+=f'''(symbol (lib_id "gateway:Bench_Probe") (at {a} {v} 0) (unit 1) (exclude_from_sim yes) (in_bom no) (on_board yes) (dnp no) (uuid "{key}")
 (property "Reference" "{r}" (at {a+6.35:.2f} {v-3.81:.2f} 0) (effects (font (size 1.27 1.27))))
 (property "Value" "Bench_Probe" (at {a} {v} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (property "Footprint" "{foot}" (at {a} {v} 0) (hide yes) (effects (font (size 1.27 1.27))))
 (pin "1" (uuid "{uid(r+'pin')}"))
 (instances (project "gateway_carrier" (path "/{root}" (reference "{r}") (unit 1)))))
 (wire (pts (xy {a} {v}) (xy {a+5.08:.2f} {v})) (stroke (width 0) (type default)) (uuid "{uid(r+'wire')}"))
 (label "{net}" (at {a+5.08:.2f} {v} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid(r+'label')}"))\n'''
put('gateway_carrier.kicad_sch',s.replace('(sheet_instances',sch+' (sheet_instances'))
put('gateway_carrier.kicad_pcb',b.rstrip()[:-1]+extra+')\n')
with (here/'reports/probes.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Ref','Net','Mark','X_mm_from_left_top_view','Y_mm_from_top','Face','Diameter_mm','X_mm_from_left_rear_view'])
    for i,p in enumerate(points,1):w.writerow([f'TP{i:02}',*p[:4],'rear',1.5,round(180-p[2],5)])
