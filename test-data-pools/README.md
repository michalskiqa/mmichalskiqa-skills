# test-data-pools

Realistic names and addresses for test data, taken from public lists instead of made up.

When you ask an AI tool for test data, it tends to make up the same values every time, like "John Smith" at "123 Main St". This skill gives Claude lists of common real names, streets, cities and postal codes to pick from instead. Your test data looks like real data, and it doesn't repeat from one project to the next.

## What you get

| List | What's in it | Sample entries |
|:---|:---|:---|
| U.S. people names | 569 common first names and 119 common last names, in plain letters | Raymond Mitchell, Russell Walker |
| Spanish people names | 200 first names and 150 last names, every one with a Spanish letter (á, é, í, ó, ú, ü or ñ) | Ramón Lomelí, José Alejandro Munguía, Germán Dueñas |
| French people names | 189 Quebec first names and 156 Quebec last names, every one with a French letter (such as é, è, ê, ç, ë, ï or œ) | Cédrik Bédard, Louis-Étienne Côté, Léana Chéné |
| Business names | 1,000 Michigan and 1,000 national nonprofit names, with famous names changed | EMMANUEL FAITH OUTREACH MINISTRY, MONTGOMERY FIRE FIGHTER ASSOCIATION |
| U.S. and Canada streets | The 100 most common street names and 15 most common street types for each country | Franklin, Anderson; Rd, St, Ave |
| U.S. and Canada postal codes | 1,000 real postal codes for each country, each with its town and state or province | 55016 Cottage Grove MN United States; L3J 0N6 Beamsville ON Canada |
| Mexico streets and postal codes | 100 street names, 16 street types and 1,000 postal codes, in a Spanish-letters version and a plain-letters version | Hermenegildo Galeana; 88598 Ferrocarril Oriente, Tamaulipas, México |
| Quebec addresses | 260 Quebec postal codes with the towns spelled the official way, and 200 Quebec street names, each with a French letter | 7738, rue du Château; G6V 5E7 Lévis QC Canada |
| Michigan addresses | 10 common Michigan street names, USPS street suffixes and 20 Michigan cities with their ZIP codes | Lansing 48906 |

People names are picked at random and paired at random, so no pair is a real person. Most business names are real organizations; see "Known limits."

## Install it

