# Chapter 19: Sedimentology, Stratigraphy and Palaeontology

import numpy as np
import matplotlib.pyplot as plt
phi = np.array([-1, 0, 1, 2, 3, 4])
wt = np.array([4, 12, 28, 34, 16, 6])          # grams
cum = 100 * np.cumsum(wt) / wt.sum()
p = {q: np.interp(q, cum, phi) for q in (5, 16, 50, 84, 95)}
mean = (p[16] + p[50] + p[84]) / 3
sort = (p[84] - p[16]) / 4 + (p[95] - p[5]) / 6.6
print(f"mean {mean:.2f} phi, sorting {sort:.2f} phi")
fig, ax = plt.subplots(figsize=(5, 3))
ax.plot(phi, cum, "o-"); ax.set_xlabel("size (phi)")
ax.set_ylabel("cumulative weight %")
plt.show()

beds = [("shale", 4, "#7C93A8", 1), ("sandstone", 6, "#E9C46A", 3),
        ("limestone", 3, "#8ECAE6", 2), ("conglomerate", 2, "#B5563F", 4)]
fig, ax = plt.subplots(figsize=(3, 4))
top = 0
for name, h, colour, width in beds:        # youngest first
    ax.bar(0, h, bottom=top, width=width, color=colour,
           align="edge", edgecolor="k")
    ax.text(width + 0.2, top + h / 2, name, va="center")
    top += h
ax.invert_yaxis(); ax.set_xlim(0, 7); ax.set_ylabel("depth (m)")
ax.set_xticks([])
plt.show()

def shannon(counts):
    p = np.array(counts) / sum(counts)
    return -(p * np.log(p)).sum()

A, B = [25, 25, 25, 25], [85, 5, 5, 5]
print(f"A: {shannon(A):.2f}   B: {shannon(B):.2f}")
rng = np.random.default_rng(1)
pool = np.repeat(np.arange(8), [50, 25, 12, 6, 3, 2, 1, 1])
for n in (10, 30, 100):
    r = [len(set(rng.choice(pool, n, replace=False))) for _ in range(500)]
    print(f"sample of {n:>3}: about {np.mean(r):.1f} kinds")
