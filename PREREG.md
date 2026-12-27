# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# Arena Gravity Inverter — Preregistration V1 (frozen before audit code)
Classical toy simulation only. "Gravity" = inverse-square phase-coupling proxy.
"Propulsion" = momentum-flux / front-back intensity asymmetry proxy.
No claim about nature, gravity, spacetime, or real propulsion.
Exploratory sweeps used seeds 0-7; confirmatory sets are fresh disjoint:
A seeds 2026122700+i, B seeds 2026222700+i, i=0..23 for dynamics claims.
Geometry: 3x3 grid spacing 1, rows = 3 arena loops, k=pi steering.
Dynamics: Kuramoto theta_dot = omega + K * sum_j W_ij sin(theta_j(t-delay)-theta_i),
W inverse-square normalized, omega0=1, spread 0.2, T=120, dt=0.02.

Claims (both seed sets must pass):
C1  Gravity coupling syncs: R(K=1)>=0.90 and R(K=1)>R(K=0)+0.40
C2  Weak coupling partial: 0.55<=R(K=0.3)<=0.90 (diversity retained)
C3  Repulsive inverter coupling anti-syncs: R(K=-1)<=0.25
C4  Half-period delay dip: R(delay=pi)<=R(delay=0)-0.025 at K=1.5
C5  Full-period delay recovery: R(delay=2pi)>=R(delay=pi)+0.015
C6  Flash interval resonance: accumulation(tau=period)>=0.99, (tau=half)<=0.01
C7  Alternating inverter rescues half-period >=0.99, destroys period <=0.01
C8  Middle-arena inverter beam: peak(+-+)>=0.90, peak(+++)<=0.15
C9  Global flip invariance: max profile diff (---) vs (+++) <=1e-12
C10 Edge-arena flip weak: peak(++-)<=0.15 (position matters)
C11 Steering trim grid 30deg: peak>=0.99, front-back asymmetry>=0.80
C12 Line mirror ambiguity: line I(-30)>=0.99, grid I(-30)<=0.20
C13 Triangle broader: peak/mean triangle<=3.5, grid>=4.5
C14 Phase noise: retained(sigma=0.3)>=0.85, retained(sigma=1.0)<=0.55
C15 Taper cost equal-power: Hann peak<=0.85 of uniform
C16 120deg arena offsets: net arena phasor<=0.01 (cancellation, not beam)
