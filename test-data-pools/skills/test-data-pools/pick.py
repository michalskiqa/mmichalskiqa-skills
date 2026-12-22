#!/usr/bin/env python3
"""Print random entries from the test data lists in this skill's data/ folder.

Examples:
  python3 pick.py people --count 10
  python3 pick.py people --count 10 --spanish
  python3 pick.py people --count 10 --mix
  python3 pick.py business --list michigan --count 25
  python3 pick.py street --country ca --count 5
  python3 pick.py postal --country mx --count 5 --seed 42
  python3 pick.py postal --country mx --count 5 --english-only

People names: by default the picker reads the common U.S. names, in plain letters.
--spanish reads the Spanish names, where every name has a Spanish letter (José García).
--mix reads both lists together.

Mexico data comes in two versions. By default the picker reads the version with
Spanish letters (Ciudad de México). Add --english-only for plain letters
(Distrito Federal).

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


def main():
    p = argparse.ArgumentParser(description="Print random test data entries.")
    p.add_argument("kind", choices=["people", "business", "street", "postal"],
                   help="people: first and last name pairs; business: nonprofit-style names; "
                        "street: common street names; postal: postal code rows with place and state")
    p.add_argument("--count", type=int, required=True, help="how many entries to print")
    p.add_argument("--list", choices=["michigan", "national"], help="business names only")
    p.add_argument("--country", choices=COUNTRIES, help="street and postal only")
    p.add_argument("--seed", type=int, help="the same seed gives the same entries")
    names = p.add_mutually_exclusive_group()
    names.add_argument("--spanish", action="store_true",
                       help="people only: use the Spanish names, every one with a Spanish letter")
    names.add_argument("--mix", action="store_true",
                       help="people only: use the U.S. names and the Spanish names together")
    p.add_argument("--english-only", action="store_true",
                   help="Mexico only: use the file with plain U.S. English letters "
                        "instead of the one with Spanish letters")
    a = p.parse_args()
    if (a.spanish or a.mix) and a.kind != "people":
        sys.exit("--spanish and --mix are for people names only.")
    if a.english_only and a.country != "mx":
        sys.exit("--english-only is for Mexico only: add --country mx.")
    if a.list and a.kind != "business":
        sys.exit("--list is for business names only.")
    if a.country and a.kind not in ("street", "postal"):
        sys.exit("--country is for street and postal only.")
    rng = random.Random(a.seed)

    def mexico():
        return load("mexico-english-only.json" if a.english_only else "mexico-spanish-characters.json")

    if a.kind == "people":
        files = (["test-data-names-spanish-characters.json"] if a.spanish
                 else ["test-data-names.json", "test-data-names-spanish-characters.json"] if a.mix
                 else ["test-data-names.json"])
        firsts, lasts = [], []
        for f in files:
            d = load(f)
            firsts += [n for n in d["firstNames"] if n not in firsts]
            lasts += [n for n in d["lastNames"] if n not in lasts]
        if a.count > min(len(firsts), len(lasts)):
            sys.exit(f"--count {a.count} is more than the {min(len(firsts), len(lasts))} names in the shorter list.")
        for f, l in zip(sample(firsts, a.count, rng, "first name"), sample(lasts, a.count, rng, "last name")):
            print(f"{f} {l}")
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
        names = mexico()["streetNames"] if a.country == "mx" else load("street-names.json")[a.country]["names"]
        for n in sample([e["name"] for e in names], a.count, rng, a.country + " street name"):
            print(n)
    else:
        if not a.country:
            sys.exit("postal needs --country us, ca or mx.")
        rows = mexico()["postalCodes"] if a.country == "mx" else load("postal-codes.json")[a.country]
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
