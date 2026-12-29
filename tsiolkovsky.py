import math

G0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_edl = 24.5
thrust_tf = 2520.0

payloads = [0, 10, 20, 30, 40, 50, 70]

#mf = m_dry + m_payload + m_edl
#m0 = mf + m_prop   #inutile car m0 et mf sont des variables muettes


def calc_dv(m0,mf,isp):
    if m0 <= mf:
        raise ValueError("m0 must be greater than mf")
    return isp * G0 * math.log(m0/mf)

def calc_twr(thrust_tf,m0):
    return thrust_tf / m0



print("Payload | Liftoff Mass | TWR  | Delta-V | Flight Profile")
for m_payload in payloads:
    m_final = m_dry + m_payload + m_edl
    m_total = m_final + m_prop

    twr     = calc_twr(thrust_tf,m_total)
    delta_v = calc_dv(m_total,m_final,isp)

    if delta_v >= 8700:
        mission = "Trans-Pacific"
    elif delta_v >= 8000:
        mission = "Trans-Eurasian"
    else:
        mission = "Trans-Atlantic"
    
    print(f"{m_payload:4.1f} t  | {m_total:10.1f} t | {twr:.2f} | {delta_v:7.2f} m/s | {mission}")

print(f"{calc_dv(2431.0, 156.0, 350.0):.2f} m/s of deltaV with raptor V4")  # ici isp local = 350.0, même si isp global = 348.0





































""" code version 3 // Define functions
import math

G0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_edl = 24.5
thrust_tf = 2520.0

payloads = [0, 10, 20, 30, 40, 50, 70]

#mf = m_dry + m_payload + m_edl
#m0 = mf + m_prop   #inutile car m0 et mf sont des variables muettes


def calc_dv(m0,mf,isp):
    if m0 <= mf:
        raise ValueError("m0 must be greater than mf")
    return isp * G0 * math.log(m0/mf)

def calc_twr(thrust_tf,m0):
    return thrust_tf / m0



print("Payload | Liftoff Mass | TWR  | Delta-V | Flight Profile")
for m_payload in payloads:
    m_final = m_dry + m_payload + m_edl
    m_total = m_final + m_prop

    twr     = calc_twr(thrust_tf,m_total)
    delta_v = calc_dv(m_total,m_final,isp)

    if delta_v >= 8700:
        mission = "Trans-Pacific"
    elif delta_v >= 8000:
        mission = "Trans-Eurasian"
    else:
        mission = "Trans-Atlantic"
    
    print(f"{m_payload:4.1f} t  | {m_total:10.1f} t | {twr:.2f} | {delta_v:7.2f} m/s | {mission}")

print(f"{calc_dv(2431.0, 156.0, 350.0):.2f} m/s of deltaV with raptor V4")  # ici isp local = 350.0, même si isp global = 348.0

"""




















""" code version 2  List and 
import math

G0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_edl = 24.5
thrust_tf = 2520.0

payloads = [0, 10, 20, 30, 40, 50, 70]


print("Payload | Liftoff Mass | TWR  | Delta-V | Flight Profile")
for m_payload in payloads:
    
    m_final = m_dry + m_payload + m_edl
    m_total = m_final + m_prop
    mass_ratio = m_total / m_final
    twr = thrust_tf / m_total
    delta_v = isp * g0 * math.log(mass_ratio)
    if delta_v >= 8700:
        mission = "Trans-Pacific"
    elif delta_v >= 8000:
        mission = "Trans-Eurasian"
    else:
        mission = "Trans-Atlantic"
    
    print(f"{m_payload:4.1f} t  | {m_total:10.1f} t | {twr:.2f} | {delta_v:7.2f} m/s | {mission}")


"""
















"""
code version 1

import math

g0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_payload = 30.0
m_edl = 24.5
thrust_tf = 2520.0

m_final = m_dry + m_payload + m_edl
m_total = m_final + m_prop

mass_ratio = m_total / m_final
twr = thrust_tf / m_total

delta_v = isp * g0 * math.log(mass_ratio)

print(f"Total mass at liftoff:{m_total:.1f} t")
print(f"liftoff/landing mass ratio: {mass_ratio:.2f} ")
print(f"Delta-V: {delta_v:.2f} m/s")
print(f"TWR: {twr:.2f} ")
"""
