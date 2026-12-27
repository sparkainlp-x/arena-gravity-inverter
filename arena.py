# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Arena Gravity Inverter: classical toy. 3x3 grid, 3 arena loops (rows),
inverse-square phase coupling ('gravity' proxy), +/- polarity inverter,
flash time intervals, momentum-flux proxy = front-back asymmetry."""
import numpy as np
POS=np.array([(x,y) for y in (-1,0,1) for x in (-1,0,1)],float)
ARENA=np.array([0,0,0,1,1,1,2,2,2])
LINE=np.array([(i-4,0) for i in range(9)],float)
_c=np.array([[0,1.2],[-1.04,-0.6],[1.04,-0.6]])
TRI=np.vstack([_c[a]+np.array([[0,0.15],[-0.15,-0.1],[0.15,-0.1]]) for a in range(3)])
def sync_R(K=1.0,delay=0.0,seed=0,T=120,dt=0.02):
    r=np.random.default_rng(seed); th=r.uniform(-np.pi,np.pi,9)
    om=1.0+r.normal(0,0.2,9)
    d=np.linalg.norm(POS[:,None]-POS[None],axis=2); np.fill_diagonal(d,np.inf)
    W=1.0/(d**2+0.25); W/=W.sum(1,keepdims=True)
    steps=int(T/dt); ds=int(round(delay/dt)); buf=[th.copy() for _ in range(ds+1)]; hist=[]
    for s in range(steps):
        th=th+dt*(om+K*(W*np.sin(buf[0][None,:]-th[:,None])).sum(1))
        buf.append(th.copy()); buf.pop(0)
        if s>steps//2 and s%20==0: hist.append(th.copy())
    return float(np.abs(np.exp(1j*np.array(hist)).mean(1)).mean())
def profile(phases,pos=POS,weights=None):
    phis=np.linspace(0,2*np.pi,720,endpoint=False)
    u=np.c_[np.cos(phis),np.sin(phis)]
    w=np.ones(len(pos)) if weights is None else np.asarray(weights,float)
    I=np.abs(np.exp(1j*phases)@(w[:,None]*np.exp(-1j*np.pi*(pos@u.T))))**2/w.sum()**2
    return phis,I
def I_at(phases,deg,pos=POS):
    u=np.array([np.cos(np.radians(deg)),np.sin(np.radians(deg))])
    return float(abs(np.mean(np.exp(1j*(phases-np.pi*(pos@u)))))**2)
def inverter_phases(inv):
    return np.where(np.array([inv[a] for a in ARENA])<0,np.pi,0.0)
def flash_accum(tau_frac,alt_inverter=False,n=16):
    ph=np.arange(n)*2*np.pi*tau_frac+(np.pi*np.arange(n) if alt_inverter else 0)
    return float(abs(np.exp(1j*ph).mean())**2)
def steer_phases(deg,pos=POS):
    u=np.array([np.cos(np.radians(deg)),np.sin(np.radians(deg))])
    return np.pi*(pos@u)
