"""Python 3.9+ stdlib. Regenerate the two self-contained reference files from frozen v2f."""
import csv, hashlib, json, math, re
from pathlib import Path

here = Path(__file__).resolve().parent
base = here.parent / 'baseline'
source = base / 'gateway_carrier.kicad_pcb'
digest = hashlib.sha256(source.read_bytes()).hexdigest().upper()
assert digest == '0EFF5AB87AD0E6012DA3F7B5FA5B276A5B90088157A043FE9F58D173DF6503E7'
pcb = source.read_text(encoding='utf8')
netlist = (base/'out/gateway_carrier.net').read_text(encoding='utf8')
pins = {}
for block in netlist.split('\n\t\t(net\n')[1:]:
    net = re.search(r'\(name "(.*?)"\)',block)[1].lstrip('/')
    for ref,pad in re.findall(r'\(node\s+\(ref "(.*?)"\)\s+\(pin "(.*?)"\)',block):
        pins[ref+'.'+pad] = net

def numbers(s,key):
    return list(map(float,re.search(r'\('+key+r' ([^)]*)\)',s)[1].split()))

pads, refs = [], {}
for part in pcb.split('\n\t(footprint ')[1:]:
    part = part.split('\n\t)')[0]
    assert '(layer "F.Cu")' in part
    ref = re.search(r'"Reference" "([^"]+)"',part)[1]
    ox,oy,a = (numbers(part,'at')+[0])[:3]
    c,s = math.cos(math.radians(a)), math.sin(math.radians(a))
    for obj in part.split('\n\t\t(pad ')[1:]:
        obj = obj.split('\n\t\t)')[0]
        num,kind,shape = obj.split('\n')[0].replace('"','').split(' ')[:3]
        x,y,angle = (numbers(obj,'at')+[0])[:3]
        x,y = round(ox+x*c+y*s,6),round(oy-x*s+y*c,6)
        w,h = numbers(obj,'size')
        if angle%180: w,h=h,w
        assert angle%90 == 0
        m = re.search(r'\(net "([^"]*)"',obj)
        net = m[1].lstrip('/') if m else ''
        tag = ref+'.'+num
        typ = 'SMD' if kind=='smd' else 'PTH' if kind=='thru_hole' else 'hole'
        isfront = bool(re.search(r'"\bF\.Mask"|"\*\.Mask"',obj))
        item = dict(x=x,y=y,w=w,h=h,net=net,pin=tag,ref=ref,kind=typ,
                    radius=min(w,h)*(0.5 if shape in ('circle','oval') else 0.15 if shape=='roundrect' else 0))
        pads.append(item)
        if num and isfront: refs.setdefault(tag,[]).append(item)

assert len(set(p['ref'] for p in pads)) == 185
edges = {tuple(numbers(b,'start')) for b in pcb.split('\n\t(gr_line\n')[1:] if '(layer "Edge.Cuts")' in b.split('\n\t)')[0]}
assert edges == {(0,0),(180,0),(180,104),(0,104)}
ends = {}
for b in pcb.split('\n\t(segment\n')[1:]:
    b = b.split('\n\t)')[0]
    m = re.search(r'\(net "/([^"]+)"',b)
    if m: ends.setdefault(m[1],[]).extend([numbers(b,'start'),numbers(b,'end')])

# Keep B2 reference names for the first 14 signals only. Each location is an
# existing component land on v2f, never a B2 coordinate or a newly added TP.
entries = """TP01 RELAY_DRV R14.1 Main pulse command
TP02 COIL_P R13.1 Coil positive
TP03 COIL_N D2.2 Coil low side
TP04 RUN_M Q2.3 Main RUN • Q2 unpopulated
TP05 ALIVE_M R4.1 Backup alive at main
TP06 GND R4.2 Logic ground
TP07 3V3_M C55.1 Main logic supply
TP08 3V3_B C56.1 Backup logic supply
TP09 HBTX_M R1.1 Main heartbeat TX
TP10 HBTX_B R2.1 Backup heartbeat TX
TP11 GND R6.2 Link ground
TP12 GND R75.2 Relay ground
TP13 QG C49.1 Main pump output
TP14 PUMP_A C48.2 Main pump AC node
M1 TXEN_M R72.1 Main TX permission
M2 QR C52.1 Relay MOSFET gate
M3 TXOK_M U5.4 Main Schmitt output
M4 RSTH_M R78.1 Main supervisor reset
M5 WDI_M R82.1 Main watchdog input
M6 RSTN_M Q9.1 Main active-low reset
B1 CPULSE_B R70.1 Backup pulse command
B2 CPUMP_A C50.2 Backup pump AC node
B3 QG_B C51.1 Backup pump output
B4 TXEN_B R74.1 Backup TX permission
B5 RSTH_B R80.1 Backup supervisor reset
B6 WDI_B R83.1 Backup watchdog input
B7 RSTN_B Q10.1 Backup active-low reset
B8 TXOK_B R79.1 Backup Schmitt output
S1 STBY_A R50.1 Channel A silent input
S2 STBY_B R51.1 Channel B silent input
S3 STBY_C R52.1 Channel C silent input
S4 STBY_D R53.1 Channel D silent input
P1 5V_M C3.1 Main 5 V rail
P2 5V_B C6.1 Backup 5 V rail
P3 V12_M C2.1 Main fused rail
P4 V12_B C5.1 Backup fused rail
P5 VIN12 J1.1 Input supply • terminal footprint
P6 GND J1.2 Supply return • terminal footprint"""
targets=[]
for line in entries.splitlines():
    key,net,pin,label=line.split(' ',3)
    p,=refs[pin]
    assert p['net']==net==pins[pin], (key,p)
    hits = [q for q in ends[net] if abs(q[0]-p['x'])<=p['w']/2 and abs(q[1]-p['y'])<=p['h']/2]
    assert hits, ('No matching copper endpoint at target',key,pin,net)
    targets.append(dict(p,key=key,label=label))

assert len(targets)==len(set(p['pin'] for p in targets))==38
assert len(set(p['key'] for p in targets))==len(targets)

with (here/'meter.csv').open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.writer(f)
    writer.writerow(['Map_ID','Net','Existing_front_pad','X_mm_from_left','Y_mm_from_top','Land_width_mm','Land_height_mm','Type','Description','Board_SHA256'])
    for p in targets: writer.writerow([p[k] for k in ['key','net','pin','x','y','w','h','kind','label']]+[digest])

template=(here/'template.html').read_text(encoding='utf8')
def data(obj):return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
(here/'index.html').write_text(template.replace('__PADS__',data(pads)).replace('__TARGETS__',data(targets)).replace('__HASH__',digest),encoding='utf8')
print(len(pads),'pads and holes,',len(targets),'netlist-verified targets')
