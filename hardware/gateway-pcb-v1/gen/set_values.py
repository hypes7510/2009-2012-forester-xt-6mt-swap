"""Copy every part's Value from design.py onto the existing routed board, without re-placing or re-routing.

Use for value-only changes (same footprint, same nets). Run with KiCad's python:
    python set_values.py
Then run DRC with --schematic-parity to prove the board still matches the schematic.
"""
import os
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import design  # noqa: E402

PCB = os.path.join(HERE, '..', 'gateway_carrier.kicad_pcb')
board = pcbnew.LoadBoard(PCB)
want = {c['ref']: c['value'] for c in design.comps if not c['ref'].startswith('#')}
mpn = {c['ref']: c.get('mpn', '') for c in design.comps if not c['ref'].startswith('#')}
changed = []
for fp in board.GetFootprints():
    ref = fp.GetReference()
    if ref in want and fp.GetValue() != want[ref]:
        changed.append(f'{ref}: {fp.GetValue()} -> {want[ref]}')
        fp.SetValue(want[ref])
    f = fp.GetField('MPN')
    if ref in mpn and f is not None and f.GetText() != mpn[ref]:
        f.SetText(mpn[ref])
        changed.append(f'{ref}: MPN updated')
for fp in board.GetFootprints():   # keep DNP in step with the schematic
    c = next((c for c in design.comps if c['ref'] == fp.GetReference()), None)
    if c is not None and bool(c.get('dnp')) != fp.IsDNP():
        fp.SetDNP(bool(c.get('dnp')))
        changed.append(f'{fp.GetReference()}: DNP -> {bool(c.get("dnp"))}')
board.Save(PCB)
print('\n'.join(changed) or 'no value changes')
