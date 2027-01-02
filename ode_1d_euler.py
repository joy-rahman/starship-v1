#31/12/2026 à 13h20-15h20(y compris fabrication du code, run, compréhension des equations)

import numpy as np
from src.sizing import G0, calc_dv

m0 = 2_191_000.0
mf = 156_000.0
isp = 348.0
thrust = 2520.0 * 1000.0 * G0
mdot = thrust / (isp * G0)

#conditions initiales au décollage
t = 0.0
h = 0.0
v = 0.0
m = m0
dt = 0.00001

while m > mf + 1e-6:
    dt_step = min(dt, (m-mf) / mdot)
    a = (thrust / m) - G0

    h = h + v * dt_step
    v = v + a * dt_step
    m = m - mdot * dt_step
    t = t + dt_step

t_burn = (m0 - mf) / mdot
dv_ideal = calc_dv(m0, mf, isp)
v_exact = dv_ideal - G0 * t_burn
err_v = v - v_exact
err_pct = 100.0 * abs(err_v) / v_exact

h = h / 1000    #conversion de h en km avant affichage



print(f"Step of Delta-t: {dt:.5f} s")
print(f"Time: {t:.5f} s")
print(f"Altitude h: {h:.2f} km")
print(f"speed v: {v:.2f} m/s")
print(f"Exact speed v_exact: {v_exact:.2f} m/s")
print(f"Error of v (err_v): {err_v:.2f} m/s")
print(f"Error of v (err_pct): {err_pct:.2f} %")



