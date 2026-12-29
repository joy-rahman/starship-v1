import numpy as np

G0 = 9.80665


def calc_dv(m0, mf, isp):
    if np.any(m0 <= mf):
        raise ValueError("m0 must be greater than mf")
    if np.any(mf <= 0):
        raise ValueError("mf must be positive")
    return isp * G0 * np.log(m0 / mf)

def calc_twr(thrust, m0):
    if np.any(m0 <= 0):
        raise ValueError("m0 must be positive")
    return thrust / m0

def calc_edl(m_land, dv_edl=550.0, isp_edl=330.0):
    return m_land * (np.exp(dv_edl / (isp_edl * G0)) - 1.0)


