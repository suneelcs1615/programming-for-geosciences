# Chapter 32: Unsupervised Learning

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(17)
g = [rng.normal(m, 1.0, (50, 4)) for m in ([2, 2, 8, 8], [6, 7, 4, 3],
                                            [9, 3, 9, 2])]
X = np.vstack(g)
Z = (X - X.mean(0)) / X.std(0)
U, s, Vt = np.linalg.svd(Z, full_matrices=False)
ev = s**2 / np.sum(s**2)
print("variance explained:", ev.round(2))
scores = Z @ Vt[:2].T

def kmeans(Z, k, tries=10):
    best = None
    for t in range(tries):
        c = Z[np.random.default_rng(t).choice(len(Z), k, False)]
        for _ in range(50):
            lab = ((Z[:, None] - c)**2).sum(2).argmin(1)
            c = np.array([Z[lab == j].mean(0) if (lab == j).any()
                          else c[j] for j in range(k)])
        sse = ((Z - c[lab])**2).sum()
        if best is None or sse < best[0]:
            best = (sse, lab)
    return best

for k in range(1, 6):
    print(f"k={k}: within-group scatter {kmeans(Z, k)[0]:.0f}")
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.scatter(*scores.T, c=kmeans(Z, 3)[1], s=15)
ax.set_xlabel("PC1"); ax.set_ylabel("PC2"); plt.show()

comp = np.array([60.0, 25.0, 15.0])
clr = np.log(comp) - np.log(comp).mean()
print(clr.round(3), "sum:", round(clr.sum(), 10) + 0)
