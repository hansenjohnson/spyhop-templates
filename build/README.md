# Building the NARWC template

The template in this repository (`narwc`, and its zip in `zips/`; up to 1.1 there were three, `narwc-pop`,
`narwc-intermediate` and `narwc-line-transect`, which the script removes) is made by `build_templates.py` from the lists in `lists/`, using Spyhop itself, so they always match what
Spyhop writes. Don't edit the template folder by hand: change the script or the lists, rebuild, and check the
differences with `git diff` before committing.

```
git clone https://github.com/hansenjohnson/spyhop        (or any Spyhop source folder of the version you're building for)
python3 build/build_templates.py ../spyhop               (run from this repository's top folder)
```

Use the Spyhop version the templates are for: the script records it as `made_with`, and `MIN_SPYHOP` in the script
is the oldest Spyhop that can use them (raise it when the templates use something new).

## What the script sets

- **Lists** (`lists/*.csv`): the full NARWC lists from the NARWC User's Guide v8, with Spyhop's own labels and
  definitions. The script turns them into Spyhop's list columns, and:
  - Count precision's "Unknown" becomes "Number unknown" (speech to text hears "unknown" as "unid");
  - Photos leaves out Cine (3) and calls Stills (2) "Photos" and 5 "Photos and video";
  - ID reliability 9's definition says the export writes it for vessels, gear, debris and human activity;
  - Effort entries get their Status and their **Code**, NARWC's leg type (0 off watch, 1 transit, 2 survey line,
    3 cross-leg, 4 circling), from the `narwc_leg` column;
  - `animal_heading.csv` is kept for reference only (Spyhop records the animal heading as a bearing and codes it at
    export).
- **Tables:** Sightings gets a hidden **SST** column (an instrument reading, water temperature, °C); Effort's
  **Transect**, **Area** and **Stratum** (LEGNO, BLOCK, STRATUM) are switched on (blanks allowed).
- **Rules** (`rules()`): the NARWC checks Error check applies (calves and counts, Number unknown, conditions on
  watch, unidentified species, Mother and calf, the heading of travelling animals, and a note for a sighting on a
  survey line with no bearing or distance).
- **index.json** (`write_index()`): each template's name, version, description, minimum Spyhop and zip, which Spyhop
  reads (from the `main` branch) for Survey → Templates → Official templates. Push it with the templates.
- **Settings:** the NARWC export format `auto` (suggested by the data at export), the Log hidden, audio recording off, the distance unit guessed (below 5 nm, above 5 m).
- **Colors:** Effort entries by name (`COLORS`); species by `species_colors()`: Spyhop's own color for a species in its default list, else `SPECIES_PALETTE` in turn.
- **Identity:** name `NAME` (= the folder name), version `VERSION`, `DESCRIPTION`, and the change notes `NOTES`.

## The lists

`lists/` holds the lists as reviewed (see `lists/README.md`; its table of columns describes the first draft: the
`aphia_id` column is no longer used). Codes are added between guide versions, so check them with the database's
data manager before each season, edit the CSVs, rebuild, and give the template a new `VERSION` and `NOTES`.

When you release new versions: raise `VERSION` (and `MIN_SPYHOP` if they need a newer Spyhop), write `NOTES`, rebuild, add an entry at the top of `CHANGELOG.md`, and push the template folder, `zips/` and `index.json` together.
