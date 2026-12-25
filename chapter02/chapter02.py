# Chapter 2: Setting Up and Writing Your First Programs

print("Station A1")
print("Depth:", 12.5, "m")
print("Qtz", "Fsp", "Bt", sep=" + ")
print("Loading core log", end="... ")
print("done")
print()                      # an empty line
print("-" * 30)

print("2 + 3")
print(2 + 3)
print('The "Deccan Traps" are flood basalts.')
print("Line one\nLine two")
print("Sample\tSiO2\nB1\t49.8")

# Convert feet to metres: the old survey used feet
depth_ft = 328
print(depth_ft * 0.3048)     # exact definition of the foot

print(7 + 3, 7 - 3, 7 * 3)
print(7 / 3)        # true division
print(7 // 3)       # whole number part
print(7 % 3)        # remainder
print(7 ** 3)       # power
print((2 + 3) * 4, 2 + 3 * 4)

print("=" * 34)
print("  FIELD STATION CARD")
print("=" * 34)
print("Station     :", "HYD-01")
print("Rock        :", "Pink granite")
print("Grain size  :", "coarse")
print("Minerals    :", "quartz, K-feldspar, biotite")
print("Strike/dip  :", "040 / 60 SE")
print("=" * 34)

print("P wave time (s):", 120 / 6.0)
print("S wave time (s):", 120 / 3.5)
print("S minus P (s)  :", 120 / 3.5 - 120 / 6.0)
