# Chapter 4: Text and User Input

rock = "sand" + "stone"
print(rock)
print("-" * 20)
print("Length:", len(rock))

word = "BASALT"
print(word[0], word[-1], word[0:3])

note = "  red SANDSTONE, fine grained  "
clean = note.strip().lower()
print(clean)
print(clean.split(", "))
print(clean.replace("red", "brown").title())

code = "GDV-2026-017"
area, year, number = code.split("-")
print(f"Area {area}, year {year}, sample {int(number)}")

name = input("Rock name: ")
mass = float(input("Mass in g: "))
volume = float(input("Volume in cm3: "))
print(f"{name.title()} density = {mass / volume:.2f} g/cm3")

name = "basalt"
name.upper()                 # result is thrown away
print(name)
name = name.upper()          # result is kept
print(name)

remark = "Vesicular basalt with zeolite in vesicles"
print("zeolite" in remark)
print(remark.find("basalt"), remark.count("e"))
for rock, sg in [("Obsidian", 2.4), ("Peridotite", 3.3)]:
    print(f"{rock:<12}|{sg:>6.2f}|")

raw = ["  Granite", "granite ", "GRANITE", "Gneiss", "gniess"]
fixes = {"gniess": "gneiss"}
clean = []
for item in raw:
    word = item.strip().lower()
    clean.append(fixes.get(word, word))
print(clean)
print("Different rocks:", sorted(set(clean)))
