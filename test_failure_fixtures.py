# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Named failure fixtures: the kept breaks, as tests. Each asserts the
mismatch really does collapse, so a replicator sees the same edges.
Classical toy simulation only; asymmetry is not thrust."""
import numpy as np
from arena import *

def peak(inv):
    return float(profile(inverter_phases(inv))[1].max())

def test_fixture_all_plus_collapses():
    # (+,+,+) peak 0.111 = 1/9, not 1.000: position, not power.
    assert abs(peak((1, 1, 1)) - 1 / 9) < 1e-9

def test_fixture_edge_inverter_collapses():
    # Flipping an edge row (+,+,-) also caps at 0.111.
    assert abs(peak((1, 1, -1)) - 1 / 9) < 1e-9

def test_fixture_middle_inverter_peak_one():
    assert abs(peak((1, -1, 1)) - 1.0) < 1e-9

def test_fixture_global_flip_delta_zero():
    _, a = profile(inverter_phases((1, -1, 1)))
    _, b = profile(inverter_phases((-1, 1, -1)))
    assert np.abs(a - b).max() < 1e-12  # math-exact 0, float ~4.4e-16

def test_fixture_half_period_cancels():
    assert flash_accum(0.5) < 0.01

def test_fixture_alternating_destroys_period():
    # Timing mismatch flips sign: alt inverter at full period -> 0.
    assert flash_accum(1.0, True) < 0.01
    assert flash_accum(0.5, True) > 0.99

def test_fixture_repulsive_coupling_antisyncs():
    r = float(np.mean([sync_R(-1.0, 0.0, 2026122700 + i) for i in range(8)]))
    assert r <= 0.25

def test_fixture_grid_mirror_collapses():
    ph = steer_phases(30)
    assert I_at(ph, -30) <= 0.20
    assert I_at(ph, 30) > 0.99

if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_fixture')]
    for t in tests:
        t(); print('pass', t.__name__)
    print(f'{len(tests)}/{len(tests)} failure fixtures pass')
