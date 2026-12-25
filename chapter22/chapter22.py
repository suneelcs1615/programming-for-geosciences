# Chapter 22: Gravity and Magnetics

g_obs, g_theory, h, rho = 978300.0, 978450.0, 520.0, 2.67
free_air = g_obs - g_theory + 0.3086 * h
bouguer = free_air - 0.0419 * rho * h
print(f"Free-air anomaly = {free_air:.1f} mGal")
print(f"Bouguer anomaly  = {bouguer:.1f} mGal")

import numpy as np
import matplotlib.pyplot as plt
G = 6.674e-11
def sphere(x, z, R, drho):
    M = 4 / 3 * np.pi * R**3 * drho
    return G * M * z / (x**2 + z**2) ** 1.5 * 1e5      # mGal

x = np.linspace(-600, 600, 241)
fig, ax = plt.subplots(figsize=(5.2, 3))
for z, R in [(120, 60), (240, 95.2)]:
    g = sphere(x, z, R, 500)
    ax.plot(x, g, label=f"depth {z} m, radius {R:.0f} m")
    half = 2 * x[g >= g.max() / 2].max()
    print(f"z={z}: peak {g.max():.3f} mGal, half-width {half:.0f} m")
ax.set_xlabel("distance (m)"); ax.set_ylabel("anomaly (mGal)")
ax.legend(); plt.show()

obs = sphere(x, 150, 70, 500)
obs = obs + np.random.default_rng(2).normal(0, 0.001, x.size)
best = min((((sphere(x, z, R, 500) - obs) ** 2).sum(), z, R)
           for z in range(80, 251, 5) for R in range(40, 111, 2))
print(f"best depth {best[1]} m, radius {best[2]} m")
