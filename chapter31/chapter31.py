# Chapter 31: Classification

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(16)
sand = rng.normal([55, 2.33], [15, 0.08], (200, 2))
shale = rng.normal([95, 2.47], [15, 0.08], (200, 2))
X = np.r_[sand, shale]; y = np.r_[np.zeros(200), np.ones(200)]
i = rng.permutation(400); tr, te = i[:300], i[300:]
mu, sd = X[tr].mean(0), X[tr].std(0)
Z = np.c_[np.ones(400), (X - mu) / sd]
w = np.zeros(3)
for _ in range(2000):
    p = 1 / (1 + np.exp(-Z[tr] @ w))
    w -= 0.1 * Z[tr].T @ (p - y[tr]) / len(tr)
prob = 1 / (1 + np.exp(-Z[te] @ w))
pred = (prob > 0.5).astype(int)
print("weights:", w.round(2))

cm = np.zeros((2, 2), int)
for t_, p_ in zip(y[te].astype(int), pred):
    cm[t_, p_] += 1
print("rows = true, columns = predicted (sand, shale)")
print(cm)
precision = cm[1, 1] / cm[:, 1].sum()
recall = cm[1, 1] / cm[1].sum()
print(f"accuracy {np.trace(cm)/cm.sum():.2f}, "
      f"precision {precision:.2f}, recall {recall:.2f}")

def best_split(X, y):
    best = (0, 0, 0)
    for f in range(X.shape[1]):
        for thr in np.unique(X[:, f]):
            acc = np.mean((X[:, f] > thr) == y)
            if acc > best[0]:
                best = (acc, f, thr)
    return best

acc, f, thr = best_split(X[tr], y[tr])
print(f"ask: feature {f} > {thr:.1f} ?  test accuracy "
      f"{np.mean((X[te, f] > thr) == y[te]):.2f}")
