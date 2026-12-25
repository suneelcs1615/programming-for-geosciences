# Chapter 33: Honest Validation

import numpy as np
rng = np.random.default_rng(18)
xy = rng.uniform(0, 10, (600, 2))
z = (np.sin(xy[:, 0]) + np.cos(0.8 * xy[:, 1])
     + rng.normal(0, 0.1, 600))

def knn(tr, te, k=3):
    d = np.linalg.norm(xy[te][:, None] - xy[tr][None], axis=2)
    return z[tr][np.argsort(d, axis=1)[:, :k]].mean(1)

def score(folds):
    errs = []
    for f in range(5):
        te, tr = np.where(folds == f)[0], np.where(folds != f)[0]
        errs.append(np.sqrt(np.mean((knn(tr, te) - z[te])**2)))
    return np.mean(errs)

random_folds = rng.permutation(np.arange(600) % 5)
block_folds = (xy[:, 0] // 2).astype(int).clip(0, 4)
print(f"random split RMSE: {score(random_folds):.2f}")
print(f"block split RMSE : {score(block_folds):.2f}")
