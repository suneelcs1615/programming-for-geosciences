# Chapter 8: Functions and Modules

def temperature(depth_km, T_surface=25.0, gradient=25.0):
    """Temperature (°C) at depth for a linear geotherm."""
    return T_surface + gradient * depth_km

def pressure(depth_m, rho=2700.0, g=9.81):
    """Lithostatic pressure (MPa)."""
    return rho * g * depth_m / 1e6

print(temperature(3), temperature(3, gradient=40))
print(f"{pressure(3000):.1f} MPa")

def porosity(pore_volume, total_volume):
    """Porosity as a fraction."""
    return pore_volume / total_volume

phi = porosity(18, 100)
print(f"Porosity {phi:.2f}, that is {phi * 100:.0f} percent")

def pt_at(depth_km):
    return pressure(depth_km * 1000), temperature(depth_km)

P, T = pt_at(5)
print(f"At 5 km: P = {P:.1f} MPa, T = {T:.0f} °C")

def layered_pressure(layers, g=9.81):
    """layers: list of (thickness_m, density_kg_m3), top first."""
    total = 0.0
    for thickness, rho in layers:
        total += rho * g * thickness
    return total / 1e6

column = [(500, 2000), (1500, 2350), (1000, 2650)]
print(f"Base pressure = {layered_pressure(column):.1f} MPa")

assert temperature(0) == 25.0       # surface check
assert temperature(1) == 50.0       # one kilometre
print("All tests passed")

scale = 1000                      # global
def to_metres(km):
    result = km * scale           # local
    return result

print(to_metres(2.5))
try:
    print(result)
except NameError as e:
    print("NameError:", e)

def porosity(pore, total):
    """Return porosity as a fraction (0 to 1)."""
    if total <= 0 or not 0 <= pore <= total:
        raise ValueError(f"impossible volumes {pore}, {total}")
    return pore / total

for args in [(12, 80), (90, 80)]:
    try:
        print(porosity(*args))
    except ValueError as e:
        print("Rejected:", e)

def c_to_f(c):
    return c * 9 / 5 + 32

def phi_size(d_mm):
    """Krumbein phi scale: -log2 of diameter in mm."""
    import math
    return -math.log2(d_mm)

assert c_to_f(100) == 212
assert phi_size(2) == -1 and phi_size(0.25) == 2
print("toolbox checks passed")
