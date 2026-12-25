# Chapter 25: Hydrogeology

import numpy as np
import matplotlib.pyplot as plt
wells = np.array([[0, 0, 52.0], [800, 0, 49.6], [200, 600, 50.2]])
A = np.c_[wells[:, :2], np.ones(3)]
gx, gy, c = np.linalg.solve(A, wells[:, 2])
grad = np.hypot(gx, gy)
azimuth = np.degrees(np.arctan2(-gx, -gy)) % 360
print(f"gradient {grad:.4f}, flow towards azimuth {azimuth:.0f} deg")

from scipy.special import exp1
from scipy.optimize import curve_fit
Q, r = 0.01, 30.0                              # m3/s, m
def theis(t, logT, logS):
    T, S = 10**logT, 10**logS
    return Q / (4*np.pi*T) * exp1(r*r*S / (4*T*t))

t = np.logspace(1, 5, 25)
obs = theis(t, -2.3, -3.7) + np.random.default_rng(9).normal(0, .005, 25)
p, _ = curve_fit(theis, t, obs, p0=[-3.0, -4.0])
print(f"T = {10**p[0]:.2e} m2/s, S = {10**p[1]:.1e}")
fig, ax = plt.subplots(figsize=(5, 3))
ax.semilogx(t, obs, "o"); ax.semilogx(t, theis(t, *p))
ax.set_xlabel("time (s)"); ax.set_ylabel("drawdown (m)")
plt.show()

k = 100 * 9.87e-16          # 100 millidarcy in m2
mu = 1.0e-3                 # water, Pa s
dPdx = -2.0e6 / 500         # Pa per m
q = -(k / mu) * dPdx
phi = 0.2
print(f"Darcy flux    = {q:.2e} m/s")
print(f"Pore velocity = {q/phi*3.156e7:.1f} m per year")

def kozeny_carman(d, phi):
    return d**2 * phi**3 / (180 * (1 - phi)**2)

for name, d in [("coarse sand", 1e-3), ("fine sand", 1e-4),
                ("silt", 2e-5)]:
    print(f"{name:<12} {kozeny_carman(d, 0.3):.2e} m2")

import numpy as np
h = np.array([2.0, 0.5, 3.0])       # thickness, m
k = np.array([200, 0.5, 100])       # millidarcy
print(f"Along layers : {np.sum(h*k)/h.sum():.1f} mD")
print(f"Across layers: {h.sum()/np.sum(h/k):.2f} mD")

import matplotlib.pyplot as plt
x = np.linspace(0, 100, 51)
D, dx = 0.1, x[1] - x[0]        # m2/s, m
dt = 0.4 * dx**2 / D
P = np.zeros_like(x)
P[0] = 10.0                     # MPa at the injection face
fig, ax = plt.subplots(figsize=(5, 3))
for step in range(1, 601):
    P[1:-1] += D*dt/dx**2 * (P[2:] - 2*P[1:-1] + P[:-2])
    if step in (20, 100, 600):
        ax.plot(x, P, label=f"{step*dt/3600:.1f} h")
ax.set_xlabel("Distance (m)")
ax.set_ylabel("Excess pressure (MPa)")
ax.legend()
plt.show()
