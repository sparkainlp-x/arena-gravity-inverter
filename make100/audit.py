# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, numpy as np
from arena2 import *

def run(base):
    seeds = [base + i for i in range(16)]
    m = {}
    # C1/C2 closed-loop steering, moving target, wave-delay prediction
    A_, w_, delay = 0.8, 0.4, 1.0
    ts = np.linspace(10, 60, 500)
    theta = lambda t: A_ * np.sin(w_ * t)
    dtheta = lambda t: A_ * w_ * np.cos(w_ * t)
    rng = np.random.default_rng(base)
    vals = {'pred': [], 'delayed': [], 'static': []}
    for t in ts:
        true_deg = np.degrees(theta(t))
        aims = {'pred': np.degrees(theta(t - delay) + dtheta(t - delay) * delay),
                'delayed': np.degrees(theta(t - delay)), 'static': 0.0}
        noise = rng.normal(0, 0.1, 9)
        for k, aim in aims.items():
            vals[k].append(I_at(steer(aim, POS3) + noise, true_deg, POS3))
    m['I_pred'], m['I_delayed'], m['I_static'] = (float(np.mean(vals[k])) for k in vals)
    # C3/C4 adaptive inverter schedule learning
    scheds = [0.0, np.pi, np.pi / 2, -np.pi / 2]
    taus = [0.5, 1.0, 0.25, 0.75]
    finals, trials_list, fixed = [], [], []
    for si, s in enumerate(seeds):
        tau = taus[si % 4]; r = np.random.default_rng(s)
        rewards = [flash_accum(tau, inc) + r.normal(0, 0.02) for inc in scheds]
        best = int(np.argmax(rewards))
        finals.append(flash_accum(tau, scheds[best])); trials_list.append(len(scheds))
        fixed.append([flash_accum(tau, inc) for inc in scheds])
    m['learn_final'] = float(np.mean(finals)); m['learn_trials'] = float(np.mean(trials_list))
    m['best_fixed'] = float(np.max(np.mean(fixed, axis=0)))
    # C5/C6/C7 geometry
    _, I3 = profile(steer(30, POS3), POS3); _, I5 = profile(steer(30, POS5), POS5)
    m['pm3'] = float(I3.max() / I3.mean()); m['pm5'] = float(I5.max() / I5.mean())
    hex08 = HEX * 0.8; ph_hex = steer(30, hex08)
    f, b = I_at(ph_hex, 30, hex08), I_at(ph_hex, 210, hex08)
    m['hex_asym'] = (f - b) / (f + b)
    rng = np.random.default_rng(base + 7)
    for pos, key in [(POS3, 'ret3'), (POS5, 'ret5')]:
        m[key] = float(np.mean([abs(np.mean(np.exp(1j * rng.normal(0, 1.0, len(pos))))) ** 2
                                for _ in range(2000)]))
    # C8/C9 topology at equal edge-energy budget (K=1, W carries budget)
    topo = {}
    for name in ['all', 'ring', 'adjacency', 'row', 'star']:
        W, edges = topology_W(name)
        R = float(np.mean([sync_R(1.0, s, W=W) for s in seeds]))
        topo[name] = (R, edges); m[f'R_{name}'] = R; m[f'edges_{name}'] = edges
    sparse = {k: v for k, v in topo.items() if k != 'all' and v[1] <= 0.40 * topo['all'][1]}
    best_sparse = max(sparse, key=lambda k: sparse[k][0])
    m['best_sparse'] = best_sparse
    m['eff_sparse'] = sparse[best_sparse][0] / (sparse[best_sparse][1] / 10)
    m['eff_all'] = topo['all'][0] / (topo['all'][1] / 10)
    # C10 energy budget paid: net over K per seed
    Ks = [0.0, 0.1, 0.3, 0.6, 1.0, 1.5, 2.5]
    interior = 0; net_by_K = []
    for s in seeds:
        nets = [sync_R(K, s, T=60) - 0.15 * (K / 2.5) for K in Ks]
        net_by_K.append(nets)
        if 0 < int(np.argmax(nets)) < len(Ks) - 1: interior += 1
    m['interior_frac'] = interior / len(seeds)
    m['net_by_K'] = [round(float(x), 4) for x in np.mean(net_by_K, axis=0)]
    m['K_opt_mean'] = Ks[int(np.argmax(np.mean(net_by_K, axis=0)))]
    # C11 inverter flips paid (flip cost 0.05 per flash normalized)
    m['net_alt_half'] = flash_accum(0.5, np.pi) - flash_accum(0.5, 0.0) - 0.05
    m['net_alt_period'] = flash_accum(1.0, np.pi) - flash_accum(1.0, 0.0) - 0.05
    # C12/C13 noise+delay combined, compensation
    m['R_clean'] = float(np.mean([sync_R(1.5, s) for s in seeds]))
    m['R_noise_delay'] = float(np.mean([sync_R(1.5, s, delay=np.pi, sigma=0.3) for s in seeds]))
    m['R_comp'] = float(np.mean([sync_R(1.5, s, delay=np.pi, sigma=0.3, compensate=True) for s in seeds]))
    # C14/C15 sequential rotation vs static offsets
    dirs = [0, 60, 120, 180, 240, 300]
    def cycle(order):
        Ds, signed = [], 0.0
        for i, d in enumerate(order):
            D = asym_D(steer(d, POS3), d, POS3); Ds.append(abs(D))
            nxt = order[(i + 1) % len(order)]
            signed += D * np.sin(np.radians(nxt - d))
        return float(np.mean(Ds)), float(signed / len(order))
    m['seq_D'], m['seq_signed'] = cycle(dirs)
    _, m['rev_signed'] = cycle(dirs[::-1])
    arena_off = np.array([0]*3 + [2*np.pi/3]*3 + [4*np.pi/3]*3)
    m['static120_D'] = asym_D(steer(30, POS3) + arena_off, 30, POS3)
    # C16 dual gate join
    state = np.zeros(9); cmd = steer(45, POS3)
    def apply(state, identity, consent):
        return state + cmd if (identity and consent) else state.copy()
    m['forged_delta'] = float(np.abs(apply(state, False, True) - state).max())
    m['metric_only_delta'] = float(np.abs(apply(state, True, False) - state).max())
    m['legit_accept'] = float(np.mean([np.abs(apply(state, True, True) - state).max() > 0
                                       for _ in range(128)]))
    # C17 hexagon delay-bits quantization knee
    hex16 = HEX * 1.6; ph_q = steer(30, hex16)
    for bits in [1, 2, 4]:
        step = 2 * np.pi / 2 ** bits
        q = np.round(ph_q / step) * step
        m[f'hex_{bits}bit'] = I_at(q, 30, hex16)
    # C18 partial Hann taper, 32-element line array factor, equal power
    N = 32; xs = np.arange(N) - (N - 1) / 2
    phis = np.linspace(-np.pi/2, np.pi/2, 8001)
    def line_I(w):
        w = w * np.sqrt(N / (w ** 2).sum())
        return np.abs(np.exp(1j * 0.5 * np.pi * np.outer(np.sin(phis), xs)) @ w) ** 2 / N ** 2
    Iu = line_I(np.ones(N)); Ih = line_I(0.3 * np.ones(N) + 0.7 * np.hanning(N))
    side = np.degrees(np.abs(phis)) > 15
    m['side_uniform'] = float(Iu[side].max()); m['side_hann'] = float(Ih[side].max())
    m['hann_peak'] = float(Ih.max())
    c = {}
    c['C1'] = m['I_pred'] >= 0.85 and m['I_pred'] >= m['I_delayed'] + 0.15
    c['C2'] = m['I_static'] <= 0.45
    c['C3'] = m['learn_final'] >= 0.90 and m['learn_final'] >= m['best_fixed'] + 0.20
    c['C4'] = m['learn_trials'] <= 8
    c['C5'] = m['pm5'] >= m['pm3'] + 3
    c['C6'] = m['hex_asym'] >= 0.75
    c['C7'] = m['ret3'] >= m['ret5'] + 0.03 and m['ret5'] < 1 and m['ret3'] < 1
    c['C8'] = sparse[best_sparse][0] >= topo['all'][0] - 0.05
    c['C9'] = m['eff_sparse'] >= 2 * m['eff_all']
    c['C10'] = m['interior_frac'] >= 0.75
    c['C11'] = m['net_alt_half'] > 0 and m['net_alt_period'] < 0
    c['C12'] = m['R_noise_delay'] <= m['R_clean'] - 0.03
    c['C13'] = m['R_comp'] >= m['R_noise_delay'] + 0.02
    c['C14'] = m['seq_D'] >= 0.50 and m['static120_D'] <= -0.15
    c['C15'] = m['seq_signed'] * m['rev_signed'] < 0 and abs(abs(m['seq_signed']) - abs(m['rev_signed'])) <= 0.05
    c['C16'] = m['forged_delta'] == 0.0 and m['metric_only_delta'] == 0.0 and m['legit_accept'] >= 0.99
    c['C17'] = m['hex_1bit'] <= 0.60 and m['hex_2bit'] >= 0.75 and m['hex_4bit'] >= 0.95
    c['C18'] = m['side_hann'] <= 0.5 * m['side_uniform'] and m['hann_peak'] >= 0.70
    return m, c

if __name__ == '__main__':
    import sys
    bases = {'A': 2026122800, 'B': 2026222800}
    if len(sys.argv) > 1 and sys.argv[1] == 'v2':
        bases = {'A': 2026122900, 'B': 2026222900}
    out = {}
    for name, base in bases.items():
        m, c = run(base)
        out[name] = {'metrics': m, 'claims': c, 'score': f"{sum(c.values())}/{len(c)}"}
        print(name, out[name]['score'],
              {k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()})
        print(' FAIL', [k for k, v in c.items() if not v])
    json.dump(out, open('results.json' if 'v2' not in sys.argv else 'results_v2.json', 'w'), indent=1)
