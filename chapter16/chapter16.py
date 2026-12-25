# Chapter 16: Mineralogy and Petrology

oxides = {   # name: (wt %, molar mass, cations, oxygens)
    "SiO2": (40.0, 60.08, 1, 2),
    "FeO":  (13.8, 71.84, 1, 1),
    "MgO":  (46.2, 40.30, 1, 1)}
moles = {k: w / M for k, (w, M, c, o) in oxides.items()}
total_o = sum(moles[k] * oxides[k][3] for k in oxides)
factor = 4 / total_o
apfu = {k: moles[k] * oxides[k][2] * factor for k in oxides}
for k, v in apfu.items():
    print(f"{k:<5} {v:.3f} cations per 4 oxygens")
fo = 100 * apfu["MgO"] / (apfu["MgO"] + apfu["FeO"])
print(f"Forsterite content: Fo{fo:.0f}")

def volcanic_name(sio2):
    for limit, name in [(45, "picrobasalt or other"), (52, "basalt"),
                        (57, "basaltic andesite"), (63, "andesite"),
                        (77, "dacite or rhyolite")]:
        if sio2 < limit:
            return name
    return "outside this simple scheme"

import matplotlib.pyplot as plt
data = {"L1": (49.2, 2.9), "L2": (54.8, 4.1), "L3": (60.5, 5.0),
        "L4": (50.6, 3.3)}
fig, ax = plt.subplots(figsize=(5, 3.2))
for k, (s, a) in data.items():
    print(k, volcanic_name(s))
    ax.plot(s, a, "o"); ax.annotate(k, (s, a))
for x in (45, 52, 57, 63):
    ax.axvline(x, color="grey", lw=0.8)
ax.set_xlabel("SiO2 (wt %)"); ax.set_ylabel("Na2O + K2O (wt %)")
plt.show()

mode = {"quartz": (30, 2.65), "K-feldspar": (35, 2.56),
        "plagioclase": (27, 2.68), "biotite": (8, 3.0)}
rho = sum(v * d for v, d in mode.values()) / 100
print(f"Calculated granite density: {rho:.2f} g/cm3")

for n in (100, 400, 1600):
    p = 0.30
    print(n, "points: +/-", round(100 * (p * (1 - p) / n) ** 0.5, 1), "%")
