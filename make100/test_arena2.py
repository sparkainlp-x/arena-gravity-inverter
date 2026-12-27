# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from arena2 import *

def test_steer_front():
    assert I_at(steer(30, POS3), 30, POS3) > 0.999

def test_topology_edges():
    assert topology_W('all')[1] == 72
    assert topology_W('adjacency')[1] == 24
    assert topology_W('star')[1] == 16

def test_flash_inverter():
    assert flash_accum(0.5, np.pi) > 0.999
    assert flash_accum(1.0, np.pi) < 0.001

def test_hex_sites():
    assert len(HEX) == 19 and len(POS5) == 25

if __name__ == '__main__':
    for f in [test_steer_front, test_topology_edges, test_flash_inverter, test_hex_sites]:
        f(); print(f.__name__, 'pass')
    print('4/4 pass')
