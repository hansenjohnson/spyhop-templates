# Changelog

The templates in this repository, newest first. Each entry says which Spyhop the templates need; Spyhop asks a
computer with an older Spyhop to update before using them. Spyhop's **Survey → Templates → Official templates** lists
the templates from `index.json` and marks the ones newer than a computer's copy.

## 2026-12-11 — narwc 3.0 (needs Spyhop 0.95)

- **Only the data and the protocol:** Spyhop 0.95 templates carry no settings of a computer's. The template no longer
  hides the Log tab, switches audio off or sets the distance unit guess; each computer keeps its own. It still has
  the lists, tables, rules, shortcuts, the data settings, the resight combining rules and the NARWC export settings
  (now edited in Template → Exports).
- README: Spyhop's new Template tab (Template → Current, Data collection, Dropdowns, Tables, Rules, Resights, Exports).

## 2026-12-11 — narwc 2.3 (needs Spyhop 0.94)

- The Events table's number column is **No** (was EventNo), with the prefix **event_**: its rows are 1, 2, 3… in the
  table and event_1, event_2… in the Log, links and on the map (Spyhop 0.94).
- No Skip on the Events table's ID column (Spyhop 0.93 dropped the option).

## 2026-12-08 — README (no template change)

- Step 4 (Adapt it safely): Spyhop 0.91 no longer checks the template when it's saved or a survey starts; the export
  lists what the file would miss.

## 2026-12-08 — narwc 2.2 (needs Spyhop 0.90)

- Effort rows are numbered **EffNo** (Spyhop 0.90; it replaces the effort segment, Seg), and the Events table's number
  has no prefix (E1 → 1).

## 2026-12-08 — narwc 2.1 (needs Spyhop 0.89)

- **Resight combining rules** (Spyhop 0.89's Tools → Resights → Combining resights) in the template: the most reliable
  species, the most precise count with its time and position, the most calves, all behaviors, the highest photos code.
  They replace the export's choices sighting by sighting.
- **Crew** (`crew.csv`, was `observers.csv`), and a Shown column for events, crew and reticles.
- Behaviors with no NARWC code are left out of the file (listed in the report), with no warning.

## 2026-12-08 — narwc 2.0 (needs Spyhop 0.88)

- **One template for the three NARWC formats**, replacing narwc-pop, narwc-intermediate and narwc-line-transect (they
  differed only in the default export format, Effort's Transect, Area and Stratum, and one rule). The format is
  chosen at export: Spyhop 0.88's Tools → NARWC suggests it from the survey's data (POP with no survey line;
  line-transect when the sightings on survey lines have bearings and distances; otherwise intermediate), and the
  report says which and why. Computers using one of the old templates can switch to narwc with Survey → Templates.
- **Transect, Area and Stratum** on Effort are on for every survey; they may be left blank.
- **The survey-line rule** (a sighting on a survey line has its bearing and distance) is a note, for every survey.
- The check that each chosen entry has a NARWC code is now Spyhop's own (Entries without a code), and the yes/no
  columns hold yes or no (Spyhop 0.88).

## 2026-12-05 — narwc-pop, narwc-intermediate, narwc-line-transect 1.1 (need Spyhop 0.84)

- **Species marker colors** for the whole NARWC list: Spyhop's own colors for the species in its default list (right
  whale red, humpback dark orange…), and a palette of 18 colors in turn for the others.
- **Cues** with short names: Blow, Body, Sub, Splash, Breach and Other (their definitions are unchanged).
- **Alt on Effort rows** (Spyhop 0.84), filled from the default observer altitude: an aircraft's ALT on Effort and
  track records comes from it.
- **The distance unit is guessed** from the distance typed: below 5 → nautical miles, above 5 → meters.
- **Effort colors** are color names (green, royalblue…), so Spyhop's color chooser shows them.
- **Line-transect:** a rule that a sighting on a survey line (Effort TRANSECT) has its bearing and distance, from which
  its position, declination angles and right-angle distance are worked out. The NARWC export's own angle and speed
  warnings are gone (Spyhop 0.84): the data checks are the templates' rules.
- `index.json`, listing the templates for Spyhop's Official templates (from Spyhop 0.85).
- This changelog.

## 2026-12-04 — narwc-pop, narwc-intermediate, narwc-line-transect 1.0 (need Spyhop 0.82)

- First version: the full NARWC lists (from the NARWC User's Guide v8), Effort entries with their leg codes, the NARWC
  rules and the NARWC export settings, for the POP, intermediate and line-transect formats.
