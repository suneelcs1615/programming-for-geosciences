# Chapter 13: Scientific Graphics

import numpy as np
import matplotlib.pyplot as plt

z = np.linspace(0, 5, 50)
fig, ax = plt.subplots(figsize=(5, 3.4))
for grad in (20, 30, 40):
    ax.plot(25 + grad * z, z, label=f"{grad} °C/km")
ax.invert_yaxis()
ax.set_xlabel("Temperature (°C)")
ax.set_ylabel("Depth (km)")
ax.set_title("Linear geotherms")
ax.legend()
plt.show()

por = np.array([0.05, 0.08, 0.12, 0.15, 0.19, 0.23])
rho = np.array([2.62, 2.55, 2.49, 2.40, 2.33, 2.25])
m, c = np.polyfit(por, rho, 1)
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.scatter(por, rho, label="samples")
ax.plot(por, m * por + c, label="best fit")
ax.set_xlabel("Porosity (fraction)")
ax.set_ylabel("Bulk density (g/cm³)")
ax.legend()
plt.show()
print(f"density = {m:.2f} × porosity + {c:.2f}")

rocks = ["Granite", "Sandstone", "Shale", "Limestone"]
dens = [2.65, 2.30, 2.40, 2.55]
fig, ax = plt.subplots(figsize=(5, 3))
ax.bar(rocks, dens, color="#2A9D8F")
ax.set_ylabel("Density (g/cm³)")
plt.show()

x = y = np.linspace(0, 10, 80)
X, Y = np.meshgrid(x, y)
H = (500 + 120 * np.exp(-((X-4)**2 + (Y-6)**2) / 6)
     - 60 * np.exp(-((X-7)**2 + (Y-3)**2) / 4))
fig, ax = plt.subplots(figsize=(5, 3.8))
cs = ax.contourf(X, Y, H, 14, cmap="terrain")
ax.contour(X, Y, H, 14, colors="k", linewidths=0.4)
fig.colorbar(cs, label="Elevation (m)")
ax.set_xlabel("Easting (km)")
ax.set_ylabel("Northing (km)")
ax.set_aspect("equal")
plt.show()

size = np.array([0.004, 0.0625, 0.25, 1, 4])
speed = np.array([0.0015, 0.35, 3.5, 12, 30])
fig, ax = plt.subplots(figsize=(5, 3))
ax.loglog(size, speed, "o-")
ax.set_xlabel("Grain size (mm)"); ax.set_ylabel("Settling speed (cm/s)")
ax.grid(True, which="both", alpha=0.3)
plt.show()

def tern(a, b, c):
    t = a + b + c
    return (b + 0.5 * c) / t, (3**0.5 / 2) * c / t

fig, ax = plt.subplots(figsize=(4.2, 3.8))
ax.plot([0, 1, 0.5, 0], [0, 0, 3**0.5/2, 0], "k")
for q, f, l in [(70, 15, 15), (30, 50, 20), (10, 20, 70)]:
    ax.plot(*tern(q, f, l), "o", ms=9)
ax.text(0, -.06, "Quartz"); ax.text(.82, -.06, "Feldspar")
ax.text(.42, .9, "Lithics"); ax.axis("off"); ax.set_aspect("equal")
plt.show()
