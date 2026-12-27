# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# Arena Gravity Inverter — Summary
Classical toy simulation only. "Gravity" = inverse-square phase-coupling proxy.
"Propulsion" = momentum-flux / front-back intensity asymmetry proxy.
No claim about nature, gravity, spacetime, or real propulsion. Zero external replication.

Design: 3x3 arena grid (spacing 1), rows = 3 arena loops, flash loops with
time intervals, +/- polarity inverter per arena, Kuramoto coupling W~1/(d^2+0.25).

## Score: V1 16/16 + 16/16 (fresh disjoint seed sets A/B, 24 seeds each dynamics)
Prereg frozen + sha256 before audit code. Tests 3/3. Run: python3 audit.py

## Measured laws (A/B)
- Gravity coupling syncs: R(K=0)=0.299/0.297 -> R(K=0.3)=0.672/0.680 partial
  (diversity retained) -> R(K=1)=0.983/0.983. Coupling buys coherence, costs diversity.
- Repulsive inverter coupling anti-syncs: R(K=-1)=0.101/0.078. Sign of coupling is a gate.
- Delay is phase: R(delay=0)=0.993, half-period delay dip 0.944/0.949,
  full-period recovery 0.992/0.993. Delay hurts only off-resonance.
- Flash interval resonance: tau=period accumulation 1.0, tau=half 0.0.
- Inverter is timing, not magic: alternating +/- rescues half-period to 1.0
  and destroys period accumulation to 0.0. Same flip, opposite verdict by interval.
- Middle-arena inverter (+-+) peak 1.0 vs all-plus 0.111: polarity pattern
  creates the beam at this spacing. Edge flip (++-) peak 0.111: position matters.
- Global flip (---) profile identical, diff exactly 0.0: absolute polarity
  invisible, relative polarity is everything.
- Steering trim 30deg: peak 1.0, front 1.0 vs back 0.067, asymmetry 0.874
  (momentum-flux proxy). Direction comes from phase gradient, not power.
- Geometry: line mirror ambiguity I(-30)=1.0 (cannot tell left from right),
  grid I(-30)=0.111. Triangle broader beam peak/mean 2.66 vs grid 5.69:
  triangle spreads, grid concentrates.
- Noise: sigma=0.3 retained 0.923, sigma=1.0 retained 0.436/0.439.
- Taper cost: Hann equal-power peak 0.790 of uniform. Silence is paid in peak.
- 120deg arena offsets net phasor 0.0: symmetric phase spread cancels,
  it does not beam. Rotation must be sequential in time, not static offsets.

## Explored space
Coupling K in {-1,0,0.3,1,1.5}, delay {0,pi,2pi}, inverter patterns
{(+++),(+-+),(++-),(---), alternating schedule}, flash tau {half,period},
geometry {3x3 grid, line, triangle clusters}, taper {uniform,Hann},
phase noise sigma {0.3,1.0}, arena offsets {0,120deg}.

## Honest limits
Several exact values (0.0/1.0) are architectural phasor identities at k=pi
spacing, not discoveries. Kuramoto/inverse-square is a chosen proxy, not
gravity. Front-back asymmetry is an intensity proxy, not thrust. Toy
parameters (spread 0.2, T=120) assumed. Zero external replication.

## Next falsifiable
Sequential arena firing rotation direction vs static offsets; coupling with
moving arena centroids (true position dynamics); inverter schedule under
jittered intervals; spacing sweep k away from pi (grating-lobe death);
closed-loop steering with delayed feedback (mirror-follow join).
