import numpy as np
import pytest
from src.sizing import calc_dv, calc_edl, calc_twr


def test_dv_known_value():
    assert calc_dv(2245.5,185.5, 348.0) == pytest.approx(8510.04, abs=0.01)

def test_dv_numpy_array():

    m0 = np.array([2215.5, 2245.5])
    mf = np.array([155.5, 185.5])

    dv = calc_dv(m0, mf, 348.0)

    assert dv[0] == pytest.approx(9066.17, abs=0.01)
    assert dv[1] == pytest.approx(8510.04, abs=0.01)



def test_dv_invalid_masses():
    with pytest.raises(ValueError):
        calc_dv(100.0, 200.0, 348.0)
    with pytest.raises(ValueError):
        calc_dv(100.0, 0.0, 348.0)


def test_twr_known_and_invalid():
    assert calc_twr(2520.0, 2245.5) == pytest.approx(1.1222, abs=1e-3)
    with pytest.raises(ValueError):
        calc_twr(2520.0, 0.0)


def test_edl_invariants():
    assert calc_edl(131.0, dv_edl=0.0) == pytest.approx(0.0)
    
    assert calc_edl(131.0) == pytest.approx(24.27, abs=0.05)

    assert calc_edl(262.0) == pytest.approx(2.0 * calc_edl(131.0), rel=1e-6)


        
