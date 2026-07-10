import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
FLAGS_DIR = os.path.join(ROOT, "flags")

with open(os.path.join(ROOT, "country_codes.json"), "r", encoding="utf-8") as f:
    mapping = json.load(f)

with open(os.path.join(ROOT, "countries.js"), "r", encoding="utf-8") as f:
    countries_js = f.read()

countries = eval(countries_js.split("=", 1)[1].strip().rstrip(";"))

needed_codes = set(code.lower() for code in mapping.values())
available_svgs = set(os.path.splitext(f)[0].lower() for f in os.listdir(FLAGS_DIR) if f.endswith(".svg"))

missing = sorted(needed_codes - available_svgs)
extra = sorted(available_svgs - needed_codes)
matched = sorted(needed_codes & available_svgs)

print(f"Quiz countries with regions: {len(mapping)}")
print(f"SVG files in flags/: {len(available_svgs)}")
print(f"Matched: {len(matched)}")
print(f"Missing SVGs: {len(missing)}")
if missing:
    for code in missing:
        names = [name for name, c in mapping.items() if c.lower() == code]
        print(f"  {code}: {', '.join(names)}")

print(f"\nExtra SVGs (not used by quiz): {len(extra)}")
for code in extra:
    print(f"  {code}.svg")

print("\n\nSample mapping spot-check:")
for idx in [43, 230, 53, 141, 74, 100, 224, 237]:
    name = countries[idx][2]
    code = mapping.get(name, "???")
    file_exists = os.path.exists(os.path.join(FLAGS_DIR, f"{code}.svg"))
    print(f"  [{idx}] {name} -> {code}.svg {'OK' if file_exists else 'MISSING'}")
