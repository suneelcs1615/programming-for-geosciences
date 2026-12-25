# Chapter 24: Electrical and Electromagnetic Methods

import numpy as np
import matplotlib.pyplot as plt
for a, V, I in [(2, 0.80, 0.10), (10, 0.12, 0.10)]:
    print(f"a = {a:>2} m : {2 * np.pi * a * V / I:6.1f} ohm m")

def wenner(a, r1, r2, h, terms=200):
    k = (r2 - r1) / (r2 + r1)
    n = np.arange(1, terms)[:, None]
    s = k**n * (1/np.sqrt(1 + (2*n*h/a)**2)
                - 1/np.sqrt(4 + (2*n*h/a)**2))
    return r1 * (1 + 4 * s.sum(axis=0))

a = np.logspace(0, 2.3, 20)
fig, ax = plt.subplots(figsize=(5, 3.2))
for r2 in (500, 100, 20):
    ax.loglog(a, wenner(a, 100, r2, 8), "o-", label=f"r2 = {r2}")
ax.set_xlabel("spacing a (m)"); ax.set_ylabel("apparent resistivity")
ax.legend(); plt.show()

from scipy.optimize import least_squares
rng = np.random.default_rng(8)
data = wenner(a, 120, 30, 12) * rng.normal(1, 0.03, a.size)
fit = least_squares(
    lambda p: np.log(wenner(a, *np.exp(p))) - np.log(data),
    np.log([50, 50, 5]))
r1, r2, h = np.exp(fit.x)
print(f"r1 {r1:.0f}, r2 {r2:.0f} ohm m, thickness {h:.1f} m")
