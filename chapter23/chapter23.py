# Chapter 23: Seismology and Seismic Signals

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt
fs = 100
t = np.arange(0, 40, 1 / fs)
rng = np.random.default_rng(6)
def pulse(t0, f, amp):
    d = np.clip(t - t0, 0, None)
    return amp * np.exp(-d / 2.5) * np.sin(2 * np.pi * f * d) * (t >= t0)
clean = pulse(10, 5, 1.0) + pulse(17, 3, 2.5)
raw = clean + 0.25 * rng.normal(size=t.size) + np.sin(2*np.pi*0.2*t)
b, a = butter(4, [1, 10], btype="bandpass", fs=fs)
filt = filtfilt(b, a, raw)
fig, ax = plt.subplots(2, 1, figsize=(6, 3.4), sharex=True)
ax[0].plot(t, raw, lw=0.5); ax[0].set_title("raw")
ax[1].plot(t, filt, lw=0.5); ax[1].set_title("band-pass 1-10 Hz")
plt.show()

def avg(v, n):
    c = np.cumsum(np.r_[0, v])
    out = np.zeros_like(v)
    out[n-1:] = (c[n:] - c[:-n]) / n
    return out

e = filt ** 2
ratio = avg(e, 50) / (avg(e, 500) + 1e-12)
ratio[:500] = 0
print(f"first trigger at {t[np.argmax(ratio > 4)]:.2f} s (true 10.00 s)")

stations = np.array([[0, 0], [100, 10], [30, 90]])     # km
true = np.array([60, 40])
k = 1 / (1/3.5 - 1/6.0)                                # km per second
sp = np.linalg.norm(stations - true, axis=1) / k
sp += rng.normal(0, 0.1, 3)
dist = sp * k
X, Y = np.meshgrid(np.arange(0, 101), np.arange(0, 101))
misfit = sum((np.hypot(X - x, Y - y) - d) ** 2
             for (x, y), d in zip(stations, dist))
i = np.unravel_index(misfit.argmin(), misfit.shape)
print(f"estimated epicentre ({X[i]}, {Y[i]}) km, true (60, 40)")
