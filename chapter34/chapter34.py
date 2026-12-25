# Chapter 34: Neural Networks and Deep Learning

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(19)
X = rng.uniform(-1, 1, (400, 2))
y = ((X**2).sum(1) < 0.5).astype(float)[:, None]   # inside a circle
W1, b1 = rng.normal(0, 1, (2, 8)), np.zeros(8)
W2, b2 = rng.normal(0, 1, (8, 1)), np.zeros(1)
loss = []
for step in range(4000):
    h = np.tanh(X @ W1 + b1)
    p = 1 / (1 + np.exp(-(h @ W2 + b2)))
    loss.append(-np.mean(y*np.log(p+1e-9) + (1-y)*np.log(1-p+1e-9)))
    d2 = (p - y) / len(X)
    d1 = d2 @ W2.T * (1 - h**2)
    W2 -= 0.5 * h.T @ d2; b2 -= 0.5 * d2.sum(0)
    W1 -= 0.5 * X.T @ d1; b1 -= 0.5 * d1.sum(0)
print(f"loss {loss[0]:.2f} -> {loss[-1]:.2f}")
print(f"training accuracy {np.mean((p > .5) == y):.2f}")
fig, ax = plt.subplots(figsize=(5, 2.6))
ax.plot(loss); ax.set_xlabel("step"); ax.set_ylabel("loss"); plt.show()

from scipy.signal import convolve2d
img = np.zeros((20, 20)); img[:, 10:] = 1          # a contact
edge = np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1]])
out = convolve2d(img, edge, mode="valid")
print("strongest response in column", np.abs(out).sum(0).argmax() + 1)
