# Chapter 11: NumPy Arrays

import numpy as np
z = np.linspace(0, 5, 6)            # km
T = 25 + 25 * z
P = 2700 * 9.81 * z * 1000 / 1e6    # MPa
print(z)
print(T)
print(P.round(1))

numbers = [1, 2, 3]
print(numbers * 2)            # a list is repeated
print(np.array(numbers) * 2)  # an array is multiplied

print(z[T > 80])
print(f"Mean T = {T.mean():.1f}, max P = {P.max():.1f}")

elev = np.array([[512, 520, 531],
                 [508, 515, 527],
                 [501, 509, 522]])      # m
print("Shape:", elev.shape)
print("Row means:", elev.mean(axis=1).round(1))
print("Relief:", elev.max() - elev.min(), "m")
dz_dy, dz_dx = np.gradient(elev, 100)   # 100 m spacing
slope = np.degrees(np.arctan(np.hypot(dz_dx, dz_dy)))
print("Slope at centre:", slope[1, 1].round(1), "degrees")

lat = np.radians(np.array([0, 17.4, 45, 90]))
g = 9.780327 * (1 + 0.0053024 * np.sin(lat) ** 2
                - 0.0000058 * np.sin(2 * lat) ** 2)
print(g.round(4))

por = np.array([0.18, 0.21, np.nan, 0.16])
print(np.nanmean(por).round(3))

band = np.zeros((1000, 1000), dtype=np.uint16)
print(band.dtype, band.nbytes / 1e6, "MB")
a = np.array([200, 100], dtype=np.uint8)
print(a + a)                      # overflow wraps around
print(a.astype(int) + a)

table = np.array([[10.0, 1.0], [20.0, 2.0], [30.0, 3.0]])
print(table - table.mean(axis=0))     # centre each column

rng = np.random.default_rng(2026)
noise = rng.normal(0, 1, 10000)
print(noise.mean().round(3), noise.std().round(3))

import time
v = np.arange(1_000_000, dtype=float)
t = time.perf_counter(); s = 0.0
for x in v:
    s += x * x
loop = time.perf_counter() - t
t = time.perf_counter(); s2 = np.sum(v * v)
vec = time.perf_counter() - t
print("same answer:", np.isclose(s, s2), "| vectorised faster:", vec < loop)
