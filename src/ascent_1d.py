import numpy as np
from src.sizing import G0

def deriv(state, thrust, mdot):
    h, v, m = state                # 1. On ouvre la boîte d'état [h, v, m]
    dh_dt = v                      # 2. On calcule les 3 dérivées temporelles (SANS * dt)
    dv_dt = (thrust / m) - G0
    dm_dt = -mdot
    return np.array([dh_dt, dv_dt, dm_dt])  # 3. On remballe les 3 dérivées dans un vecteur

def rk4_step(state, dt_step, thrust, mdot):
    k1 = deriv(state, thrust, mdot)
    k2 = deriv(state + 0.5 * dt_step * k1, thrust, mdot)
    k3 = deriv(state + 0.5 * dt_step * k2, thrust, mdot)
    k4 = deriv(state + dt_step * k3, thrust, mdot)

    return state + (dt_step / 6.0) * (k1 + 2.0*k2 + 2.0*k3 + k4)


def simulate_1d_vacuum(m0, mf, isp, thrust, dt=1.0):
    if m0 <= mf:
        raise ValueError("m0 must ne greater than mf")
    if mf <= 0:
        raise ValueError("mf must be positive")
    if thrust <= m0*G0:
        raise ValueError("Thrust must exceed liftoff weight (TWR > 1)")
    
    mdot = thrust / (isp * G0)
    
    state = np.array([0.0, 0.0, m0])
    t = 0
    
    t_list = []
    h_list = []
    v_list = []
    g_list = []

    while state[2] > mf + 1e-6:
        t_list.append(t)
        h_list.append(state[0])
        v_list.append(state[1])
        g_list.append(thrust / (state[2] * G0))

        dt_step = min(dt, (state[2] - mf) / mdot)
        state = rk4_step(state, dt_step, thrust, mdot)
        t = t + dt_step

    t_list.append(t)
    h_list.append(state[0])
    v_list.append(state[1])
    g_list.append(thrust / (state[2] * G0))

    return {
        "t": np.array(t_list),
        "h": np.array(h_list),
        "v": np.array(v_list),
        "g": np.array(g_list)
    }


