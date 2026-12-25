# Chapter 26: Climate, Ocean and Cryosphere Data

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(11)
months = np.arange(480)                        # 40 years
year = 1985 + months / 12
temp = (27 + 4 * np.sin(2*np.pi*months/12) + 0.02 * months / 12
        + rng.normal(0, 0.4, 480))
table = temp.reshape(40, 12)
clim = table[:30].mean(axis=0)
anom = (table - clim).ravel()
annual = anom.reshape(40, 12).mean(axis=1)
(m, c), cov = np.polyfit(np.arange(40), annual, 1, cov=True)
print(f"trend {m*10:.2f} +/- {2*cov[0,0]**0.5*10:.2f} C per decade")
fig, ax = plt.subplots(2, 1, figsize=(6, 3.6))
ax[0].plot(year, temp, lw=0.6); ax[0].set_title("monthly temperature")
ax[1].bar(1985 + np.arange(40), annual); ax[1].set_title("annual anomaly")
plt.tight_layout(); plt.show()

lat = np.arange(-87.5, 90, 5)
field = 30 * np.cos(np.radians(lat)) ** 2 - 5
w = np.cos(np.radians(lat))
print(f"unweighted {field.mean():.1f}, "
      f"weighted {np.average(field, weights=w):.1f} C")
