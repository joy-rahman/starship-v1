import numpy as np
import matplotlib.pyplot as plt

G0 = 9.80665
isp = 348.0
m_edl = 24.5


def calc_dv(m0,mf,isp):
    if np.any(m0 <= mf):
        raise ValueError("m0 must be greater than mf")
    return isp * G0 * np.log(m0 / mf)


#dict à définir B,C1 et C2 puis les regrouper sous une liste config = ...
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

Configs = [B, C1, C2]




payloads = np.linspace(0, 70, 701)


m_final = m_edl + m_dry + payloads
m_total = m_prop + m_final
dv = calc_dv(m_total, m_final, isp)




mask_pacific = dv >= 8700
pacific_pl = payloads[mask_pacific]
pacific_max = np.max(pacific_pl) 
#print("Masque:", mask_pacific)
print(f"Pacific Payloads valid: {pacific_pl}")
print(f"MAX Pacific Payload: {pacific_max:.1f}")

mask_eurasian = dv >= 8000
eurasian_pl = payloads[mask_eurasian]
eurasian_max = np.max(eurasian_pl)
#print("Mask:", mask_eurasian)
print(f"Eurasian Payloads valid: {eurasian_pl}")
print(f"MAX Eurasian Payload: {eurasian_max:.1f}")


#print(f"Payloads (t): {payloads}")
#print(np.round(dv,2))
#print(f"First (0 t): {dv[0]:.2f} m/s | Last (70 t): {dv[-1]:.2f} m/s")





















"""
import numpy as np

G0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_edl = 24.5

def calc_dv(m0,mf,isp):
    if np.any(m0 <= mf):
        raise ValueError("m0 must be greater than mf")
    return isp * G0 * np.log(m0 / mf)

payloads = np.linspace(0, 70, 701)


m_final = m_edl + m_dry + payloads
m_total = m_prop + m_final
dv = calc_dv(m_total, m_final, isp)


mask_pacific = dv >= 8700
pacific_pl = payloads[mask_pacific]
pacific_max = np.max(pacific_pl) 
#print("Masque:", mask_pacific)
print(f"Pacific Payloads valid: {pacific_pl}")
print(f"MAX Pacific Payload: {pacific_max:.1f}")

mask_eurasian = dv >= 8000
eurasian_pl = payloads[mask_eurasian]
eurasian_max = np.max(eurasian_pl)
#print("Mask:", mask_eurasian)
print(f"Eurasian Payloads valid: {eurasian_pl}")
print(f"MAX Eurasian Payload: {eurasian_max:.1f}")


#print(f"Payloads (t): {payloads}")
#print(np.round(dv,2))
#print(f"First (0 t): {dv[0]:.2f} m/s | Last (70 t): {dv[-1]:.2f} m/s")
"""






















"""
import numpy as np

G0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_edl = 24.5

def calc_dv(m0,mf,isp):
    if np.any(m0 <= mf):
        raise ValueError("m0 must be greater than mf")
    return isp * G0 * np.log(m0 / mf)

payloads = np.linspace(0, 70, 8)


m_final = m_edl + m_dry + payloads
m_total = m_prop + m_final
dv = calc_dv(m_total, m_final, isp)


mask_pacific = dv >= 8700
print("Masque:", mask_pacific)
print("Payloads valid:", payloads[mask_pacific])


print(f"Payloads (t): {payloads}")
print(np.round(dv,2))
print(f"First (0 t): {dv[0]:.2f} m/s | Last (70 t): {dv[-1]:.2f} m/s")

"""





























""" Version 1 / Day2  ======  27/12/2026
import numpy as np

G0 = 9.80665
isp = 348.0
m_dry = 131.0
m_prop = 2060.0
m_edl = 24.5

def calc_dv(m0,mf,isp):
    return isp * G0 * np.log(m0 / mf)

payloads = np.linspace(0, 70, 8)

m_final = m_edl + m_dry + payloads
m_total = m_prop + m_final
dv = calc_dv(m_total, m_final, isp)

print(f"Payloads (t): {payloads}")
print(np.round(dv,2))
print(f"First (0 t): {dv[0]:.2f} m/s | Last (70 t): {dv[-1]:.2f} m/s")


#test

print("test article:")
print(type(payloads))
print("m_final:", m_final)
print("Brut:", dv)
print("Indice 3 (30 t):", dv[3], "| Avant-dernier (-2):", dv[-2])


"""