---
name: test-data-pools
description: Lists to draw from when making test or seed data that needs people's names, business or organization names, street addresses, or a city, state or province and postal code that go together, for the U.S., Canada or Mexico, including Spanish-letter names, Mexican addresses with accents, and Quebec French names and addresses with French letters. A bundled script prints whole records with name, street, city, state, postal code and country. Use whenever you would otherwise make up names or addresses for test data, fixtures, seed files, demo data or sample records.
---

# test-data-pools

When test or seed data needs a person, an organization or an address, take the values from the lists in `data/` instead of making them up. Made-up values repeat across projects by habit ("John Smith", "123 Main St", "Acme Corp") and some stand out as unusual. These lists give common, realistic values.

Done means:

- Every name, street, city, state, postal code and country came from `data/`, picked at random.
- Each address's postal code, city and state come from one postal row, so they go together, and each address names its country.
- The data is in the chat, or in the file format and folder the person asked for.

Non-goals: checking real mail delivery, and data for countries other than the U.S., Canada and Mexico.

## Picker

`pick.py` in this folder prints random entries. Use it for whole records, because it keeps each postal row together and adds the country:

```bash
python3 pick.py record --country us --count 10
python3 pick.py record --country mx --count 10 --spanish
python3 pick.py record --country ca --count 10 --business national
python3 pick.py record --country ca --count 10 --french
python3 pick.py people --count 10 --mix
python3 pick.py business --list michigan --count 25
python3 pick.py street --country ca --count 5
python3 pick.py postal --country mx --count 5 --english-only
```

- `record` prints a header line, then one tab-separated record per line: name, street, city, state, postal code and country. Mexico records add the colonia (neighborhood) before the city.
- Names are people unless `--business michigan` or `--business national` picks organizations. `--spanish` gives Spanish-letter names only, `--french` gives Quebec French-letter names only, and `--mix` draws from all three name lists.
- For Canada, `--french` also uses Quebec postal codes with the towns spelled the official way (Montréal) and Quebec street names with French letters, written the Quebec way: `1234, rue des Érables`. It works with `street` and `postal` too, with `--country ca`.
- For Mexico, the picker reads the Spanish-letter file unless you add `--english-only`. Add `--spanish` or `--mix` for Mexican people names too, because the default names are U.S. names. `--english-only` can't go with `--spanish`, `--french` or `--mix`, because those add names with accents.
- In plain Canada records, a French street name in Quebec or New Brunswick is written the Quebec way too: `1234, rue des Érables`.
- The same `--seed` gives the same entries again. A single run never repeats an entry.

Before the first `pick.py` command, check for Python with this command. It prints the name of a Python that works, or nothing, and it never fails:

```bash
for p in python3 python py; do $p -c "import sys" >/dev/null 2>&1 && { echo $p; break; }; done; true
```

- If it prints a name, run `pick.py` with that name in place of `python3`.
- If it prints nothing, don't try to run Python. On Windows, `python` and `python3` can exist without Python installed and fail with a Microsoft Store message. Pick at random from the same files another way, such as with PowerShell. Follow the same rules, and never make up a value that isn't in the files.

## What's in data/

| File | What it holds |
|:---|:---|
| `test-data-names.json` | `firstNames` (569) and `lastNames` (119), common U.S. names in plain U.S. English letters |
| `test-data-names-spanish-characters.json` | `firstNames` (200) and `lastNames` (150), common Spanish names, every one with a Spanish letter (á, é, í, ó, ú, ü or ñ), such as María José, Íñigo and Zúñiga |
| `test-data-names-french-characters.json` | `firstNames` (189) and `lastNames` (156), common Quebec French names, every one with a French letter (such as é, è, ê, ç, ë, ï or œ), such as Marie-Ève, Loïc and Côté |
| `test-data-business-names.json` | `michiganNames` (1,000) and `nationalNames` (1,000), real U.S. nonprofit names in upper case, with famous names changed |
| `street-names.json` | For `us` and `ca`: the 100 most common street names and the 15 most common street types |
| `postal-codes.json` | For `us` and `ca`: 1,000 real postal codes, each with its place name and state or province |
| `mexico-spanish-characters.json` | Mexico: 1,000 postal codes, 100 street names and 16 street types, with Spanish letters kept; Mexico City is Ciudad de México |
| `mexico-english-only.json` | The same Mexico rows in the same order, in plain U.S. English letters; Mexico City is Distrito Federal |
| `quebec-french-characters.json` | Quebec: 260 postal codes with the towns spelled the official way, and 200 common street names, each with a French letter, such as rue des Érables |
| `michigan-addresses.json` | 10 Michigan street names, USPS street suffixes and 20 Michigan cities with their ZIP codes |

Each file also has `purpose`, `howToUse` and `sources` fields. Read `howToUse` before using a file by hand. Keep the `sources` field with any copy of the data, because it credits where each list came from.

## Rules

- Show the data in the chat unless the request asks for a file. When it asks for a file but doesn't say what kind (such as CSV, JSON or SQL) or which folder, ask about those before making it.
- Pick values at random. Don't take the first entries of a list.
- Every address includes a Country field with the full country name: United States, Canada, or México in the Spanish-letter version and Mexico in the English-only version.
- Use `test-data-names-spanish-characters.json` alone when the data should have Spanish letters, such as to test that a system accepts, stores and prints accents and ñ. Keep both parts of a two-part first name, such as María José, in the first name field.
- Use `test-data-names-french-characters.json` alone when the data should have French letters. Keep a hyphenated first name, such as Jean-François, together in the first name field.
- Write a Quebec street line as the number, a comma, then the street with its type in lower case: `1234, rue des Érables`. The province is QC and the country is Canada.
- Use `mexico-spanish-characters.json` to test Spanish letters, and `mexico-english-only.json` when the system takes only plain letters or accents aren't what you're testing.
- Convert case and format to what the target system stores. The business names are upper case; the people names are title case.

## Gotchas

- Most business names are real organizations. Famous ones, such as national clubs, colleges and companies, were changed to a close made-up name, but a local club or church is its real name. Pick another name when a real local organization's name would be a problem, such as a demo for a client in the same town.
- Some business names read as a person's name, such as a memorial fund. Skip those when the field should be an organization.
- The 9 U.S. postal rows marked `"military": true` are APO or FPO codes with no state. The picker leaves them out of records; use them only when testing military addresses.
- A Quebec street name isn't tied to the town in its record; the street names are common across Quebec.
- Two Quebec town names use an en dash (–), not a hyphen: Métabetchouan–Lac-à-la-Croix and Saint-Lin–Laurentides. That's the official spelling, so keep it.
- Postal codes and places are real, but GeoNames doesn't promise they're current. Don't use them to check real mail.
