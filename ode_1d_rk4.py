#commencé le 31/12/2026 à 15h40-16h05 puis 01/01/2027 2223 à 2308
#01/01/2027 2308-23-23 lecture des consignes, début code 2323-2358
#de 2358 - 0110

import numpy as np
from src.sizing import G0, calc_dv
import matplotlib.pyplot as plt 
from src.ascent_1d import simulate_1d_vacuum




m0 = 2_191_000.0
mf = 156_000.0
isp = 348.0
thrust = 2520.0 * 1000.0 * G0
mdot = thrust / (isp * G0)

#------------------------------------

res = simulate_1d_vacuum(m0, mf, isp, thrust, dt=1.0)

t = np.array(res["t"])
h = np.array(res["h"])
v = np.array(res["v"])
g = np.array(res["g"])


#-------------------------------------

t_burn = (m0 - mf) / mdot
dv_ideal = calc_dv(m0, mf, isp)
v_exact = dv_ideal - G0 * t_burn
err_v = v[-1] - v_exact
err_pct = 100.0 * abs(err_v) / v_exact

h = h / 1000    #conversion de h en km avant affichage




print(f"Time: {t[-1]:.4f} s")
print(f"Altitude h: {h[-1]:.2f} km")
print(f"speed v: {v[-1]:.2f} m/s")
print(f"Exact speed v_exact: {v_exact:.2f} m/s")
print(f"Error of v (err_v): {err_v:.4f} m/s")
print(f"Error of v (err_pct): {err_pct:.6f} %")


################################################################

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

#===cette partie du code je n'avais aucune iddé j'ai tout oublié et jsp quoi ecrire, j'ai demandé à un gemini de google search de me faire pour pas perdre du temps

# === Panneau gauche (ax1) : Altitude ===
ax1.plot(t, h, color="royalblue", linewidth=2, label="Altitude")
ax1.axhline(100, color="dimgray", linestyle="--", label="Kármán Line (100 km)")
ax1.set_title("1D Vacuum Ascent: Altitude vs. Time")
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Altitude (km)")
ax1.grid(True, linestyle=":", alpha=0.7)
ax1.legend()

# === Panneau droit (ax2) : Facteur de charge (G) ===
ax2.plot(t, g, color="darkorange", linewidth=2, label="Thrust Load Factor")
ax2.axhline(3.5, color="crimson", linestyle="--", label="Crewed P2P Limit (3.5 g)")
ax2.set_title("1D Vacuum Ascent: Load Factor vs. Time")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Load Factor (g)")
ax2.grid(True, linestyle=":", alpha=0.7)
ax2.legend()

#==================================================
fig.tight_layout()
fig.savefig("day4_1d_vacuum_ascent.png", dpi=200)
plt.close(fig)
print("Figure saved")
