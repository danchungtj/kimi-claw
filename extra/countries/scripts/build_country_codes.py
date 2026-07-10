import json
import os

import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)

mledoze_path = os.path.join(ROOT, "temp_countries", "countries-master", "countries.json")
if not os.path.exists(mledoze_path):
    print("Error: mledoze countries dataset not found at temp_countries/countries-master/countries.json")
    print("Download it first or run this script from a checkout that includes the source data.")
    sys.exit(1)

with open(mledoze_path, "r", encoding="utf-8") as f:
    mledoze = json.load(f)

with open(os.path.join(ROOT, "countries.js"), "r", encoding="utf-8") as f:
    countries_js = f.read()

countries = eval(countries_js.split("=", 1)[1].strip().rstrip(";"))

name_to_a2 = {}
for entry in mledoze:
    a2 = entry.get("cca2", "").lower()
    if not a2:
        continue
    names = {entry["name"]["common"], entry["name"]["official"]}
    names.update(entry.get("altSpellings", []))
    for n in names:
        name_to_a2[n.lower()] = a2

overrides = {
    "united states": "us",
    "united states of america": "us",
    "usa": "us",
    "united kingdom": "gb",
    "united kingdom of great britain and northern ireland": "gb",
    "uk": "gb",
    "russia": "ru",
    "russian federation": "ru",
    "south korea": "kr",
    "republic of korea": "kr",
    "north korea": "kp",
    "democratic people's republic of korea": "kp",
    "ivory coast": "ci",
    "cote d'ivoire": "ci",
    "republic of cote d'ivoire": "ci",
    "czech republic": "cz",
    "czechia": "cz",
    "myanmar": "mm",
    "republic of the union of myanmar": "mm",
    "burma": "mm",
    "bolivia": "bo",
    "plurinational state of bolivia": "bo",
    "venezuela": "ve",
    "bolivarian republic of venezuela": "ve",
    "tanzania": "tz",
    "united republic of tanzania": "tz",
    "syria": "sy",
    "syrian arab republic": "sy",
    "laos": "la",
    "lao people's democratic republic": "la",
    "moldova": "md",
    "republic of moldova": "md",
    "vietnam": "vn",
    "viet nam": "vn",
    "socialist republic of viet nam": "vn",
    "north macedonia": "mk",
    "republic of north macedonia": "mk",
    "macedonia": "mk",
    "swaziland": "sz",
    "eswatini": "sz",
    "kingdom of eswatini": "sz",
    "cape verde": "cv",
    "cabo verde": "cv",
    "republic of cabo verde": "cv",
    "palestine": "ps",
    "state of palestine": "ps",
    "east timor": "tl",
    "timor-leste": "tl",
    "democratic republic of timor-leste": "tl",
    "saint kitts and nevis": "kn",
    "federation of saint christopher and nevis": "kn",
    "saint vincent and the grenadines": "vc",
    "saint lucia": "lc",
    "antigua and barbuda": "ag",
    "trinidad and tobago": "tt",
    "republic of trinidad and tobago": "tt",
    "bosnia and herzegovina": "ba",
    "sao tome and principe": "st",
    "democratic republic of sao tome and principe": "st",
    "solomon islands": "sb",
    "seychelles": "sc",
    "republic of seychelles": "sc",
    "comoros": "km",
    "union of the comoros": "km",
    "djibouti": "dj",
    "republic of djibouti": "dj",
    "gambia": "gm",
    "republic of the gambia": "gm",
    "the gambia": "gm",
    "kyrgyzstan": "kg",
    "kyrgyz republic": "kg",
    "turkmenistan": "tm",
    "uzbekistan": "uz",
    "republic of uzbekistan": "uz",
    "tajikistan": "tj",
    "republic of tajikistan": "tj",
    "kazakhstan": "kz",
    "republic of kazakhstan": "kz",
    "guinea bissau": "gw",
    "guinea-bissau": "gw",
    "republic of guinea-bissau": "gw",
    "equatorial guinea": "gq",
    "republic of equatorial guinea": "gq",
    "central african republic": "cf",
    "democratic republic of the congo": "cd",
    "republic of the congo": "cg",
    "congo": "cg",
    "saint helena": "sh",
    "saint helena, ascension and tristan da cunha": "sh",
    "pitcairn": "pn",
    "pitcairn islands": "pn",
    "pitcairn group of islands": "pn",
    "norfolk island": "nf",
    "christmas island": "cx",
    "cocos (keeling) islands": "cc",
    "cocos islands": "cc",
    "keeling islands": "cc",
    "heard island and mcdonald islands": "hm",
    "bouvet island": "bv",
    "south georgia and the south sandwich islands": "gs",
    "south georgia": "gs",
    "french southern and antarctic lands": "tf",
    "french southern territories": "tf",
    "clipperton island": "cp",
    "french polynesia": "pf",
    "new caledonia": "nc",
    "wallis and futuna": "wf",
    "mayotte": "yt",
    "reunion": "re",
    "réunion": "re",
    "aruba": "aw",
    "curacao": "cw",
    "curaçao": "cw",
    "sint maarten": "sx",
    "saint martin": "mf",
    "saint-barthélemy": "bl",
    "saint barthelemy": "bl",
    "anguilla": "ai",
    "bermuda": "bm",
    "cayman islands": "ky",
    "turks and caicos islands": "tc",
    "british virgin islands": "vg",
    "us virgin islands": "vi",
    "virgin islands": "vg",
    "puerto rico": "pr",
    "guam": "gu",
    "american samoa": "as",
    "northern mariana islands": "mp",
    "united states minor outlying islands": "um",
    "faroe islands": "fo",
    "greenland": "gl",
    "gibraltar": "gi",
    "isle of man": "im",
    "jersey": "je",
    "guernsey": "gg",
    "aland islands": "ax",
    "åland islands": "ax",
    "svalbard and jan mayen": "sj",
    "tokelau": "tk",
    "niue": "nu",
    "cook islands": "ck",
    "palau": "pw",
    "republic of palau": "pw",
    "nauru": "nr",
    "republic of nauru": "nr",
    "tuvalu": "tv",
    "kiribati": "ki",
    "republic of kiribati": "ki",
    "marshall islands": "mh",
    "republic of the marshall islands": "mh",
    "micronesia": "fm",
    "federated states of micronesia": "fm",
    "samoa": "ws",
    "independent state of samoa": "ws",
    "tonga": "to",
    "kingdom of tonga": "to",
    "vanuatu": "vu",
    "republic of vanuatu": "vu",
    "fiji": "fj",
    "republic of fiji": "fj",
    "papua new guinea": "pg",
    "independent state of papua new guinea": "pg",
    "western samoa": "ws",
    "åland islands": "ax",
    "macau": "mo",
    "macao special administrative region of the people's republic of china": "mo",
    "hong kong": "hk",
    "hong kong special administrative region of the people's republic of china": "hk",
    "anguilla": "ai",
    "guadeloupe": "gp",
    "martinique": "mq",
    "montserrat": "ms",
    "réunion island": "re",
    "saint pierre and miquelon": "pm",
    "british indian ocean territory": "io",
    "virgin islands": "vg",
    "virgin islands of the united states": "vi",
    "antarctica": "aq",
    "falkland islands": "fk",
    "guyana": "gy",
    "co-operative republic of guyana": "gy",
    "guiana": "gf",
    "french guiana": "gf",
}
name_to_a2.update(overrides)

mapping = {}
missing = []
for i, entry in enumerate(countries):
    lat, lon = entry[0], entry[1]
    names = entry[2:]
    a2 = None
    for n in names:
        key = n.lower()
        if key in name_to_a2:
            a2 = name_to_a2[key]
            break
    if a2:
        mapping[names[0]] = a2
    else:
        missing.append((i, names, lat, lon))

output_path = os.path.join(ROOT, "country_codes.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(mapping, f, indent=2, ensure_ascii=False)

print(f"Mapped {len(mapping)} of {len(countries)} countries -> {output_path}")
print(f"Missing: {len(missing)}")
for idx, names, lat, lon in missing:
    print(f"  [{idx}] {names} ({lat:.3f}, {lon:.3f})")
