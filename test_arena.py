# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from arena import *
def test_global_flip():
    _,a=profile(inverter_phases((1,1,1))); _,b=profile(inverter_phases((-1,-1,-1)))
    assert np.abs(a-b).max()<1e-12
def test_flash():
    assert flash_accum(1.0)>0.99 and flash_accum(0.5)<0.01 and flash_accum(0.5,True)>0.99
def test_middle_inverter():
    assert profile(inverter_phases((1,-1,1)))[1].max()>0.9
if __name__=='__main__':
    test_global_flip(); test_flash(); test_middle_inverter(); print('3/3 pass')
