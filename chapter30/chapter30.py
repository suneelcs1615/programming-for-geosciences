# Chapter 30: Regression

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(15)
n = 120
por = rng.uniform(0.02, 0.30, n)
clay = rng.uniform(0, 0.4, n)
vel = 5.6 - 7.0 * por - 2.0 * clay + rng.normal(0, 0.15, n)   # km/s
X = np.c_[np.ones(n), por, clay]
train, test = np.arange(90), np.arange(90, n)
w = np.linalg.lstsq(X[train], vel[train], rcond=None)[0]
pred = X[test] @ w
res = vel[test] - pred
print("coefficients:", w.round(2))
print(f"RMSE {np.sqrt(np.mean(res**2)):.3f} km/s")
print(f"R2   {1 - np.sum(res**2)/np.sum((vel[test]-vel[test].mean())**2):.3f}")

fig, ax = plt.subplots(figsize=(5, 2.8))
ax.scatter(pred, res); ax.axhline(0, color="k")
ax.set_xlabel("predicted velocity"); ax.set_ylabel("residual")
plt.show()

def ridge(X, y, lam):
    P = np.eye(X.shape[1]); P[0, 0] = 0
    return np.linalg.solve(X.T @ X + lam * P, X.T @ y)

for lam in (0, 1, 10):
    print(lam, ridge(X[train], vel[train], lam).round(2))
