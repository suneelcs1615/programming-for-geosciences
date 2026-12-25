# Chapter 20: Geomorphology and Terrain Analysis

import numpy as np
import matplotlib.pyplot as plt
x = y = np.linspace(0, 3000, 101)            # 30 m cells
X, Y = np.meshgrid(x, y)
dem = 300 + 0.04 * Y + 0.0001 * (X - 1500) ** 2
dy, dx = np.gradient(dem, 30)
slope = np.degrees(np.arctan(np.hypot(dx, dy)))
aspect = np.degrees(np.arctan2(-dx, -dy)) % 360   # downslope azimuth
print(f"max slope {slope.max():.1f} deg")
print(f"aspect on valley floor {aspect[50, 50]:.0f} deg")

az, alt = np.radians(315), np.radians(45)
s = np.radians(slope); a = np.radians(aspect)
shade = (np.sin(alt) * np.cos(s)
         + np.cos(alt) * np.sin(s) * np.cos(az - a))
fig, ax = plt.subplots(figsize=(4.2, 3.6))
ax.imshow(shade, cmap="gray", origin="lower")
ax.contour(dem, 10, colors="orange", linewidths=0.6)
plt.show()

flow = np.ones_like(dem)
n = len(dem)
for k in np.argsort(dem, axis=None)[::-1]:      # high to low
    i, j = divmod(k, n)
    best, drop = None, 0
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            a, b = i + di, j + dj
            if (di or dj) and 0 <= a < n and 0 <= b < n:
                d = (dem[i, j] - dem[a, b]) / np.hypot(di, dj)
                if d > drop:
                    best, drop = (a, b), d
    if best:
        flow[best] += flow[i, j]
fig, ax = plt.subplots(figsize=(4.2, 3.6))
ax.imshow(np.log10(flow), cmap="Blues", origin="lower")
plt.show()
print("largest contributing area (km2):", round(flow.max() * 900 / 1e6, 2))
