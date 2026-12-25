# Chapter 35: Physics, Uncertainty and Responsible Use

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(20)
z = np.linspace(0.5, 3, 15)                       # km
T = 25 + 28 * z + rng.normal(0, 1.5, 15)
zz = np.linspace(0, 6, 100)
fig, ax = plt.subplots(figsize=(5, 3))
ax.plot(z, T, "ko")
for d, label in [(1, "linear (physics based)"), (5, "degree 5")]:
    p = np.polynomial.Polynomial.fit(z, T, d)
    print(f"{label:<24} at 6 km: {p(6):8.0f} C")
    ax.plot(zz, p(zz), label=label)
ax.set_ylim(0, 300); ax.legend(); plt.show()

preds = []
for _ in range(2000):
    i = rng.integers(0, 15, 15)
    preds.append(np.polyval(np.polyfit(z[i], T[i], 1), 4.0))
lo, hi = np.percentile(preds, [2.5, 97.5])
print(f"temperature at 4 km: {lo:.0f} to {hi:.0f} C (95 %)")
