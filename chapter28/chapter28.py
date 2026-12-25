# Chapter 28: Environmental, Engineering and Planetary Geoscience

import numpy as np
import matplotlib.pyplot as plt
def plume(x, t, M=1000, v=0.5, D=1.0):
    return M / np.sqrt(4*np.pi*D*t) * np.exp(-(x - v*t)**2 / (4*D*t))

x = np.linspace(0, 200, 400)
fig, ax = plt.subplots(figsize=(5, 3))
for day in (20, 80, 200):
    ax.plot(x, plume(x, day), label=f"{day} days")
ax.set_xlabel("distance (m)"); ax.set_ylabel("concentration")
ax.legend(); plt.show()

wet, dry = 215.0, 180.0           # grams
LL, PL = 48, 22                   # liquid and plastic limits, %
w = 100 * (wet - dry) / dry
PI = LL - PL
print(f"water content {w:.1f} %, plasticity index {PI}")
print("consistency index:", round((LL - w) / PI, 2))

import numpy as np
import matplotlib.pyplot as plt

G = 6.674e-11
R, Rc = 6371e3, 3480e3              # m
r = np.linspace(1, R, 4000)
rho = np.where(r <= Rc, 11000, 4500)
dr = r[1] - r[0]
M = np.cumsum(4 * np.pi * r**2 * rho * dr)
g = G * M / r**2
dP = rho * g * dr
P = np.cumsum(dP[::-1])[::-1]       # integrate from surface
i = np.searchsorted(r, Rc)
print(f"Model mass         = {M[-1]:.2e} kg")
print(f"Surface gravity    = {g[-1]:.2f} m/s2")
print(f"Core-mantle P      = {P[i]/1e9:.0f} GPa")
print(f"Central pressure   = {P[0]/1e9:.0f} GPa")

depth = (R - r) / 1e3
fig, ax = plt.subplots(1, 2, figsize=(6, 3.4), sharey=True)
ax[0].plot(g, depth); ax[0].set_xlabel("g (m/s²)")
ax[1].plot(P / 1e9, depth); ax[1].set_xlabel("P (GPa)")
ax[0].set_ylabel("Depth (km)")
ax[0].invert_yaxis()
plt.show()

T0, q0, k, A = 15, 0.065, 2.5, 1.0e-6   # SI units
for z in [0, 10e3, 20e3, 30e3]:
    T = T0 + q0 * z / k - A * z**2 / (2 * k)
    print(f"{z/1e3:>4.0f} km : {T:6.1f} °C")

rng = np.random.default_rng(13)
old = (rng.pareto(2, 800) + 1)
young = (rng.pareto(2, 200) + 1)             # diameters, km
area = 10_000                                # km2
for d in (1, 2, 5):
    print(f"D>={d} km: old {(old>=d).sum()/area:.4f}, "
          f"young {(young>=d).sum()/area:.4f} per km2")
