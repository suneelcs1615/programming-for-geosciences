# Chapter 5: Making Decisions

porosity, permeability = 0.18, 120     # fraction, millidarcy
good_reservoir = porosity > 0.10 and permeability > 10
print("Good reservoir rock?", good_reservoir)

size_mm = 0.25
if size_mm >= 2:
    name = "gravel"
elif size_mm >= 1 / 16:
    name = "sand"
elif size_mm >= 1 / 256:
    name = "silt"
else:
    name = "clay"
print(f"{size_mm} mm is {name}")

T_surface, gradient, depth_km = 25, 30, 2.8
T = T_surface + gradient * depth_km
if T < 60:
    zone = "immature"
elif T <= 120:
    zone = "oil window"
else:
    zone = "gas window or overmature"
print(f"T = {T:.0f} °C: {zone}")

silica = 70          # percent SiO2
coarse = True
if silica > 63:
    if coarse:
        print("Felsic, coarse grained: granite-like")
    else:
        print("Felsic, fine grained: rhyolite-like")
else:
    print("Not felsic")

limits = {"ph_low": 6.5, "ph_high": 8.5, "nitrate": 45, "fluoride": 1.0}
sample = {"id": "W7", "ph": 8.9, "nitrate": 38, "fluoride": 1.4}
flags = []
if not limits["ph_low"] <= sample["ph"] <= limits["ph_high"]:
    flags.append("pH")
if sample["nitrate"] > limits["nitrate"]:
    flags.append("nitrate")
if sample["fluoride"] > limits["fluoride"]:
    flags.append("fluoride")
print(sample["id"], "exceeds:", flags if flags else "nothing listed")
