# Chapter 21: Remote Sensing

import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(10)
truth = np.full((60, 60), 2)                  # 2 = soil
truth[:, 25:33] = 0                           # 0 = water (river)
truth[5:30, 36:58] = 1                        # 1 = vegetation
spec = np.array([[.07, .05, .02], [.10, .05, .45], [.14, .20, .28]])
img = spec[truth] + rng.normal(0, 0.012, (60, 60, 3))
g, r, n = img[..., 0], img[..., 1], img[..., 2]
ndvi = (n - r) / (n + r)
ndwi = (g - n) / (g + n)
fig, ax = plt.subplots(1, 3, figsize=(6.4, 2.4))
for a, d, t in zip(ax, [n, ndvi, ndwi], ["NIR", "NDVI", "NDWI"]):
    a.imshow(d); a.set_title(t); a.axis("off")
plt.show()

cls = np.full(ndvi.shape, 2)
cls[ndvi > 0.5] = 1
cls[ndwi > 0.2] = 0
for k, name in enumerate(["water", "vegetation", "soil"]):
    area = (cls == k).sum() * 100 / 10_000     # 10 m pixels, ha
    print(f"{name:<10} {area:5.1f} ha")
print(f"accuracy {(cls == truth).mean():.1%}")

after = truth.copy(); after[18:30, 36:58] = 2       # vegetation cleared
img2 = spec[after] + rng.normal(0, 0.012, (60, 60, 3))
ndvi2 = (img2[..., 2] - img2[..., 1]) / (img2[..., 2] + img2[..., 1])
loss = ndvi - ndvi2 > 0.3
print(f"vegetation lost: {loss.sum() / 100:.1f} ha")
