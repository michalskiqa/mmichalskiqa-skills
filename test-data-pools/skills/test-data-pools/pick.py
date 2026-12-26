#!/usr/bin/env python3
"""Print random entries from the test data lists in this skill's data/ folder.

Examples:
  python3 pick.py record --country us --count 10
  python3 pick.py record --country mx --count 5 --spanish
  python3 pick.py record --country ca --count 5 --french
  python3 pick.py record --country ca --count 5 --business national
  python3 pick.py people --count 10
  python3 pick.py people --count 10 --spanish
  python3 pick.py people --count 10 --french
  python3 pick.py people --count 10 --mix
  python3 pick.py business --list michigan --count 25
  python3 pick.py street --country ca --count 5
  python3 pick.py street --country ca --count 5 --french
  python3 pick.py postal --country mx --count 5 --seed 42
  python3 pick.py postal --country mx --count 5 --english-only

record prints whole records, one per line, tab-separated, after a header line:
name, street, city, state, postal code and country. Mexico records add the colonia
(neighborhood) before the city. The postal code, city and state come from one
postal row, so they go together. The name is a person unless --business names a
business list. Military (APO and FPO) rows are left out of records.

People names: by default the picker reads the common U.S. names, in plain letters.
--spanish reads the Spanish names, where every name has a Spanish letter (José García).
--french reads the Quebec French names, where every name has a French letter (Émilie Côté).
--mix reads all three lists together.

French addresses: with --country ca, --french uses Quebec postal codes with the towns
spelled the official way (Montréal), and Quebec street names that each have a French
letter, written the Quebec way: 1234, rue des Érables.

Mexico data comes in two versions. By default the picker reads the version with
Spanish letters (Ciudad de México). Add --english-only for plain letters
(Distrito Federal). --english-only can't go with --spanish, --french or --mix,
because those add names with accents.

Postal code lines end with the country: United States, Canada, or México
(Mexico with --english-only).

Each run picks different entries. Give the same --seed to get the same entries again.
A single run never picks the same entry twice.
"""
import argparse
import json
import os
import random
import sys

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
COUNTRIES = ("us", "ca", "mx")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def sample(items, count, rng, label):
    if count < 1:
        sys.exit("--count must be 1 or more.")
    if count > len(items):
        sys.exit(f"--count {count} is more than the {len(items)} entries in the {label} list.")
    return rng.sample(items, count)


COUNTRY_NAMES = {"us": "United States", "ca": "Canada", "mx": "México"}
# Canadian street types as written in an address. RUE, CH, AV and ROUTE are French and go
# before the name, in lower case after a comma (123, rue des Érables); the rest go after
# the name (45 Maple Cres).
CA_TYPES = {"RD": "Rd", "ST": "St", "DR": "Dr", "AVE": "Ave", "LANE": "Lane", "CRES": "Cres",
            "CRT": "Crt", "PL": "Pl", "WAY": "Way", "BLVD": "Blvd", "BAY": "Bay",
            "RUE": "Rue", "CH": "Chemin", "AV": "Avenue", "ROUTE": "Route"}
CA_FRENCH_TYPES = {"RUE", "CH", "AV", "ROUTE"}


def person_names(files, count, rng):
    firsts, lasts = [], []
    for f in files:
        d = load(f)
        firsts += [n for n in d["firstNames"] if n not in firsts]
        lasts += [n for n in d["lastNames"] if n not in lasts]
    # Every first and last name pair is a possible entry, so a run never repeats a whole
    # name, though a first or last name can appear more than once in a long run.
    picks = sample(range(len(firsts) * len(lasts)), count, rng, "name pair")
    return [f"{firsts[i // len(lasts)]} {lasts[i % len(lasts)]}" for i in picks]


def weighted_type(types, rng, allowed=None):
    """Pick a street type, more often the ones more streets use."""
    pool = [t for t in types if allowed is None or t["type"] in allowed]
    return rng.choices(pool, weights=[t["namedStreets"] for t in pool])[0]["type"]


def french_name(name):
    """Canadian names written in French take a French street type."""
    return name[:1].islower() or name.startswith("Saint-") or name == "Principale"


