# Chapter 29: Ideas of Machine Learning

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(42)
sand = rng.normal([45, 2.30], [8, 0.05], (60, 2))
shale = rng.normal([105, 2.50], [12, 0.06], (60, 2))
X = np.vstack([sand, shale])
y = np.array([0]*60 + [1]*60)
Xs = (X - X.mean(axis=0)) / X.std(axis=0)   # standardise
print(X.shape)

idx = rng.permutation(len(y))
train, test = idx[:90], idx[90:]
centres = np.array([Xs[train][y[train] == c].mean(axis=0)
                    for c in (0, 1)])
dist = np.linalg.norm(Xs[test][:, None] - centres, axis=2)
pred = dist.argmin(axis=1)
print(f"Test accuracy = {(pred == y[test]).mean():.2%}")

c = Xs[[0, 60]]                     # starting centres
for _ in range(10):
    lab = np.linalg.norm(Xs[:, None] - c, axis=2).argmin(axis=1)
    c = np.array([Xs[lab == j].mean(axis=0) for j in (0, 1)])
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.scatter(X[:, 0], X[:, 1], c=lab, cmap="coolwarm", s=18)
ax.set_xlabel("Gamma ray (API)")
ax.set_ylabel("Density (g/cm³)")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(14)
f = lambda x: np.sin(2 * np.pi * x)
x = np.sort(rng.uniform(0, 1, 30)); y = f(x) + rng.normal(0, .25, 30)
xt = rng.uniform(0.05, .95, 300); yt = f(xt) + rng.normal(0, .25, 300)
fig, ax = plt.subplots(figsize=(5.2, 3))
ax.plot(x, y, "ko", ms=4)
g = np.linspace(x.min(), x.max(), 300)
for d in (1, 3, 12):
    p = np.polynomial.Polynomial.fit(x, y, d)
    print(f"degree {d:>2}: train error {np.mean((p(x)-y)**2):.3f}, "
          f"test error {np.mean((p(xt)-yt)**2):.3f}")
    ax.plot(g, p(g), label=f"degree {d}")
ax.set_ylim(-2, 2); ax.legend(); plt.show()
