<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Run Manifest — reproduce it exactly

Classical toy simulation only. "Gravity" = inverse-square phase-coupling
proxy. Asymmetry is not thrust. Zero external replication — first clean
run gets named. Machine-readable twin: `RUN_MANIFEST.json`.

## Environment (measured)
Python 3.12.3 · NumPy 1.26.4. Only dependency: NumPy.

## Grid
3×3 sites, positions (x, y) with x, y ∈ {−1, 0, 1}, spacing 1.0.
Rows = 3 arena loops (arena index 0,0,0 / 1,1,1 / 2,2,2).
Wave number k = π: site phase term is π·(pos·u).

## Integrator (sync_R in arena.py)
Kuramoto: dθᵢ/dt = ωᵢ + K·Σⱼ Wᵢⱼ·sin(θⱼ(t−delay) − θᵢ)
- Wᵢⱼ = 1/(dᵢⱼ² + 0.25), diagonal excluded, rows normalized to sum 1
- ωᵢ = 1.0 + Normal(0, 0.2), θ₀ ~ Uniform(−π, π), both from the seed
- Explicit Euler, fixed dt = 0.02, T = 120 (6000 steps)
- Delay via ring buffer, delay_steps = round(delay/dt)
- R = mean over samples (second half, every 20 steps) of |meanⱼ e^{iθⱼ}|

## The 1.000 vs 0.111 metric
I(φ) = |meanⱼ exp(i·(phaseⱼ − π·(posⱼ·u(φ))))|², u = (cos φ, sin φ),
720 uniform φ ∈ [0, 2π). Peak = max I, normalized so perfect = 1.000.
- (+,−,+) middle inverter: phases rows 0, π, 0 → **peak 1.000**
- (+,+,+) all-plus: phases 0, 0, 0 → **peak 0.111 = 1/9 exactly**
At k=π spacing the outer rows cancel at the peak unless the middle row
flips. Architectural phasor identity, disclosed — not a physics claim.

## Exact seeds
- Base V1 (`audit.py`): A = 2026122700…2026122723, B = 2026222700…2026222723
  (24 seeds each; noise draws from default_rng(base), 2000 draws)
- Make100 V1: A = 2026122800…15, B = 2026222800…15 → 13/18 + 12/18, breaks kept
- Make100 V2: A = 2026122900…15, B = 2026222900…15 → 18/18 + 18/18

## Delta invariance
`delta_invariance.json` holds full 720-angle profiles for (+,−,+),
(−,+,−), (+,+,+), (−,−,−), (+,+,−). Global-flip max-abs delta = **0 mathematically (~4.4e-16 float64)
 for both pairs. Relative polarity is everything.

## Failure fixtures (kept breaks, as named tests)
```bash
python3 test_failure_fixtures.py   # 8/8
```
All-plus collapse, edge-inverter collapse, half-period cancel,
alternating-at-period cancel, repulsive anti-sync, grid-mirror collapse.

## One-command check
```bash
python3 audit.py && python3 test_arena.py && python3 test_failure_fixtures.py
cd make100 && python3 audit.py v2 && python3 test_arena2.py
```
