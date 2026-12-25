# Chapter 7: Collections: Lists, Tuples, Sets and Dictionaries

depths = [0, 500, 1000, 1500, 2000]     # m
temps = [25.0, 37.5, 50.0, 62.0, 76.0]  # degrees C
depths.append(2500)
temps.append(88.5)
print("Deepest reading:", depths[-1], "m")
print("Middle section:", depths[1:4])
gradient = (temps[-1] - temps[0]) / (depths[-1] / 1000)
print(f"Average gradient = {gradient:.1f} °C/km")

minerals = ["quartz", "feldspar", "mica"]
minerals.insert(1, "calcite")   # add at position 1
minerals.remove("mica")         # delete by value
minerals[0] = "Quartz"          # replace
minerals.sort(key=str.lower)
print(minerals, len(minerals))

sizes_mm = [0.2, 0.5, 0.1, 1.2, 0.4]
print("Largest:", max(sizes_mm))
print("Smallest:", min(sizes_mm))
print(f"Mean: {sum(sizes_mm) / len(sizes_mm):.2f} mm")
print(sorted(sizes_mm))
print(0.5 in sizes_mm)

station = (17.385, 78.487)      # latitude, longitude
lat, lon = station
print(f"Latitude {lat}, longitude {lon}")

basalt = {"type": "igneous", "density": 2.9, "colour": "dark"}
basalt["texture"] = "fine grained"
for key, value in basalt.items():
    print(f"{key:<8}: {value}")

rocks = {
    "granite":   {"density": 2.65, "porosity": 0.01},
    "sandstone": {"density": 2.30, "porosity": 0.18},
    "shale":     {"density": 2.40, "porosity": 0.08},
}
for name, p in rocks.items():
    P = p["density"] * 1000 * 9.81 * 1000 / 1e6
    print(f"1 km of {name:<9} gives {P:5.1f} MPa")

site_a = {"ammonite", "bivalve", "brachiopod", "coral"}
site_b = {"bivalve", "coral", "gastropod"}
print("Shared :", sorted(site_a & site_b))
print("Only A :", sorted(site_a - site_b))
print("All    :", len(site_a | site_b), "groups")
print(f"Jaccard similarity: {len(site_a&site_b)/len(site_a|site_b):.2f}")

depth_ft = [120, 250, 390, 610]
depth_m = [round(d * 0.3048, 1) for d in depth_ft]
deep = [d for d in depth_m if d > 100]
print(depth_m, deep)

a = [1, 2, 3]
b = a              # second name for the same list
c = a.copy()       # a separate list
a.append(4)
print(b, c)

finds = ["coral", "bivalve", "coral", "crinoid", "coral", "bivalve"]
tally = {}
for name in finds:
    tally[name] = tally.get(name, 0) + 1
for name, n in sorted(tally.items(), key=lambda kv: -kv[1]):
    print(f"{name:<8} {'#' * n}  {n}")