You need [Claude Code](https://claude.com/claude-code). On Windows, install [Git for Windows](https://git-scm.com/downloads/win) first, or the first command below fails with "git not found." You don't need Python to use the skill in Claude; it's only for running the picker yourself (see "Without Claude").

In Claude Code, type these two commands, one at a time:

```
/plugin marketplace add michalskiqa/mmichalskiqa-skills
```

```
/plugin install test-data-pools@mmichalskiqa-skills
```

The first command adds this collection of skills. The second installs the test data skill from it. If Claude Code says to run `/reload-plugins`, type that too.

To get a newer version later, type `/plugin`, open the **Installed** tab, choose test-data-pools and choose **Update now**.

## Your first request

Mention the skill by name and say what you need in plain words. For example:

- "Using test-data-pools, make 20 test customers with U.S. addresses."
- "Using test-data-pools, make 10 people with Spanish names and Mexico addresses with Spanish letters."
- "Using test-data-pools, make 10 Quebec customers with French names and addresses."
- "Using test-data-pools, give me 15 Michigan business payers with Lansing-area addresses."
- "Using test-data-pools, make 50 customers across the U.S., Canada and Mexico, as a CSV file."

Claude takes the values from the lists instead of making them up.

Claude shows the data in the chat unless you ask for a file, such as a CSV.

## Your options

- **U.S. names:** the default. Common U.S. first and last names in plain letters.
- **Spanish names:** ask for Spanish names or names with Spanish letters. Every name in this list has an accent, ñ or ü, so it's a good test of whether a system accepts, stores, searches and prints those letters.
- **French names:** ask for French names or names with French letters. Every name in this list has a French letter, such as é, è, ç or ï, and they're common names in Quebec.
- **A mix:** ask for a mix of names, and Claude draws from the U.S., Spanish and French lists.
- **Plain letters only:** ask for names and addresses with plain U.S. English letters, for systems that can't take accents. The Mexico data has a plain-letters version for this. The picker won't mix it with Spanish or French names, because those have accents.
- **Two-part first names:** many Spanish first names have two parts, like María José. They test whether a system accepts a space in a first name. Some French first names have two parts joined by a hyphen, like Jean-François, which tests whether a system accepts a hyphen.
- **Addresses:** ask for U.S., Canada, Mexico or Michigan addresses. Each address uses a real postal code with its matching town and state or province, and includes the country.
- **Quebec addresses with French letters:** ask for Quebec or French addresses. The towns are spelled the official way, such as Montréal and Trois-Rivières, and every street name has a French letter. The street line is written the Quebec way: 1234, rue des Érables.

## Without Claude

The skill comes with a small script, `pick.py`, that prints random entries. It needs Python 3. Run it from the skill's folder, the one with `pick.py` in it.

| Command | What it prints | Sample |
|:---|:---|:---|
| `python3 pick.py record --country us --count 3` | Whole records: name, street, city, state, postal code and country, with a header line | Cynthia Young, 1034 Industrial Dr, Belgrade, NE, 68623, United States |
| `python3 pick.py record --country mx --count 3 --spanish` | Mexico records with Spanish names, plus the colonia | Ángel Manuel Téllez, Calle Hidalgo 94, San Luis Cholul, Mérida, Yucatán, 97305, México |
| `python3 pick.py record --country ca --count 3 --french` | Quebec records with French names and French street names | Loïc Pagé; 7738, rue du Château; Québec; QC; G2N 1M9; Canada |
| `python3 pick.py record --country ca --count 3 --business national` | Records with business names instead of people | DAUGHTERS OF THE FATHER, 6490 Victoria Dr, Sainte-Marie-De-Kent, NB, E4S 1B9, Canada |
| `python3 pick.py people --count 3` | U.S. names | Raymond Mitchell |
| `python3 pick.py people --count 3 --spanish` | Spanish names | Ramón Lomelí |
| `python3 pick.py people --count 3 --french` | French names | Cédrik Bédard |
| `python3 pick.py people --count 4 --mix` | All three name lists together | Denise Gariépy |
| `python3 pick.py business --list michigan --count 3` | Business names, Michigan or national | EMMANUEL FAITH OUTREACH MINISTRY |
| `python3 pick.py street --country us --count 3` | Street names for `us`, `ca` or `mx` | Franklin |
| `python3 pick.py street --country ca --count 3 --french` | Quebec street names with French letters | avenue des Érables |
| `python3 pick.py postal --country ca --count 3` | Postal code, town and province or state, plus the country | L3J 0N6 Beamsville ON Canada |
| `python3 pick.py postal --country mx --count 3 --english-only` | Mexico rows in plain letters | 40815 La Barranca de Marmolejo Guerrero Mexico |

Records print with a tab between fields, so you can paste them into a spreadsheet. In the table above, semicolons stand in for the tabs in the Quebec sample, because its street line has a comma in it.

Add `--seed` and a number, such as `--seed 42`, to get the same entries again on a later run.

You can also copy entries straight from the files in `skills/test-data-pools/data/`.

## Known limits

- **Postal codes:** the codes and towns are real, but nobody promises they're current. Don't use them to send real mail.
- **Military codes:** 9 of the U.S. postal codes are military (APO or FPO) codes with no state.
- **Business names:** most are the real names of real nonprofits, such as a local church or booster club. Names of famous organizations were changed, so you won't see Rotary, the United Way or a well-known college. If a real local name would be awkward, such as in a demo for a client in the same town, pick another one.
- **No companies:** the business names come from nonprofits, so there are no company names like "Smith Plumbing LLC". Some read like a person's name, such as a memorial fund; skip those if that matters for your test.
- **Spanish name spellings:** the source lists write names without accents. The accents, ñ and ü in this list were added using standard Spanish spelling. Some people spell their names differently, for example Nevarez instead of Nevárez, or Alex instead of Álex. The Census list writes De León and De Jesús as one word; this list writes them as two.
- **Spanish first names:** they come from Spain's name statistics, so they're common names in Spain. Names with "del" or "de los", like María del Carmen, aren't included.
- **French name spellings:** the first-name source writes names in capitals without accents. The accents in this list were added using standard French spelling. Some people spell their names without them, for example Eric instead of Éric.
- **French first names:** they come from Quebec's baby name lists, so they're common names in Quebec. Names that read the same as an English or Spanish name without accents, like Eva and Andrea, were left out.
- **Quebec streets:** a street name isn't tied to the town in its record. The names are common across Quebec.
- **Dashes in Quebec town names:** two towns use an en dash (–), not a hyphen: Métabetchouan–Lac-à-la-Croix and Saint-Lin–Laurentides. That's the official spelling, and it tests whether a system keeps the dash.
- **French addresses outside Quebec:** the French version covers Quebec only. New Brunswick rows stay in the plain Canada list, with their towns in plain letters.
- **Mexico addresses:** `county` holds the municipality, and `placeName` is the neighborhood (colonia).
- **Michigan ZIP codes:** they came from ZIP code websites, not from USPS.

## How the lists were made

**U.S. people names:** the top 100 boys' and girls' names for each birth year from 1976 through 2025, merged, and the top 100 surnames from the 1990, 2000 and 2010 Census lists, merged.

**Spanish people names:**
- First names: the most common first names in Spain, one-part and two-part, that have a Spanish letter in standard Spanish spelling, 100 women's names and 100 men's names. Two-part names that normally have "del" or "de los" and names spelled the Catalan way were left out.
- Last names: the most common surnames that at least half the people who have them reported as Hispanic in the 2000 Census, and that have a Spanish letter in standard Spanish spelling, until 150 were found.

**French people names:**
- First names: the most common first names given to babies in Quebec from 1980 to 2025 that have a French letter in standard French spelling, 100 women's names and 89 men's names. A name spelled with and without a hyphen, like MARIE EVE and MARIE-EVE, was counted as one name.
- Last names: last names from Quebec's official place names that honor a person by first and last name, such as Parc Henri-Fréchette, when the last name has a French letter. First names and words that aren't family names were removed, leaving 156.

**Quebec addresses:** the 260 Quebec rows from the Canada postal code list, with each town spelled the way Quebec's official place-name list writes it (Montreal became Montréal), and the 200 Quebec street names with a French letter that the most Quebec municipalities use. Highways were left out.

**Business names:** 1,000 nonprofit names picked at random from the IRS Michigan file and 1,000 from the four IRS regional files, after dropping private foundations, trusts and names that start with a person's name. Names of famous organizations, such as national clubs, colleges, companies, landmarks and well-known people, were changed to a made-up name close to the original, with the rest kept: RONALD MCDONALD HOUSE CHARITIES OF ROCHESTER NY INC became RONALD MCDOWELL HOUSE CHARITIES OF ROCHESTER NY INC. No changed name matches a name in the IRS files.

**Street names:** each country's street names were counted once per local area (U.S. counties, Canadian census subdivisions and Mexican municipalities), and the 100 names found in the most areas were kept. Street types were counted separately.

**Postal codes:** 1,000 rows picked at random from each country's GeoNames file.

**Michigan addresses:** the 10 most common Michigan street names from a news article, USPS suffix abbreviations, and cities with ZIP codes in Ingham, Barry and Gogebic counties.

Each data file has `purpose`, `howToUse` and `sources` fields with the full details.

## Sources and credits

- **U.S. people names:** Social Security Administration, [Popular Baby Names](https://www.ssa.gov/oact/babynames/), read 2026-10-30. U.S. Census Bureau, [Frequently Occurring Surnames](https://www.census.gov/topics/population/genealogy/data.html), 1990, 2000 and 2010, read 2026-10-30.
- **Spanish first names:** Fuente: Sitio web del INE: [www.ine.es](https://www.ine.es/daco/daco42/nombyapel/nombyapel2.htm). Instituto Nacional de Estadística (Spain), names held by 20 or more people as of 1 January 2022, downloaded 2026-12-21, used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Accents were added, and names were selected as described above. This list is not an INE product, and INE doesn't endorse it.
- **Spanish last names:** U.S. Census Bureau, [Frequently Occurring Surnames from the Census 2000](https://www.census.gov/topics/population/genealogy/data/2000_surnames.html), downloaded 2026-12-21.
- **French first names:** Source: Retraite Québec, [Banque de prénoms - Filles](https://www.donneesquebec.ca/recherche/dataset/banque-de-prenoms-filles) and [Banque de prénoms - Garçons](https://www.donneesquebec.ca/recherche/dataset/banque-de-prenoms-garcons), 1980-2025, downloaded 2026-12-24, used under [CC BY 4.0](https://www.donneesquebec.ca/licence/). Accents were added, and names were selected as described above. This list is not a Retraite Québec product.
- **French last names, Quebec town names and Quebec street names:** Source: Commission de toponymie du Québec, [Toponymes officiels](https://www.donneesquebec.ca/recherche/dataset/toponymes-officiels) and [Odonymes officiels](https://www.donneesquebec.ca/recherche/dataset/odonymes-officiels), downloaded 2026-12-24, used under [CC BY 4.0](https://www.donneesquebec.ca/licence/). Names were selected as described above. These lists are not Commission de toponymie products.
- **Business names:** Internal Revenue Service, [Exempt Organizations Business Master File Extract](https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf), downloaded 2026-12-08 and again on 2026-12-24.
- **U.S. street names:** U.S. Census Bureau, 2026 TIGER/Line® Feature Names files, downloaded 2026-12-11. TIGER/Line® is a registered trademark of the U.S. Census Bureau. This plugin isn't a Census Bureau product, and the trademark refers only to the source of the data.
- **Canada street names:** Adapted from Statistics Canada, Road Network File, 2021. This does not constitute an endorsement by Statistics Canada of this product. Used under the [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence).
- **Mexico street names:** Fuente: INEGI, Catálogo Único de Claves Geoestadísticas (vialidades), consulted 2026-12-11. The names were counted and filtered as described above; the result is not an INEGI product. Used under [INEGI's terms of free use](https://www.inegi.org.mx/inegi/terminos.html).
- **Postal codes:** [GeoNames](https://www.geonames.org) postal code files US, CA_full and MX, downloaded 2026-12-11, licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Michigan addresses:** WGRD radio, "These Are the 10 Most Common Street Names in Michigan"; USPS Publication 28, Appendix C1; and ZIP code sites, all read 2026-11-16. The full list of sites is in the file's `sources` field.
