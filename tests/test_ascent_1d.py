import pytest
from src.ascent_1d import simulate_1d_vacuum
from src.sizing import G0, calc_dv


def test_rk4_matches_analytical_velocity():
    
    M0 = 2_191_000.0
    MF = 156_000.0
    ISP = 348.0
    THRUST = 2520.0 * 1000.0 * G0
    res = simulate_1d_vacuum(M0, MF, ISP, THRUST, dt=1.0)

    mdot = THRUST / (ISP * G0)
    t_burn = (M0 - MF) / mdot
    v_exact = calc_dv(M0, MF, ISP) - G0 * t_burn

    assert res["t"][-1] == pytest.approx(t_burn, rel=1e-6)
    assert res["v"][-1] == pytest.approx(v_exact, rel=1e-4)


def test_rk4_matches_analytical_altitude():
    M0 = 2_191_000.0
    MF = 156_000.0
    ISP = 348.0
    THRUST = 2520.0 * 1000.0 * G0
    res = simulate_1d_vacuum(M0, MF, ISP, THRUST, dt=1.0)
    assert res["h"][-1] == pytest.approx(377_559.1, abs=5.0)

def test_load_factor_bounds():
    M0 = 2_191_000.0
    MF = 156_000.0
    ISP = 348.0
    THRUST = 2520.0 * 1000.0 * G0
    res = simulate_1d_vacuum(M0, MF, ISP, THRUST, dt=1.0)
    assert res["g"][0] == pytest.approx(THRUST / (M0 * G0), rel=1e-6)
    assert res["g"][-1] == pytest.approx(THRUST / (MF * G0), rel=1e-6)

def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        simulate_1d_vacuum(100.0, 200.0, 348.0, 5000.0)
    with pytest.raises(ValueError):
        simulate_1d_vacuum(100.0, 0.0, 348.0, 5000.0)
    with pytest.raises(ValueError):
        simulate_1d_vacuum(1000.0, 100.0, 348.0, 5000.0)




