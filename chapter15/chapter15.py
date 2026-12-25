# Chapter 15: Coordinates and Vector Maps

def utm_zone(lon):
    return int((lon + 180) // 6) + 1

for place, lon in [("Mumbai", 72.9), ("Hyderabad", 78.5),
                   ("Kolkata", 88.4)]:
    print(f"{place:<10} UTM zone {utm_zone(lon)}")

import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

def haversine(lat1, lon1, lat2, lon2, R=6371.0):
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp, dl = p2 - p1, np.radians(lon2 - lon1)
    a = np.sin(dp/2)**2 + np.cos(p1)*np.cos(p2)*np.sin(dl/2)**2
    return 2 * R * np.arcsin(np.sqrt(a))

d = haversine(17.385, 78.487, 17.000, 81.780)
print(f"Distance = {d:.0f} km")

import numpy as np
x = np.array([0, 4, 5, 2, 0]); y = np.array([0, 0, 3, 5, 3])   # km
area = 0.5 * abs(x @ np.roll(y, -1) - y @ np.roll(x, -1))
print("Area:", area, "km2")

from matplotlib.path import Path
unit = Path(np.column_stack([x, y]))
for p in [(2, 2), (6, 1)]:
    print(p, "inside" if unit.contains_point(p) else "outside")
