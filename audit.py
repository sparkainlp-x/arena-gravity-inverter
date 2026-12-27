# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, numpy as np
from arena import *
def run(base):
    seeds=[base+i for i in range(24)]
    R=lambda K,delay=0.0: float(np.mean([sync_R(K,delay,s) for s in seeds]))
    m={}
    m['R_K0']=R(0); m['R_K03']=R(0.3); m['R_K1']=R(1); m['R_Kneg1']=R(-1)
    m['R_delay0']=R(1.5,0); m['R_delay_pi']=R(1.5,np.pi); m['R_delay_2pi']=R(1.5,2*np.pi)
    m['acc_period']=flash_accum(1.0); m['acc_half']=flash_accum(0.5)
    m['acc_half_inv']=flash_accum(0.5,True); m['acc_period_inv']=flash_accum(1.0,True)
    _,Ippp=profile(inverter_phases((1,1,1))); _,Ipmp=profile(inverter_phases((1,-1,1)))
    _,Immm=profile(inverter_phases((-1,-1,-1))); _,Ippm=profile(inverter_phases((1,1,-1)))
    m['peak_ppp']=float(Ippp.max()); m['peak_pmp']=float(Ipmp.max()); m['peak_ppm']=float(Ippm.max())
    m['global_flip_diff']=float(np.abs(Ippp-Immm).max())
    ph=steer_phases(30); _,Ig=profile(ph)
    m['steer_peak']=float(Ig.max()); m['I_front']=I_at(ph,30); m['I_back']=I_at(ph,210)
    m['asym']=(m['I_front']-m['I_back'])/(m['I_front']+m['I_back'])
    m['grid_mirror']=I_at(ph,-30)
    phl=steer_phases(30,LINE); m['line_mirror']=I_at(phl,-30,LINE)
    _,It=profile(steer_phases(30,TRI),TRI)
    m['tri_peak_mean']=float(It.max()/It.mean()); m['grid_peak_mean']=float(Ig.max()/Ig.mean())
    rng=np.random.default_rng(base)
    for sig,key in [(0.3,'noise03'),(1.0,'noise10')]:
        m[key]=float(np.mean([abs(np.mean(np.exp(1j*rng.normal(0,sig,9))))**2 for _ in range(2000)]))
    wx=np.array([0.5,1,0.5]); w=np.outer(wx,wx).ravel()
    m['taper_equal_power_peak']=float(w.sum()**2/(9*(w**2).sum()))
    m['arena120_net']=float(abs(np.mean(np.exp(1j*np.array([0,2*np.pi/3,4*np.pi/3])))))
    c={}
    c['C1']=m['R_K1']>=0.90 and m['R_K1']>m['R_K0']+0.40
    c['C2']=0.55<=m['R_K03']<=0.90
    c['C3']=m['R_Kneg1']<=0.25
    c['C4']=m['R_delay_pi']<=m['R_delay0']-0.025
    c['C5']=m['R_delay_2pi']>=m['R_delay_pi']+0.015
    c['C6']=m['acc_period']>=0.99 and m['acc_half']<=0.01
    c['C7']=m['acc_half_inv']>=0.99 and m['acc_period_inv']<=0.01
    c['C8']=m['peak_pmp']>=0.90 and m['peak_ppp']<=0.15
    c['C9']=m['global_flip_diff']<=1e-12
    c['C10']=m['peak_ppm']<=0.15
    c['C11']=m['steer_peak']>=0.99 and m['asym']>=0.80
    c['C12']=m['line_mirror']>=0.99 and m['grid_mirror']<=0.20
    c['C13']=m['tri_peak_mean']<=3.5 and m['grid_peak_mean']>=4.5
    c['C14']=m['noise03']>=0.85 and m['noise10']<=0.55
    c['C15']=m['taper_equal_power_peak']<=0.85
    c['C16']=m['arena120_net']<=0.01
    return m,c
if __name__=='__main__':
    out={}
    for name,base in [('A',2026122700),('B',2026222700)]:
        m,c=run(base); out[name]={'metrics':m,'claims':c,'score':f"{sum(c.values())}/{len(c)}"}
        print(name,out[name]['score'],{k:round(v,4) for k,v in m.items()})
        print(' FAIL',[k for k,v in c.items() if not v])
    json.dump(out,open('results.json','w'),indent=1)
