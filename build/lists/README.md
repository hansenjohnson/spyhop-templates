# NARWC-coded dropdown lists: Phase 0 draft for review

Checked against the **NARWC User's Guide v8** (October 2023), code by code. Labels and definitions are in Spyhop's own words. Tables store labels, and the codes are swapped in at export.

| File | Entries | Columns |
|---|---|---|
| species.csv | 311 (70 shown) | label, code, definition, group, scientific_name, aphia_id, shown |
| behaviors.csv | 86 | label, code, definition, applies_to |
| count_precision.csv (CONFIDNC) | 12 | label, code, definition |
| id_reliability.csv (IDREL) | 4 | label, code, definition |
| photos.csv (PHOTOS) | 5 | label, code, definition |
| sea_state.csv (BEAUFORT) | 15 | label, code, definition, value |
| cloud.csv (CLOUD) | 6 | label, code, definition |
| weather.csv (WX) | 12 | label, code, definition |
| glare.csv (GLAREL/GLARER) | 4 | label, code, definition |
| visibility.csv (VISIBLTY) | 13 | label, code, definition, value (nm) |
| animal_heading.csv (ANHEAD) | 21 | label, code, definition, applies_to |
| effort.csv | 11 | label, definition, narwc_leg |

Left out: codes in italics in the guide (do not use), the obsolete CETAP codes, BEHAV codes marked unavailable (27, 29, 46, 47, 48 and 66), UNSU (its meaning isn't given), and Rice's whale (no code yet). AphiaIDs are blank because WoRMS couldn't be reached from here.

These lists need checking with URI before each season, because codes are added between guide versions.
