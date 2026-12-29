import math

G0        = 9.80665
m_payload = 30.0
m_edl     = 24.5
#isp       = 348

def calc_dv(m0,mf,isp):
    if m0 <= mf:
        raise ValueError("Liftoff mass(m0) must be greater than landing mass(mf)")
    return isp * G0 * math.log(m0/mf)

def calc_twr(thrust_tf,m0):
    return thrust_tf/m0


B = {
    "name": "Config B(6 SL R3,280tf)",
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

configs = [B,C1,C2]

print("Starship Configuration    | Liftoff Mass |  TWR  |   Delta-V | OK?")

for ship in configs:
    m_final = ship["m_dry"] + m_edl + m_payload
    m_total = m_final + ship["m_prop"]

    twr = calc_twr(ship["thrust_tf"],m_total)
    delta_v = calc_dv(m_total,m_final,ship["isp"])

    if twr >= 1.15:
        status = "OK"
    else:
        status = "LOW TWR"
    print(f"{ship['name']:25s} | {m_total:12.1f} | {twr:5.2f} | {delta_v:9.2f} | {status:4s} ")
