import numpy as np
import matplotlib.pyplot as plt

from src.sizing import calc_dv, calc_edl


B = {
    "name": "Config B (6 SL R3,280tf)",
    "m_dry": 125.0,
    "m_prop": 1275.0,
    "isp": 348.0,
    "thrust_tf":1680.0,
}

C1 = {
    "name": "Config C (9 SL R3,280tf)",
    "m_dry": 131.0,
    "m_prop": 2060.0,
    "isp": 348.0,
    "thrust_tf": 2520.0,
}

C2 = {
    "name": "Config C+ (9 SL R4,300tf)",
    "m_dry": 131.0,
    "m_prop": 2300.0,
    "isp": 350.0,
    "thrust_tf": 2700.0
}

configs = [B, C1, C2]


payloads = np.linspace(0, 80, 801)
fig, ax = plt.subplots(figsize=(9, 5))

for ship in configs:
    m_land = ship["m_dry"] + payloads
    m_edl = calc_edl(m_land)
    m_final = m_land + m_edl
    m_total = ship["m_prop"] + m_land
    isp = ship["isp"]

    dv = calc_dv(m_total, m_final, isp)
    ax.plot(payloads, dv, linewidth=2, label=ship["name"])

ax.axhline(8700, color="crimson", linestyle="--", label="Trans-Pacific (8700 m/s)" )
ax.axhline(8000, color="dimgray", linestyle="--", label="Trans-Eurasian (8000 m/s)")

ax.set_title("Delta-V vs payload")
ax.set_xlabel("Payload mass (t)")
ax.set_ylabel("Ideal Delta-V (m/s)")
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend()

fig.tight_layout()   #ca recadre tout et à mettre à la fin systématiquement


fig.savefig("Realistic_model_deltaV_vs_80t_payload.png",dpi=300)
plt.close(fig)

print("Figure saved.")

