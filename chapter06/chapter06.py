# Chapter 6: Loops

for n in range(1, 4):
    print("Sample", n)

rho, g = 2700, 9.81
print("Depth (km)  P (MPa)  T (°C)")
for z in range(0, 11, 2):
    P = rho * g * z * 1000 / 1e6
    T = 25 + 25 * z
    print(f"{z:>6}{P:>11.1f}{T:>8}")

thickness = [20, 35, 12, 40]    # m
total = 0
for t in thickness:
    total = total + t
    print(f"added {t:>2} m, total {total:>3} m")

depth, T = 0, 25.0
while T < 100:          # find where water would reach 100 °C
    depth += 100        # m
    T = 25.0 + 0.025 * depth
print(f"100 °C is reached at {depth} m")

readings = [2.61, 2.66, -999, 2.70, 2.64]   # -999 = missing
valid = []
for r in readings:
    if r == -999:
        continue
    valid.append(r)
print(f"Mean of {len(valid)} readings = {sum(valid)/len(valid):.3f}")

R, g0 = 6371, 9.81          # km, m/s2
for depth in [0, 1000, 3000, 5000, 6371]:
    g = g0 * (R - depth) / R
    print(f"depth {depth:>5} km : g = {g:5.2f} m/s2")

grid = [[52, 55, 61],
        [49, 58, 66],
        [47, 53, 60]]       # heat flow, mW/m2
for i, row in enumerate(grid):
    for j, q in enumerate(row):
        if q > 55:
            print(f"High value {q} at row {i}, column {j}")

ph = [7.1, 6.2, 8.8, 7.4, 6.4]
count, largest, shifted = 0, ph[0], []
for v in ph:
    if v < 6.5:
        count += 1
    if v > largest:
        largest = v
    shifted.append(round(v - 7, 1))
print(count, largest, shifted)

parent, years = 100.0, 0
while parent > 5:
    print(f"{years:>6} years  parent {parent:6.2f} %")
    parent /= 2
    years += 5730

g, mu, rho_s, rho_w = 9.81, 1.0e-3, 2650, 1000
for d_um in (2, 10, 20, 50):
    r = d_um * 1e-6 / 2
    v = 2 * (rho_s - rho_w) * g * r**2 / (9 * mu)
    print(f"{d_um:>3} um : {0.1 / v / 3600:8.2f} hours to fall 10 cm")
