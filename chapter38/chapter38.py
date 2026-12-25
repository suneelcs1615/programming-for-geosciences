# Chapter 38: Capstone Projects

import numpy as np
import pandas as pd

well = pd.DataFrame({
    "bed": ["alluvium", "sandstone", "shale", "limestone",
            "shale 2"],
    "thick_m": [200, 900, 800, 700, 900],
    "rho": [1900, 2300, 2400, 2600, 2450]})
well["base_m"] = well["thick_m"].cumsum()
well["P_MPa"] = (well["rho"] * 9.81 * well["thick_m"]).cumsum()/1e6
well["T_C"] = 25 + 30 * well["base_m"] / 1000
well["oil_window"] = well["T_C"].between(60, 120)
print(well.round(1).to_string(index=False))

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(4.5, 3.2))
ax.plot(well["T_C"], well["base_m"], "o-")
ax.axvspan(60, 120, alpha=0.2, color="orange")
ax.invert_yaxis()
ax.set_xlabel("Temperature (°C)")
ax.set_ylabel("Depth of bed base (m)")
plt.show()
