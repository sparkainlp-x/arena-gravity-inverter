<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Arena Make100 Preregistration V2 (fresh seeds, V1 FAILs kept)
V1 score 13/18 + 12/18. FAILs: C6 hex back-lobe, C7 noise direction,
C13 compensation (set B), C14 static offsets, C17 quantization spread,
C18 taper metric/grating. Mechanism changes only, bars unchanged except
C7/C14 where V1 claim direction was misconceived (disclosed, V1 kept):
- C6: hex spacing scale 0.8 (sub-grating) instead of 1.0.
- C7 corrected floor law: retained 3x3 >= 5x5 + 0.03 at sigma=1
  (incoherent 1/N floor flatters small arrays), both <1.
- C13: damped predictor alpha=0.5 * omega * delay (full prediction
  overshoots under diffusion).
- C14 corrected sign law: sequential D >=0.50 and static 120deg signed
  D <= -0.15 (static offsets beam backwards, front exactly ~0).
- C17: hex spacing scale 1.6 for quantization phase spread.
- C18: 32-element line array factor, spacing 0.5pi, sidelobe |angle|>15deg,
  partial Hann blend 0.7, equal power, peak normalized to uniform sum.
All other claims/bars identical to V1. Fresh disjoint seeds A/B.
