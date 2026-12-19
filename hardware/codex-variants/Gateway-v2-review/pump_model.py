"""Illustrative switched RC model. No MOSFET, coil or contact model.

Voltages are relative to ground. x is V(PUMP_IN) - V(PUMP_A).
The ideal source changes state at half-period boundaries. Both diode
drops are constant. Backward Euler solves current sharing between
C48 and C49, including the interval following a stuck-high fault.
"""
import csv
from pathlib import Path

def run(hz, drive=3.3, vf=.24, c48=100e-9, c49=100e-9, r15=100e3, dt=.5e-6):
    n=round(0.5/hz/dt)
    dt=0.5/hz/n
    leak=1/(1+dt/(c49*r15))
    r=470.
    def step(x,gate,u):
        gate*=leak
        a=u-x
        if a>gate+vf:
            charge=(a-gate-vf)/(r/dt+1/c48+leak/c49)
            return x+charge/c48,gate+charge*leak/c49
        if a < -vf:
            x+=(a+vf)/(r*c48/dt+1)
        return x,gate
    x=g=0.
    high=first=0.
    low=drive
    cycles=max(35,round(.060*hz))
    for k in range(cycles):
        for u in [drive,0.]:
            start=(x,g)
            if u==0.: pre_low=start
            else: pre_high=start
            for _ in range(n):
                x,g=step(x,g,u)
                if k==0 and u: first=max(first,g)
                if k==cycles-1:
                    high=max(high,g)
                    low=min(low,g)
    def decay(state,u):
        x,g=state
        for i in range(round(.1/dt)):
            x,g=step(x,g,u)
            if g<.65: return (i+1)*dt*1000
        raise RuntimeError('no crossing')
    return first,low,high,decay(pre_low,0.),decay(pre_high,drive)

if __name__=='__main__':
    with Path(__file__).with_name('gate-sweep.csv').open('w',newline='') as stream:
        w=csv.writer(stream)
        w.writerow(['Hz','drive_V','assumed_Vf_each_V','first_peak_V','min_V','max_V',
                    'last_fall_to_0.65V_ms','last_rise_to_0.65V_ms'])
        for drive,vf in [(3.3,.24),(3.0,.35),(3.3,.15)]:
            for hz in [500,1000,2000,5000]:
                a=run(hz,drive,vf)
                b=run(hz,drive,vf,dt=.25e-6)
                assert max(abs(x-y) for x,y in zip(a,b))<.02
                w.writerow([hz,drive,vf,*[round(x,3) for x in b]])
