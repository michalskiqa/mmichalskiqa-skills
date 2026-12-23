---
name: test-data-pools
description: Lists to draw from when making test or seed data that needs people's names, business or organization names, street names, or a city, state or province and postal code that go together, for the U.S., Canada or Mexico. Use whenever you would otherwise make up names or addresses for test data, fixtures, seed files, demo data or sample records.
---

# test-data-pools

When test or seed data needs a person, an organization or an address, take the values from the lists in `data/` instead of making them up. Made-up values repeat across projects by habit ("John Smith", "123 Main St", "Acme Corp") and some stand out as unusual. These lists give common, realistic values.

## What's in data/

| File | What it holds |
|:---|:---|
| `test-data-names.json` | `firstNames` (569) and `lastNames` (119), common U.S. names in plain U.S. English letters |
| `test-data-names-spanish-characters.json` | `firstNames` (200) and `lastNames` (150), common Spanish names, every one with a Spanish letter (á, é, í, ó, ú, ü or ñ), such as María José, Íñigo and Zúñiga |
| `test-data-business-names.json` | `michiganNames` (1,000) and `nationalNames` (1,000), scrambled U.S. nonprofit names in upper case |
| `street-names.json` | For `us` and `ca`: the 100 most common street names and the 15 most common street types |
| `postal-codes.json` | For `us` and `ca`: 1,000 real postal codes, each with its place name and state or province |
| `mexico-spanish-characters.json` | Mexico: 1,000 postal codes, 100 street names and 16 street types, with Spanish letters kept; Mexico City is Ciudad de México |
| `mexico-english-only.json` | The same Mexico rows in the same order, in plain U.S. English letters; Mexico City is Distrito Federal |
| `michigan-addresses.json` | 10 Michigan street names, USPS street suffixes and 20 Michigan cities with their ZIP codes |

Each file also has `purpose`, `howToUse` and `sources` fields. Read `howToUse` before using a file.

## Rules

- Show the data in the chat unless the request asks for a file. When it asks for a file but doesn't say what kind (such as CSV, JSON or SQL) or which folder, ask about those before making it.
- Pick values at random. Don't take the first entries of a list.
- Pair a random first name with a random last name. Don't reuse the same pairs across data sets for different clients.
- Build an address from a made-up house number, a street name, a street type and one postal code row. Keep the postal code, place name and state or province from the same row, so they go together.
- Every address includes a Country field with the full country name: United States, Canada, or México in the Spanish-characters version and Mexico in the English-only version. The rows in the lists don't carry a country; it comes from which country's list the row is in.
- People names: use `test-data-names.json` for common U.S. names in plain letters. Use `test-data-names-spanish-characters.json` alone when the data should have Spanish letters, such as to test that a system accepts, stores and prints accents and ñ. For a mix, draw from both files.
- Many Spanish first names have two parts, such as María José and José Luis. Keep both parts together in the first name field.
- Mexico data comes in two versions. Use `mexico-spanish-characters.json` to test Spanish letters. Use `mexico-english-only.json` when the system only takes plain U.S. English letters, or when accents aren't what you're testing.
- Convert case and format to what the target system stores. The business names are upper case; the people names are title case.
- Skip any business name that reads as a person's name, such as a memorial fund.
- The 9 U.S. postal rows marked `"military": true` are APO or FPO codes with no state. Use them only when testing military addresses.
- Postal codes and places are real, but GeoNames doesn't promise they're current. Don't use them to check real mail.

## Picker

`pick.py` in this folder prints random entries:

```bash
python3 pick.py people --count 10
python3 pick.py people --count 10 --spanish
python3 pick.py people --count 10 --mix
python3 pick.py business --list michigan --count 25
python3 pick.py street --country ca --count 5
python3 pick.py postal --country mx --count 5 --seed 42
python3 pick.py postal --country mx --count 5 --english-only
```

For people, the picker reads the U.S. names unless you add `--spanish` (Spanish names only) or `--mix` (both). For Mexico, it reads the Spanish-characters file unless you add `--english-only`.

The same `--seed` gives the same entries again. A single run never repeats an entry.

If `python3` isn't available, such as on a Windows machine without Python, pick at random from the same files in the `data` folder another way, such as with PowerShell. Follow the same rules, and never make up a value that isn't in the files.
