# spyhop-templates

Templates for [Spyhop](https://github.com/hansenjohnson/spyhop). Each folder is a template that Spyhop can use straight from its web address; `zips/` has the same templates as files, for computers without internet, and `index.json` lists them for Spyhop's **Template → Current → Official templates**.

| Folder | Template | What it's for |
|---|---|---|
| `narwc/` | narwc 3.0 | NARWC Sightings and Effort database, all three formats (POP, intermediate, line-transect) |

## Collecting data for NARWC

The `narwc` template sets Spyhop up to collect data for the **North Atlantic Right Whale Consortium (NARWC) Sightings and Effort database**, hosted by the New England Aquarium (NEAq). They follow the **NARWC User's Guide v8** (October 2023).

### 1. The formats

The database takes three formats. One template covers all three: the format is chosen when you export, and Tools → NARWC suggests one from the survey's data (POP when no Effort entry is on a survey line; line-transect when every sighting on a survey line has its bearing and distance; otherwise intermediate). The report says which format was used and why.

- **POP:** opportunistic and directed surveys, from ships or aircraft. The simplest: observers are on or off watch, with no planned lines. **The database currently accepts shipboard POP files**, so this is the one to use from a ship.
- **Intermediate:** planned survey lines with break-offs to circle on sightings, but no right-angle distances. Suits aerial teams.
- **Line-transect:** density-grade surveys along planned lines with dedicated observers. On-effort sightings need declination angles (or a strip). Spyhop works out a sighting's position from its bearing and distance, and the angles and right-angle distance can be worked out from that and the altitude, so the template has a rule that a sighting on a survey line has its bearing and distance. If your team records the angles themselves, add a Sightings column for them and map it in Tools → NARWC → Field mapping.

Any format can be used from any platform, but **ask the database's data manager before sending a format or platform other than shipboard POP**.

### 2. Use the template

In Spyhop, **Template → Current → Official templates** lists the templates in this repository: press **Check** beside narwc. (Or, under **A template from the web**, paste a folder's address, e.g.

    https://github.com/hansenjohnson/spyhop-templates/tree/main/narwc

and press **Check**; or put the file from `zips/` in the templates folder and press **Select** on it.) Spyhop shows what would change before you decide. The template brings:

- **Dropdowns with the full NARWC lists:** species (grouped; the less common ones hidden but found by typing their name or code; each with a marker color, repeating through the long list), behaviors, count precision, ID reliability, photos, sea state, visibility (with values in nautical miles), cloud, weather and glare. The tables store the labels; the NARWC codes go in at export.
- **Effort entries with their leg codes** (the Effort list's Code): Start, OFF, End and ERROR are 0 (off watch); ON and DIRECTED 1 (transit); TRANSECT 2 (survey line); CROSS-LEG 3 (cross-leg); PHOTO-ID and FOLLOW 4 (circling). The watch codes in the file (LEGTYPE and LEGSTAGE) come from these.
- **Columns:** Cloud, Weather, the animal heading (AnHead, a bearing, with its reference in AnHRef; the export turns it into a compass point) and **Transect**, **Area** and **Stratum** on Effort, which may be left blank (used by the intermediate and line-transect formats as LEGNO, BLOCK and STRATUM, from the Effort row in force; Area is the survey block, Stratum a part of it surveyed with its own design). Sightings also has a hidden **SST** column, an instrument reading of the water temperature: with the ship's sensor on the NMEA inputs it's filled in as each sighting is added, and exported as SURFTEMP. Show it with the table's Columns… button. If your ship's SST isn't on the network, change the column to a Number column in Template → Tables and type it. To record SST on Effort rows too, add an instrument reading column (water temperature) to Effort in Template → Tables.
- **NARWC rules** (Template → Rules), checked by Error check, for the NARWC data checks: no more calves than the count, and a note when the count is all calves (only calves were seen: say so in the notes); Number unknown when there's no count; sea state, visibility and cloud on watch; an unidentified species takes ID reliability Definite; a sighting with calves and adults needs the behavior Mother and calf, and Mother and calf needs the number of calves; travelling animals should have an animal heading (a warning); and a note when a sighting on a survey line has no bearing or distance (line-transect needs them). The check that every entry chosen has a code is Spyhop's own (Entries without a code), for any list with codes. Vessels, gear, debris and human activities may have any ID reliability: the export writes NARWC's 9 for them.
- **Photos:** None, Photos, Video, or Photos and video (no Cine).
- **Cues:** Blow, Body, Sub, Splash, Breach and Other.
- **The NARWC export settings** (Template → Exports): the format (suggested by the data, unless you choose one) and the field mapping (which Spyhop column each NARWC field comes from). They make **Tools → NARWC** appear.
- No settings: since Spyhop 0.95 a template holds only the data and the protocol, so each computer keeps its own settings (units, clock, the Log tab, audio recording, reminders…). Many NARWC teams hide the Log tab (Settings → General → Tables) and switch audio recording off (Settings → Audio) if they don't use them.

### 3. Set up the survey

In **Settings → General → Altitude and reticles**: the **Default observer altitude** (it fills in each new sighting's and Effort row's Alt), and **New rows' Alt from**: the default, or (on an aircraft) the GPS altitude from the NMEA inputs.

In **Template → Data collection** (fixed while a survey is open):

- **Altitude unit:** feet or meters, the unit Alt and the default observer altitude are recorded in. An aircraft's ALT is exported in it, and the cover sheet's Altitude is circled to match.

In **Template → Exports** (can change at any time):

- **Survey monitored for all species shown in the species dropdown:** tick it when the observers watched for, and recorded, every species shown in the list. For an aerial survey, an unticked survey is exported as restricted (LEGTYPE 9 rather than 7).

### 4. Adapt it safely

You can change the template: rename labels, hide species, add columns or entries. Spyhop doesn't check the template itself (no warnings when you save it or start a survey); the export deals with it. **Tools → NARWC → Error check** (and Export) lists anything the file would miss: a value whose entry has no NARWC code, or a field whose column is switched off or removed. Behaviors with no code (your team's own) are simply left out of the file and listed in the report.

Renaming a label is always safe (the export uses the code). Removing a column the export needs, or renaming its key, isn't: map the field to another column in Template → Exports → field mapping, or put the column back. Once changed, the template shows as **modified** in Template → Current and in the export report. The lists and tables can't change while a survey is open; the rules, the combining rules and the export settings can.

### 5. Practice first

Before the season, run a **practice survey**: turn on the simulator (Settings → Inputs), start a survey, go on watch, change conditions, record a few sightings and a resight, go off watch and end the survey. Then open **Tools → NARWC**, press **Error check** and **Export**, and look at the CSV and the report. It's the end-to-end test of the template as you've adapted it.

### 6. During the survey

- Record watch changes and condition changes as Effort rows; each one is a record in the NARWC file. Go off watch with OFF.
- On a survey line (intermediate, line-transect): TRANSECT begins it, PHOTO-ID or FOLLOW breaks off to circle, TRANSECT again resumes, and anything else ends it.
- Record a resight of the same animals with **Add resight**: the export makes one record of a sighting and its resights.
- **Error check** runs the NARWC rules, Spyhop's own checks (including Entries without a code: a one-choice entry whose list gives it no code, such as Species Other), and a **NARWC** group with the checks of turning the data into the format (the aircraft altitude, headings, sightings at a watch change, more than 15 behaviors) while Tools → NARWC is shown.

### 7. Export

**Tools → NARWC** exports the open survey. Check the **Format**: it shows the one the data suggest, and why; choose another if your team agreed one with the data manager. Press **Error check** (each problem has **Show** to go to its row), then **Export** and choose where to save the zip (a copy is also kept in the survey's exports folder). It has:

- `<survey>_narwc_<format>.csv`: the NARWC file, with the guide's variable names in its order, then NOTES (each row's own notes). Track fixes every 30 s (the first in each 30-second block of the clock), every Effort row and every sighting; times UTC, positions in decimal degrees, headings true. SURFTEMP is only on records with their own water-temperature reading, never carried forward.
- `narwc_report.html` and `.txt`: the format and why it was used, the Spyhop version and template, what was converted, values with no code, how each resight group was combined, the check's findings, and the details the cover sheet asks for.

**Resights:** a sighting and its resights are one record. Which row each value comes from is set once for the template, in **Template → Resights → Combining resights**: by default the species with the most reliable ID (the latest on a tie), the most precise count and its precision (the largest count on a tie), with that count's time and position, the most calves, all the behaviors and the highest photos code; the record's NOTES say "[Combined with N resights.]" followed by the resights' notes. The same tab lists what the rules give for each sighting with resights. Behaviors with no NARWC code (your team's own) are left out of the file and listed in the report.

