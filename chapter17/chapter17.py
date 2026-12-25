# Chapter 17: Geochemistry

import numpy as np
import matplotlib.pyplot as plt
el = ["La", "Ce", "Nd", "Sm", "Eu", "Gd", "Dy", "Er", "Yb"]
chon = np.array([.237, .613, .457, .148, .0563, .199, .246, .160, .161])
rock = np.array([30, 62, 28, 5.6, 1.2, 4.8, 4.2, 2.3, 2.1])
norm = rock / chon
fig, ax = plt.subplots(figsize=(5.2, 3.2))
ax.semilogy(el, norm, "o-"); ax.set_ylabel("sample / chondrite")
plt.show()
eu = norm[4] / np.sqrt(norm[3] * norm[5])
print(f"Eu anomaly Eu/Eu* = {eu:.2f}")
print(f"(La/Yb)N = {norm[0] / norm[-1]:.1f}")

cations = {"Ca": (80, 20.04), "Mg": (30, 12.15),
           "Na": (60, 22.99), "K": (5, 39.10)}
anions = {"HCO3": (300, 61.02), "Cl": (85, 35.45),
          "SO4": (70, 48.03), "NO3": (20, 62.00)}
c = sum(v / e for v, e in cations.values())
a = sum(v / e for v, e in anions.values())
print(f"cations {c:.2f} meq/L, anions {a:.2f} meq/L")
print(f"balance error {100 * (c - a) / (c + a):.1f} %")

half_life = 1.248e9                 # K-40, years
lam = np.log(2) / half_life
branch = 0.107                      # share decaying to Ar-40
ratio = 0.012                       # Ar-40* / K-40
age = np.log(1 + ratio / branch) / lam
print(f"Age = {age/1e6:.0f} million years")

f = np.linspace(0, 1, 5)
river, sea = 10.0, 19000.0          # chloride, mg/L
for frac, cl in zip(f, f * sea + (1 - f) * river):
    print(f"seawater {frac:4.0%} : Cl {cl:8.0f} mg/L")
