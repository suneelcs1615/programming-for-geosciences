# Chapter 27: Natural Hazards

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(12)
mags = 3.0 + rng.exponential(1 / np.log(10), 3000)
m = np.arange(3.0, 5.6, 0.1)
N = np.array([(mags >= x).sum() for x in m])
b_fit, a_fit = np.polyfit(m, np.log10(N), 1)
b_ml = np.log10(np.e) / (mags.mean() - 3.0)
print(f"b (line fit) {-b_fit:.2f}, b (maximum likelihood) {b_ml:.2f}")
fig, ax = plt.subplots(figsize=(5, 3))
ax.semilogy(m, N, "o"); ax.semilogy(m, 10**(a_fit + b_fit*m))
ax.set_xlabel("magnitude"); ax.set_ylabel("number at or above")
plt.show()

q = np.sort(rng.gumbel(800, 250, 30))[::-1]       # m3/s
for rank in (1, 3, 15):
    T = (len(q) + 1) / rank
    print(f"{q[rank-1]:6.0f} m3/s  about once in {T:4.1f} years")
p = 1 - (1 - 1/100) ** 30
print(f"chance of a 100-year flood within 30 years: {p:.0%}")

def safety(beta, m, c=5.0, phi=32, z=3.0, gam=19, gw=9.81):
    b = np.radians(beta)
    resist = c + (gam - m*gw) * z * np.cos(b)**2 * np.tan(np.radians(phi))
    drive = gam * z * np.sin(b) * np.cos(b)
    return resist / drive

for m_ in (0, 0.5, 1.0):
    print(f"saturation {m_:.1f}: FS = {safety(30, m_):.2f}")
