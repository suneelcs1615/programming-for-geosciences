# Chapter 18: Structural Geology

import numpy as np
import matplotlib.pyplot as plt
az = np.radians([350, 5, 10, 355, 15])
mean = np.degrees(np.arctan2(np.sin(az).mean(),
                             np.cos(az).mean())) % 360
R = np.hypot(np.sin(az).mean(), np.cos(az).mean())
print(f"mean direction {mean:.0f} deg, concentration {R:.2f}")

rng = np.random.default_rng(4)
strikes = np.r_[rng.normal(40, 8, 60), rng.normal(130, 10, 30)] % 180
full = np.r_[strikes, strikes + 180]
counts, edges = np.histogram(full, bins=36, range=(0, 360))
ax = plt.subplot(projection="polar")
ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
ax.bar(np.radians(edges[:-1]), counts, width=np.radians(10),
       align="edge", edgecolor="k")
plt.show()

true = 40
for beta in (90, 60, 30, 0):
    app = np.degrees(np.arctan(np.tan(np.radians(true))
                               * np.sin(np.radians(beta))))
    print(f"section {beta:>2} deg from strike: {app:4.1f} deg")

import numpy as np
import matplotlib.pyplot as plt

def plane_stress(s1, s3, theta_deg):
    t = np.radians(2 * theta_deg)
    centre, radius = (s1 + s3) / 2, (s1 - s3) / 2
    return centre + radius*np.cos(t), radius*np.sin(t)

sn, tau = plane_stress(90, 30, 30)
print(f"Normal = {sn:.1f} MPa, shear = {tau:.1f} MPa")

def check_failure(s1, s3, C=10, phi=30, Pp=0):
    theta = 45 + phi / 2
    sn, tau = plane_stress(s1 - Pp, s3 - Pp, theta)
    strength = C + np.tan(np.radians(phi)) * sn
    return tau >= strength, tau, strength

for Pp in (0, 10, 20):
    fail, tau, s = check_failure(90, 30, Pp=Pp)
    print(f"Pp={Pp:>2}: shear {tau:.1f}, strength {s:.1f}, "
          f"fails: {bool(fail)}")

s1, s3, C, phi = 90, 30, 10, 30
a = np.linspace(0, np.pi, 200)
fig, ax = plt.subplots(figsize=(5, 3.2))
for Pp in (0, 20):
    c, rad = (s1 + s3)/2 - Pp, (s1 - s3)/2
    ax.plot(c + rad*np.cos(a), rad*np.sin(a), label=f"Pp={Pp}")
x = np.linspace(0, 100, 2)
ax.plot(x, C + np.tan(np.radians(phi))*x, "k--", label="failure")
ax.set_aspect("equal")
ax.set_xlabel("Effective normal stress (MPa)")
ax.set_ylabel("Shear stress (MPa)")
ax.legend()
plt.show()

import numpy as np
import matplotlib.pyplot as plt

def wavelength(h, ratio):
    return 2 * np.pi * h * (ratio / 6) ** (1 / 3)

for ratio in (20, 50, 100, 500):
    print(f"ratio {ratio:>4}: L = {wavelength(1.0, ratio):5.1f} m")

h = np.linspace(0.1, 5, 50)
fig, ax = plt.subplots(figsize=(5, 3))
for ratio in (20, 100, 500):
    ax.plot(h, wavelength(h, ratio), label=f"contrast {ratio}")
ax.set_xlabel("Layer thickness (m)")
ax.set_ylabel("Dominant wavelength (m)")
ax.legend()
plt.show()

L_obs, h_obs = 14.0, 1.0        # m, illustrative values
ratio = 6 * (L_obs / (2 * np.pi * h_obs)) ** 3
print(f"Estimated viscosity contrast = {ratio:.0f}")

rng = np.random.default_rng(1)
x = np.arange(0, 200, 0.5)
y = 2 * np.sin(2*np.pi*x/20) + rng.normal(0, 0.4, x.size)
amp = np.abs(np.fft.rfft(y - y.mean()))
freq = np.fft.rfftfreq(x.size, d=0.5)
peak = freq[np.argmax(amp[1:]) + 1]
print(f"Dominant wavelength = {1/peak:.1f} m")
