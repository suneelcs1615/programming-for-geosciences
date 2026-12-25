# Chapter 10: Errors, Debugging and Testing

def to_number(text):
    try:
        return float(text)
    except ValueError:
        return None

print([to_number(v) for v in ["2.65", "n/a", "2.70"]])
try:
    open("missing_log.txt")
except FileNotFoundError:
    print("File not found: check the name and folder")

for mass, volume in [(530, 200), (410, 0), (265, 100)]:
    try:
        print(f"Density: {mass / volume:.2f}")
    except ZeroDivisionError:
        print("Volume is zero: check the record")

depth_km = 3
rho, g = 2700, 9.81
wrong = rho * g * depth_km / 1e6
right = rho * g * depth_km * 1000 / 1e6
print(f"wrong: {wrong:.3f} MPa")
print(f"right: {right:.1f} MPa")

def overburden_mpa(depth_m, rho=2500):
    return rho * 9.81 * depth_m / 1000      # bug: gives kPa

value = overburden_mpa(1000)
if not 15 < value < 35:
    print(f"Suspicious: {value:.0f} MPa at 1 km (expect about 25)")
