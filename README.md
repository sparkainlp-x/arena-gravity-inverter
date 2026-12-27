<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Arena Gravity Inverter

Sparky flips three light doors plus and minus and checks which way the light pushes. 🦫💙

Classical toy simulation only. "Gravity" = inverse-square phase-coupling proxy.
"Propulsion" = momentum-flux / front-back intensity asymmetry proxy.
No claim about nature, gravity, spacetime, or real propulsion.
Breaks kept in the record. Zero external replication.

## Play the game 🎮

[Arena Gravity Inverter — Game](game.html) — flip the inverter, choose coupling
and interval, steer the beam. Every choice is a matching law.

## Design

3×3 arena grid, rows = 3 arena loops, flash loops with time intervals,
+/− polarity inverter per arena, Kuramoto coupling W ~ 1/(d²+0.25).

## Scores

- Base V1: **16/16 + 16/16**, fresh disjoint seed sets, prereg frozen + sha256, tests 3/3.
- Make100 V2: **18/18 + 18/18** (V1 13/18 + 12/18 breaks kept), tests 4/4. See `make100/`.

## Measured laws

- Coupling syncs: R 0.30 → 0.67 → 0.98. Coherence costs diversity.
- Repulsive coupling anti-syncs (R 0.10). The sign of coupling is a gate.
- **Inverter is timing, not magic:** alternating +/− rescues half-period
  accumulation to 1.0 and destroys period accumulation to 0.0.
- Middle-arena inverter (+−+) peak 1.0 vs all-plus 0.111. Position matters.
  Global flip diff exactly 0.0: relative polarity is everything.
- Steering trim 30° asymmetry 0.874. Direction from phase gradient, not power.
- Closed-loop prediction 0.978 vs delayed 0.732 vs static 0.252.
  Prediction refunds delay.
- Adaptive inverter learned 1.0 vs best fixed 0.25, identified in 4 trials.
- Hex spacing 0.8 asymmetry 0.970. Spacing is a gate.
- Sequential rotation D 0.622; static 120° offsets beam backwards (−0.269).
  Direction is sequence, not power.
- Dual-gate join: forged steering delta exactly 0.0. Metric never gates.

Every win is a matching law; mismatches flip sign, not just lose a little.

## Run

```bash
python3 audit.py
python3 test_arena.py
cd make100 && python3 audit.py v2 && python3 test_arena2.py
```

## Honest limits

Exact 0.0/1.0 values are architectural phasor identities at k=π spacing.
Kuramoto inverse-square is a chosen proxy, not gravity. Asymmetry is not
thrust. Toy parameters assumed. Zero external replication — first clean
run gets named.

Fredericton · Disability-led · AI for humanity 🇨🇦
No one left behind. 💙