def street_line(country, name, types, rng):
    """Build the street line from a made-up house number, a name and a type."""
    if country == "mx":
        number = rng.randint(1, 999)
        kind = weighted_type(types, rng)
        # NINGUNO means the street has no type.
        return f"{name} {number}" if kind == "NINGUNO" else f"{kind.title()} {name} {number}"
    number = rng.randint(1, 9999)
    if country == "us":
        return f"{number} {name} {weighted_type(types, rng)}"
    if french_name(name):
        # Principale agrees with feminine types (rue Principale); chemin is masculine.
        allowed = CA_FRENCH_TYPES - {"CH"} if name == "Principale" else CA_FRENCH_TYPES
        kind = weighted_type(types, rng, allowed)
        return f"{number}, {CA_TYPES[kind].lower()} {name}"
    kind = weighted_type(types, rng, set(CA_TYPES) - CA_FRENCH_TYPES)
    return f"{number} {name} {CA_TYPES[kind]}"


def quebec_records(count, rng, name_list):
    """Quebec records with French letters: 1234, rue des Érables."""
    d = load("quebec-french-characters.json")
    picked = sample(d["postalCodes"], count, rng, "Quebec postal code")
    return [[name, f"{rng.randint(1, 9999)}, {rng.choice(d['streetNames'])['name']}",
             row["placeName"], row["stateCode"], row["postalCode"], COUNTRY_NAMES["ca"]]
            for name, row in zip(name_list, picked)]


def records(country, count, rng, name_list, english_only=False, french=False):
    """Whole records: each row's postal code, city and state come from one postal row."""
    if country == "ca" and french:
        return quebec_records(count, rng, name_list)
    if country == "mx":
        d = load("mexico-english-only.json" if english_only else "mexico-spanish-characters.json")
        streets, types, rows = d["streetNames"], d["streetTypes"], d["postalCodes"]
    else:
        s = load("street-names.json")[country]
        streets, types = s["names"], s["types"]
        rows = [r for r in load("postal-codes.json")[country] if not r.get("military")]
    country_name = "Mexico" if (country == "mx" and english_only) else COUNTRY_NAMES[country]
    picked = sample(rows, count, rng, country + " postal code")
    out = []
    english_streets = [s for s in streets if not french_name(s["name"])]
    for name, row in zip(name_list, picked):
        # French street names belong in Quebec and New Brunswick, not the rest of Canada.
        choices = streets if country != "ca" or row["stateCode"] in ("QC", "NB") else english_streets
        street = street_line(country, rng.choice(choices)["name"], types, rng)
        if country == "mx":
            out.append([name, street, row["placeName"], row["county"], row["state"],
                        row["postalCode"], country_name])
        else:
            out.append([name, street, row["placeName"], row["stateCode"] or row["state"],
                        row["postalCode"], country_name])
    return out


def header(country):
    if country == "mx":
        return ["name", "street", "colonia", "city", "state", "postalCode", "country"]
    return ["name", "street", "city", "state", "postalCode", "country"]


