# Chapter 3: Variables, Data Types and Calculations

count = 10
count = count + 1
print(count)
total_m = 45.0
total_m += 12.5          # short for total_m = total_m + 12.5
print(total_m)

samples = 24
ph = 7.4
rock = "limestone"
fizzes_in_acid = True
age_ma = None                 # not yet measured
for value in (samples, ph, rock, fizzes_in_acid, age_ma):
    print(repr(value), "->", type(value).__name__)

earth_age_yr = 4.54e9
print(f"{earth_age_yr:,.0f} years")
print(f"{0.000000000000987:.2e} m2")

import math
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))

reading = "7.85"
value = float(reading)
print(value + 1)
print(int(9.99), round(9.99), round(2.675, 2))
print("Sample " + str(14))

import math
radius_km = 6371
area = 4 * math.pi * radius_km ** 2
volume = 4 / 3 * math.pi * radius_km ** 3
print(f"Surface area: {area:.3e} km2")
print(f"Volume      : {volume:.3e} km3")

import math
h_ion = 3.2e-6                       # mol per litre
print(f"pH = {-math.log10(h_ion):.2f}")
width_m, dip_deg = 40.0, 30.0        # level ground, across strike
thickness = width_m * math.sin(math.radians(dip_deg))
print(f"True thickness = {thickness:.1f} m")

tds_mg_l = 620
print(tds_mg_l > 500)
print(tds_mg_l == 620, tds_mg_l != 620)
print(200 <= tds_mg_l <= 600)

mass_g = 79.6
v_before_ml, v_after_ml = 50.0, 80.0
volume_cm3 = v_after_ml - v_before_ml    # 1 mL = 1 cm3
density = mass_g / volume_cm3
high = mass_g / (volume_cm3 - 1.0)       # volume error of 1 mL
low = mass_g / (volume_cm3 + 1.0)
print(f"Density = {density:.2f} g/cm3")
print(f"Likely range: {low:.2f} to {high:.2f} g/cm3")

mgo_wt, feo_wt = 8.2, 10.1          # illustrative basalt values
MGO_MOLAR, FEO_MOLAR = 40.30, 71.84  # g per mol
mg = mgo_wt / MGO_MOLAR
fe = feo_wt / FEO_MOLAR
mg_number = 100 * mg / (mg + fe)
print(f"Mg = {mg:.4f} mol, Fe = {fe:.4f} mol")
print(f"Mg number = {mg_number:.1f}")

nir, red = 0.45, 0.05
print(f"Forest pixel: {(nir - red) / (nir + red):.2f}")
nir, red = 0.30, 0.22
print(f"Bare soil   : {(nir - red) / (nir + red):.2f}")
nir, red = 0.02, 0.05
print(f"Water       : {(nir - red) / (nir + red):.2f}")
