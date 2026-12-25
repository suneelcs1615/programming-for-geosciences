# Chapter 14: Statistics and Uncertainty

import numpy as np
import matplotlib.pyplot as plt
au = np.array([0.2, 0.3, 0.3, 0.4, 0.5, 0.6, 14.0])   # ppm
print(f"mean {au.mean():.2f}, median {np.median(au):.2f}")
q1, q3 = np.percentile(au, [25, 75])
print("outliers:", au[au > q3 + 1.5 * (q3 - q1)])

rng = np.random.default_rng(5)
k = rng.lognormal(mean=2, sigma=1, size=1000)
fig, ax = plt.subplots(1, 2, figsize=(6, 2.6))
ax[0].hist(k, bins=30); ax[0].set_title("raw values")
ax[1].hist(np.log10(k), bins=30); ax[1].set_title("log10 values")
plt.show()
print(f"mean {k.mean():.1f}, geometric mean "
      f"{np.exp(np.log(k).mean()):.1f}")

z = np.array([100, 200, 300, 400, 500])
T = np.array([28.1, 30.4, 33.2, 35.4, 38.0])
(m, c), cov = np.polyfit(z, T, 1, cov=True)
print(f"gradient {m*1000:.1f} +/- {cov[0,0]**0.5*1000:.1f} C/km")
print(f"surface temperature {c:.1f} C")

m = rng.normal(79.6, 0.1, 100_000)      # mass, g
V = rng.normal(30.0, 0.7, 100_000)      # volume, cm3
d = m / V
print(f"density {d.mean():.2f} +/- {d.std():.2f} g/cm3")