def main():
    p = argparse.ArgumentParser(description="Print random test data entries.")
    p.add_argument("kind", choices=["record", "people", "business", "street", "postal"],
                   help="record: whole records with name, street, city, state, postal code and "
                        "country; people: first and last name pairs; business: organization names; "
                        "street: common street names; postal: postal code rows with place and state")
    p.add_argument("--count", type=int, required=True, help="how many entries to print")
    p.add_argument("--list", choices=["michigan", "national"], help="business names only")
    p.add_argument("--business", choices=["michigan", "national"],
                   help="record only: use names from this business list instead of people")
    p.add_argument("--country", choices=COUNTRIES, help="record, street and postal only")
    p.add_argument("--seed", type=int, help="the same seed gives the same entries")
    names = p.add_mutually_exclusive_group()
    names.add_argument("--spanish", action="store_true",
                       help="people only: use the Spanish names, every one with a Spanish letter")
    names.add_argument("--french", action="store_true",
                       help="use the Quebec French names, every one with a French letter; with "
                            "--country ca, also Quebec addresses with French letters")
    names.add_argument("--mix", action="store_true",
                       help="people only: use the U.S., Spanish and French names together")
    p.add_argument("--english-only", action="store_true",
                   help="Mexico only: use the file with plain U.S. English letters "
                        "instead of the one with Spanish letters")
    a = p.parse_args()
    # Print UTF-8 whatever the system's default text encoding is, so French and Spanish
    # letters don't stop the script on Windows.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if (a.spanish or a.mix) and a.kind not in ("people", "record"):
        sys.exit("--spanish and --mix are for people names and records only.")
    if (a.spanish or a.mix) and a.business:
        sys.exit("--spanish and --mix are for people names; leave them out with --business.")
    if a.french and a.kind == "business":
        sys.exit("--french is for people names, records, streets and postal codes, not business names.")
    if a.french and a.business:
        sys.exit("--french is for people names; leave it out when you use --business.")
    if a.french and a.kind in ("street", "postal") and a.country != "ca":
        sys.exit("French addresses are for Quebec: add --country ca.")
    if a.english_only and a.country != "mx":
        sys.exit("--english-only is for Mexico only: add --country mx.")
    if a.english_only and (a.spanish or a.french or a.mix):
        sys.exit("--english-only is for plain letters, and --spanish, --french and --mix add names "
                 "with accents. Leave one of them out.")
    if a.list and a.kind != "business":
        sys.exit("--list is for business names only; for records use --business.")
    if a.business and a.kind != "record":
        sys.exit("--business is for records only.")
    if a.country and a.kind not in ("record", "street", "postal"):
        sys.exit("--country is for record, street and postal only.")
    rng = random.Random(a.seed)

    def mexico():
        return load("mexico-english-only.json" if a.english_only else "mexico-spanish-characters.json")

    people_files = (["test-data-names-spanish-characters.json"] if a.spanish
                    else ["test-data-names-french-characters.json"] if a.french
                    else ["test-data-names.json", "test-data-names-spanish-characters.json",
                          "test-data-names-french-characters.json"] if a.mix
                    else ["test-data-names.json"])

    if a.kind == "record":
        if not a.country:
            sys.exit("record needs --country us, ca or mx.")
        if a.business:
            key = {"michigan": "michiganNames", "national": "nationalNames"}[a.business]
            name_list = sample(load("test-data-business-names.json")[key], a.count, rng, a.business)
        else:
            name_list = person_names(people_files, a.count, rng)
        rows = records(a.country, a.count, rng, name_list, a.english_only, a.french)
        print("\t".join(header(a.country)))
        for row in rows:
            print("\t".join(row))
    elif a.kind == "people":
        for n in person_names(people_files, a.count, rng):
            print(n)
    elif a.kind == "business":
        if not a.list:
            sys.exit("business needs --list michigan or --list national.")
        d = load("test-data-business-names.json")
        key = {"michigan": "michiganNames", "national": "nationalNames"}[a.list]
        for n in sample(d[key], a.count, rng, a.list):
            print(n)
    elif a.kind == "street":
        if not a.country:
            sys.exit("street needs --country us, ca or mx.")
        names = (mexico()["streetNames"] if a.country == "mx"
                 else load("quebec-french-characters.json")["streetNames"] if a.french
                 else load("street-names.json")[a.country]["names"])
        for n in sample([e["name"] for e in names], a.count, rng, a.country + " street name"):
            print(n)
    else:
        if not a.country:
            sys.exit("postal needs --country us, ca or mx.")
        rows = (mexico()["postalCodes"] if a.country == "mx"
                else load("quebec-french-characters.json")["postalCodes"] if a.french
                else load("postal-codes.json")[a.country])
        country = {"us": "United States", "ca": "Canada",
                   "mx": "Mexico" if a.english_only else "México"}[a.country]
        for r in sample(rows, a.count, rng, a.country + " postal code"):
            state = r["state"] if a.country == "mx" else (r["stateCode"] or r["state"])
            parts = [r["postalCode"], r["placeName"], state, country]
            if r.get("military"):
                parts.append("(military)")
            print("\t".join(x for x in parts if x))


if __name__ == "__main__":
    main()
