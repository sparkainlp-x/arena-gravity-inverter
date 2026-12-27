# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Arena Gravity Inverter Make100: classical toy only.
Gravity = inverse-square phase-coupling proxy. Propulsion = front-back
intensity asymmetry proxy. No claim about nature or real propulsion."""
import numpy as np

def grid(n):
    c = np.arange(n) - (n - 1) / 2
    return np.array([(x, y) for y in c for x in c], float)

def hex19():
    pts = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) <= 2:
                pts.append((q + r / 2, r * np.sqrt(3) / 2))
    return np.array(pts, float)

POS3, POS5, HEX = grid(3), grid(5), hex19()

def steer(deg, pos):
    u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
    return np.pi * (pos @ u)

def I_at(phases, deg, pos, weights=None):
    u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
    w = np.ones(len(pos)) if weights is None else np.asarray(weights, float)
    return float(abs(np.sum(w * np.exp(1j * (phases - np.pi * (pos @ u))))) ** 2 / w.sum() ** 2)

def profile(phases, pos, weights=None):
    phis = np.linspace(0, 2 * np.pi, 1440, endpoint=False)
    u = np.c_[np.cos(phis), np.sin(phis)]
    w = np.ones(len(pos)) if weights is None else np.asarray(weights, float)
    I = np.abs(np.exp(1j * phases) @ (w[:, None] * np.exp(-1j * np.pi * (pos @ u.T)))) ** 2 / w.sum() ** 2
    return phis, I

def asym_D(phases, deg, pos):
    return I_at(phases, deg, pos) - I_at(phases, deg + 180, pos)

def sync_R(K=1.0, seed=0, delay=0.0, sigma=0.0, compensate=False,
           W=None, pos=POS3, T=80, dt=0.05):
    """Kuramoto sync order parameter R, mean over second half."""
    r = np.random.default_rng(seed)
    n = len(pos)
    th = r.uniform(-np.pi, np.pi, n)
    om = 1.0 + r.normal(0, 0.2, n)
    if W is None:
        d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
        np.fill_diagonal(d, np.inf)
        W = 1.0 / (d ** 2 + 0.25)
        W = W / W.sum(1, keepdims=True)
    steps = int(T / dt); ds = int(round(delay / dt))
    buf = [th.copy() for _ in range(ds + 1)]
    hist = []
    for s in range(steps):
        delayed = buf[0] + (0.5 * om * delay if compensate else 0.0)
        noise = sigma * np.sqrt(dt) * r.normal(0, 1, n) if sigma else 0.0
        th = th + dt * (om + K * (W * np.sin(delayed[None, :] - th[:, None])).sum(1)) + noise
        buf.append(th.copy()); buf.pop(0)
        if s > steps // 2 and s % 10 == 0:
            hist.append(th.copy())
    return float(np.abs(np.exp(1j * np.array(hist)).mean(1)).mean())

def topology_W(name, pos=POS3, budget_per_node=2.0):
    """Directed coupling matrix, total weight = budget_per_node * n (equal energy)."""
    n = len(pos)
    A = np.zeros((n, n))
    if name == 'all':
        A[:] = 1; np.fill_diagonal(A, 0)
    elif name == 'ring':
        for i in range(n):
            A[i, (i + 1) % n] = A[i, (i - 1) % n] = 1
    elif name == 'adjacency':
        d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
        A = ((d > 0) & (d < 1.01)).astype(float)
    elif name == 'row':
        for row in range(3):
            idx = [row * 3 + j for j in range(3)]
            for i in idx:
                for j in idx:
                    if i != j: A[i, j] = 1
    elif name == 'star':
        c = n // 2
        for i in range(n):
            if i != c: A[i, c] = A[c, i] = 1
    edges = int(A.sum())
    W = A * (budget_per_node * n / edges)
    return W, edges

def flash_accum(tau_frac, sched_inc, n=16):
    ph = np.arange(n) * (2 * np.pi * tau_frac + sched_inc)
    return float(abs(np.exp(1j * ph).mean()) ** 2)
