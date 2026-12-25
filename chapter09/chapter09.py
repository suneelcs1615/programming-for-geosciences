# Chapter 9: Files and Data Exchange

with open("notes.txt", "w") as f:
    f.write("Station 1: basalt\n")
    f.write("Station 2: shale\n")
with open("notes.txt") as f:
    for line in f:
        print(line.strip())

import csv
rows = [["depth_m", "temp_C", "pressure_MPa"],
        [500, 37.5, 13.2], [1000, 50.0, 26.5],
        [1500, 62.0, 39.7], [2000, 76.0, 53.0]]
with open("ptd.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("File written")

with open("ptd.csv") as f:
    data = list(csv.DictReader(f))
hot = [d for d in data if float(d["temp_C"]) > 45]
for d in hot:
    print(d["depth_m"], "m :", d["temp_C"], "°C")

data.append({"depth_m": "2500", "temp_C": "88.5",
             "pressure_MPa": "66.2"})
data = [d for d in data if d["depth_m"] != "500"]   # delete row
data[0]["temp_C"] = "50.4"                          # correct value
with open("ptd_edited.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=data[0].keys())
    w.writeheader()
    w.writerows(data)
print(open("ptd_edited.csv").read())

with open("notes.txt", "a") as f:
    f.write("Station 3: granite\n")
print(open("notes.txt").read())

from pathlib import Path
folder = Path("season")
folder.mkdir(exist_ok=True)
for month, level in [("jun", 8.4), ("jul", 7.1), ("aug", 5.9)]:
    (folder / f"{month}.csv").write_text(f"well,level_m\nW1,{level}\n")
print(sorted(p.name for p in folder.glob("*.csv")))

import json
station = {"id": "HYD-01", "position": [17.4, 78.5],
           "sensors": ["pH", "level"], "active": True}
text = json.dumps(station, indent=2)
print(text)
print(json.loads(text)["sensors"][0])

rows = []
for path in folder.glob("*.csv"):
    for line in path.read_text().splitlines()[1:]:
        well, level = line.split(",")
        rows.append((path.stem, well, float(level)))
order = {"jun": 1, "jul": 2, "aug": 3}
for r in sorted(rows, key=lambda r: order[r[0]]):
    print(r)
