<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Arena Gravity Inverter Make100 — Summary
Classical toy simulation only. "Gravity" = inverse-square phase-coupling proxy.
"Propulsion" = front-back intensity asymmetry / momentum-flux proxy.
No claim about nature, gravity, spacetime, brains, or real propulsion.
Zero external replication.

## Score
V1 13/18 + 12/18 (FAILs kept: C6, C7, C13-B, C14, C17, C18).
V2 **18/18 + 18/18** fresh disjoint seed sets, prereg frozen + sha256 each
version before audit code, tests 4/4. Run: `python3 audit.py v2`
CI: `.github/workflows/ci.yml` local only (not pushable via GitHub App
snapshot; Jean adds via web UI/Copilot).

## Measured laws (V2 A/B)
- Closed-loop steering: lag-compensated prediction I=0.978/0.978 at moving
  target vs delayed-no-prediction 0.732/0.733 vs static 0.252. Prediction
  refunds delay; static aim is punished by motion.
- Adaptive inverter: learned schedule accumulation 1.0 vs best fixed 0.25,
  identified in 4 trials. Schedule must match interval; learning buys the match.
- Geometry: 5x5 peak/mean 12.71 vs 3x3 5.69 (concentration ~N, architectural).
  Hex 19-site spacing 0.8 asymmetry 0.970; spacing 1.0 was 0.590 (back lobe).
  Spacing is a gate: sub-grating spacing kills the back beam.
- Noise floor law (V1 direction misconceived, kept): retained sigma=1
  3x3 0.437/0.441 > 5x5 0.395. Incoherent 1/N floor flatters small arrays;
  larger arrays approach exp(-sigma^2)=0.368 from above.
- Topology at equal edge-energy: adjacency R=0.988/0.986 with 24/72 edges
  vs all-to-all 0.996; star 0.987/0.985 with 16 edges; ring 0.68/0.87
  unstable; row-only 0.46/0.49 (disconnected rows never agree).
  Efficiency R/10edges sparse 0.411 vs all 0.138 (3x). Local coupling is
  nearly free; global wiring is paid waste.
- Energy paid: net optimum K=1.0 interior in 100% seeds
  (net 0.92 vs K=2.5 net 0.85). Coupling past saturation is pure cost.
- Inverter flips paid: alternating net +0.95 at half-period, -1.05 at
  period. Sign law survives flip cost.
- Noise+delay stack: R clean 0.992/0.991 -> noise+half-delay 0.894/0.905.
  Damped predictor alpha=0.5 rescues to 0.970/0.966; full prediction
  overshoots under diffusion (V1 C13 set-B FAIL).
- Sequential rotation D=0.622 per step; static 120deg offsets signed
  D=-0.269 (front ~0, back beam 0.269): static spread beams backwards,
  sequence beams forwards. Reversed sequence flips signed cycle
  +0.539 -> -0.539 exactly. Direction is sequence, not power.
- Dual gate join: forged and metric-only steering commands delta exactly
  0.0 under identity AND consent; legit acceptance 1.0. Metric never gates.
- Hexagon delay-bits knee (spacing 1.6): 1-bit 0.421, 2-bit 0.801,
  4-bit 0.998. Two bits is the knee, cf flash arena.
- Partial Hann taper (blend 0.7, 32 elements, equal power): sidelobe
  0.0019 vs uniform 0.0168 (9x lower), peak retained 0.866. Partial taper
  buys silence cheaper than full Hann (peak 0.646).

## Breakdown / deep analysis
Every win is a matching law: prediction matches delay, schedule matches
interval, spacing matches grating condition, topology matches locality,
K matches saturation, sequence matches direction, bits match phase spread,
taper blend matches sidelobe budget. Mismatches are not small losses —
they flip sign (inverter, static offsets, repulsive coupling in V1 base).
Outside-the-box joins that paid: dual gates protect steering commands
exactly; adjacency topology = epsilon-door locality in coupling form;
noise floor warns small-array demos flatter themselves.

## Honest limits
Exact 0.0/1.0 values are architectural (gate, flash identities, learned
schedule on discrete tau set). Peak/mean ~N is array-factor arithmetic.
Tau set, cost coefficients (0.15 coupling, 0.05 flip), spread 0.2, and
alpha=0.5 are toy parameters; alpha optimum will move with sigma/K.
Kuramoto inverse-square is a chosen proxy, not gravity. Asymmetry is not
thrust. Zero external replication.

## Next falsifiable
Alpha(sigma,K) predictor surface; moving arena centroids with coupling;
jittered intervals vs adaptive schedule; topology under node dropout;
sequential rotation with dual-gate command stream under attack;
spacing sweep grating-lobe death curve; external replication.
