# Chapter 12: pandas Tables

import pandas as pd
df = pd.DataFrame({
    "sample": ["S1", "S2", "S3", "S4", "S5", "S6"],
    "rock": ["sandstone", "shale", "sandstone",
             "limestone", "shale", "limestone"],
    "porosity": [0.18, 0.07, 0.22, 0.12, None, 0.09],
    "density": [2.30, 2.45, 2.22, 2.55, 2.40, 2.60]})
print(df.to_string(index=False))

print(df.head(3))
print(df.shape)
print(df["density"].describe().round(3))

print("Missing values:", df["porosity"].isna().sum())
clean = df.dropna(subset=["porosity"]).copy()
print("Rows kept:", len(clean))

clean["pore_percent"] = clean["porosity"] * 100
print(clean.loc[clean["porosity"] > 0.10,
                ["sample", "rock", "pore_percent"]]
      .to_string(index=False))

print(clean.sort_values("density", ascending=False)
      [["sample", "rock", "density"]].to_string(index=False))

summary = clean.groupby("rock")[["porosity", "density"]].mean()
print(summary.round(3))

r = clean["porosity"].corr(clean["density"])
print(f"Porosity-density correlation r = {r:.2f}")

where = pd.DataFrame({"id": ["S1", "S2", "S3"],
                      "village": ["North", "East", "South"]})
chem = pd.DataFrame({"id": ["S1", "S3"], "F_mg_l": [0.8, 1.6]})
print(where.merge(chem, on="id", how="left").to_string(index=False))

import numpy as np
days = pd.date_range("2026-01-01", periods=365, freq="D")
rain = pd.Series(np.random.default_rng(3).gamma(0.3, 8, 365), index=days)
monsoon = rain["2026-06":"2026-09"].sum()
print(f"June-September share of rain: {monsoon / rain.sum():.0%}")
print(rain.resample("QS").sum().round(0))

r = np.array([5, 20, 180, 260, 210, 90, 30, 5, 0, 0, 2, 4])
recharge = np.r_[r[:1], r[:-1]]                 # one month later
level = pd.Series(12 - 0.02 * recharge)         # depth to water, m
rain_s = pd.Series(r)
for lag in (0, 1, 2):
    print(f"lag {lag}: r = {level.corr(rain_s.shift(lag)):.2f}")