The same export from a terminal: `python -m spyhop.narwc <survey folder> [--format pop|intermediate|line-transect] [--check]` (without `--format`, the format the data suggest).

### 8. Submit

Fill in the Consortium's **data submission cover sheet** yourselves: the export's report lists the details it asks for, with the summary of the day from Survey → Current → Survey notes (write it there before exporting); add the codes the database has given your team (platform, data source and ID source) and the post-processing notes from the report. Send it with the CSV file to the data manager of the NARWC Sightings and Effort database at the New England Aquarium (see the Consortium's website for the current contact).

### About the lists

Checked code by code against the NARWC User's Guide v8. Left out: codes printed in italics in the guide (do not use), obsolete CETAP codes, behavior codes marked unavailable (27, 29, 46–48, 66), UNSU (its meaning isn't given) and Rice's whale (no code yet). Labels and definitions are in Spyhop's own words. Count precision's "unknown" is **Number unknown** (speech to text reads "unknown" as "unid"). The animal heading is recorded as a bearing, so the guide's Circling, Various and vessel-only heading codes aren't used. Codes are added between guide versions, so the lists should be checked with NEAq before each season.

## Versions

narwc is at **3.0** (it needs Spyhop 0.95). Up to 1.1 there were three templates, narwc-pop, narwc-intermediate and narwc-line-transect, one per format. What changed in each version is in [CHANGELOG.md](CHANGELOG.md).

## How the template is made

With `build/build_templates.py` and the lists in `build/lists/` (see `build/README.md`). Change those and rebuild, rather than editing the template folder by hand.
