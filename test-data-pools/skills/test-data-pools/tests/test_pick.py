#!/usr/bin/env python3
"""Tests for pick.py. Run: python3 tests/test_pick.py (exits 1 on a failure)."""
import json
import os
import subprocess
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICK = os.path.join(SKILL, "pick.py")
DATA = os.path.join(SKILL, "data")
SPANISH_LETTERS = set("áéíóúüñÁÉÍÓÚÜÑ")
FRENCH_LETTERS = set("àâçéèêëîïôùûüÿœæÀÂÇÉÈÊËÎÏÔÙÛÜŸŒÆ")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def run(*args):
    r = subprocess.run([sys.executable, "-I", PICK, *args], capture_output=True, text=True,
                       encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def rows(*args):
    code, out, err = run(*args)
    assert code == 0, err
    lines = out.rstrip("\n").split("\n")
    return lines[0].split("\t"), [line.split("\t") for line in lines[1:]]


def test_us_records_keep_postal_rows_together():
    head, body = rows("record", "--country", "us", "--count", "50", "--seed", "1")
    assert head == ["name", "street", "city", "state", "postalCode", "country"]
    assert len(body) == 50
    real = {(r["postalCode"], r["placeName"], r["stateCode"]) for r in load("postal-codes.json")["us"]
            if not r.get("military")}
    for name, street, city, state, code, country in body:
        assert (code, city, state) in real, (code, city, state)
        assert country == "United States"
        assert street.split(" ")[0].isdigit(), street
    assert len({r[0] for r in body}) == 50, "a name repeated"


def test_canada_french_streets_only_in_quebec_and_new_brunswick():
    _, body = rows("record", "--country", "ca", "--count", "900", "--seed", "3")
    french = 0
    for r in body:
        assert r[5] == "Canada"
        if ", " in r[1]:
            french += 1
            assert r[3] in ("QC", "NB"), r
            number, street = r[1].split(", ", 1)
            assert number.isdigit() and street.split(" ")[0] in ("rue", "chemin", "avenue", "route"), r
            assert street != "chemin Principale", r
        else:
            assert not any(f" {t} " in f" {r[1]} " for t in ("Rue", "Chemin", "rue", "chemin")), r
    assert french > 0


def test_principale_never_gets_chemin():
    _, body = rows("record", "--country", "ca", "--count", "1000", "--seed", "11")
    for seed in range(12, 20):
        body += rows("record", "--country", "ca", "--count", "1000", "--seed", str(seed))[1]
    principale = [r[1].split(", ", 1)[1] for r in body if r[1].endswith(" Principale")]
    assert principale and "chemin Principale" not in principale, principale[:5]


def test_mexico_spanish_and_english_versions():
    head, body = rows("record", "--country", "mx", "--count", "40", "--spanish", "--seed", "2")
    assert head == ["name", "street", "colonia", "city", "state", "postalCode", "country"]
    real = {(r["postalCode"], r["placeName"], r["county"], r["state"])
            for r in load("mexico-spanish-characters.json")["postalCodes"]}
    for name, street, colonia, city, state, code, country in body:
        assert (code, colonia, city, state) in real
        assert country == "México"
        assert SPANISH_LETTERS & set(name), name
    _, body = rows("record", "--country", "mx", "--count", "40", "--english-only", "--seed", "2")
    for r in body:
        assert r[6] == "Mexico"
        assert all(ord(c) < 128 for c in "".join(r[1:])), r


def test_business_records_use_the_business_list():
    _, body = rows("record", "--country", "us", "--count", "20", "--business", "national", "--seed", "4")
    names = set(load("test-data-business-names.json")["nationalNames"])
    assert all(r[0] in names for r in body)


def test_same_seed_same_output():
    a = run("record", "--country", "ca", "--count", "10", "--seed", "7")[1]
    b = run("record", "--country", "ca", "--count", "10", "--seed", "7")[1]
    c = run("record", "--country", "ca", "--count", "10", "--seed", "8")[1]
    assert a == b and a != c


def test_too_many_fails_with_no_output():
    code, out, err = run("record", "--country", "us", "--count", "5000")
    assert code != 0 and out == "" and "more than" in err


def test_wrong_option_is_refused():
    code, _, err = run("record", "--country", "us", "--count", "2", "--list", "michigan")
    assert code != 0 and "--business" in err


def test_business_lists_have_no_famous_names_or_repeats():
    d = load("test-data-business-names.json")
    for key in ("michiganNames", "nationalNames"):
        names = d[key]
        assert len(names) == 1000 and len(set(names)) == 1000, key
        for famous in ("RONALD MCDONALD", "UNITED WAY", "ROTARY", "KIWANIS", "AMERICAN LEGION",
                       "LOYAL ORDER OF MOOSE", "UNITED AUTO", "HARVARD", "SPECIAL OLYMPICS"):
            assert not any(famous in n for n in names), (key, famous)


def test_spanish_people_all_have_a_spanish_letter():
    code, out, err = run("people", "--count", "100", "--spanish", "--seed", "5")
    assert code == 0, err
    assert all(SPANISH_LETTERS & set(n) for n in out.splitlines())


def test_french_people_all_have_a_french_letter():
    d = load("test-data-names-french-characters.json")
    assert all(FRENCH_LETTERS & set(n) for n in d["firstNames"] + d["lastNames"])
    code, out, err = run("people", "--count", "100", "--french", "--seed", "5")
    assert code == 0, err
    firsts, lasts = set(d["firstNames"]), set(d["lastNames"])
    for n in out.splitlines():
        first, last = n.split(" ", 1)
        assert first in firsts and last in lasts, n


def test_quebec_records_use_french_streets_and_official_towns():
    head, body = rows("record", "--country", "ca", "--count", "200", "--french", "--seed", "6")
    assert head == ["name", "street", "city", "state", "postalCode", "country"]
    q = load("quebec-french-characters.json")
    real = {(r["postalCode"], r["placeName"]) for r in q["postalCodes"]}
    streets = {s["name"] for s in q["streetNames"]}
    for name, street, city, state, code, country in body:
        assert (code, city) in real and state == "QC" and country == "Canada"
        number, rest = street.split(", ", 1)
        assert number.isdigit() and rest in streets, street
        assert FRENCH_LETTERS & set(name) and FRENCH_LETTERS & set(street), (name, street)
    assert "Montreal" not in {r["placeName"] for r in q["postalCodes"]}


def test_french_addresses_need_canada():
    code, out, err = run("street", "--country", "us", "--count", "2", "--french")
    assert code != 0 and out == "" and "--country ca" in err


def test_prints_utf8_whatever_the_system_encoding():
    env = dict(os.environ, PYTHONIOENCODING="cp437")
    r = subprocess.run([sys.executable, "-s", PICK, "record", "--country", "ca", "--count", "260",
                        "--french"], capture_output=True, env=env)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    out = r.stdout.decode("utf-8")
    assert "Montréal" in out and "–" in out


def test_english_only_refuses_names_with_accents():
    for opt in ("--spanish", "--french", "--mix"):
        code, out, err = run("record", "--country", "mx", "--count", "2", "--english-only", opt)
        assert code != 0 and out == "" and "--english-only" in err, opt


def test_every_data_file_credits_its_sources():
    for f in os.listdir(DATA):
        if f.endswith(".json"):
            assert load(f).get("sources"), f


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok  ", name)
            except AssertionError as e:
                failed += 1
                print("FAIL", name, e)
    sys.exit(1 if failed else 0)
