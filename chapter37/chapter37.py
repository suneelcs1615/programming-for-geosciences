# Chapter 37: Large Data and Performance

import time, numpy as np
a = np.random.default_rng(0).random(2_000_000)
t = time.perf_counter(); slow = sum(x > 0.5 for x in a); t1 = time.perf_counter() - t
t = time.perf_counter(); fast = (a > 0.5).sum(); t2 = time.perf_counter() - t
print("same:", slow == fast, "| array version faster:", t2 < t1)

import pandas as pd
pd.DataFrame({"v": np.arange(100_000)}).to_csv("big.csv", index=False)
total, count = 0, 0
for chunk in pd.read_csv("big.csv", chunksize=10_000):
    total += chunk["v"].sum(); count += len(chunk)
print("mean:", total / count)

m = np.memmap("grid.dat", dtype="float32", mode="w+", shape=(2000, 2000))
for i in range(0, 2000, 500):
    m[i:i+500] = i
m.flush()
print(m.nbytes / 1e6, "MB on disk, sample value", m[1700, 5])
