"""Build the NARWC template (narwc) with Spyhop itself.

    python3 build/build_templates.py <Spyhop source folder> [<out folder>]

<out folder> defaults to this repository's top folder. The template is written unzipped as <out>/narwc/ (Spyhop can
use it by web address, https://github.com/hansenjohnson/spyhop-templates/tree/main/narwc) and zipped as
<out>/zips/narwc.spyhop-template.zip; <out>/index.json lists it for Spyhop's Survey → Templates → Official
templates. The lists come from build/lists/ (the full NARWC lists, from the NARWC User's Guide v8; see
build/lists/README.md). Change the template by changing this script or the lists, then rebuild and compare (git diff).
Up to 1.1 there were three templates, one per NARWC format; from 2.0 (Spyhop 0.88) the format is chosen at export.
"""
import csv
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else HERE.parent
LISTS = HERE / "lists"
sys.path.insert(0, str(SRC))
from spyhop import tables as T, templates  # noqa: E402
from spyhop.config import Config  # noqa: E402

VERSION = "3.0"
MIN_SPYHOP = "0.95.0"
NAME = "narwc"
NOTES = ("For Spyhop 0.95: only the data and the protocol (lists, tables, rules, shortcuts, data settings, combining resights, "
         "the export settings); no settings of a computer's (the Log tab, audio, the distance unit guess are each computer's now). "
         "2.3: the Events table's rows are No 1, 2, 3…, shown as event_1 outside it. "
         "2.2: Effort rows numbered EffNo (no effort segment). "
         "2.1: the resight combining rules, the Crew list, Shown for events, crew and reticles, PlatformLat/PlatformLon.")
DESCRIPTION = ("For data submitted to the NARWC Sightings and Effort database, in any of its three formats: POP (platforms "
               "of opportunity), intermediate (survey lines with break-offs) or line-transect (density-grade surveys with "
               "distances). Tools → NARWC suggests the format from the survey's data (survey lines, and bearings and "
               "distances on them) when you export. The full NARWC lists, Effort entries with their leg codes, Transect, "
               "Area and Stratum, the NARWC rules and the NARWC export settings.")
COLORS = {"Start": "gray", "ON": "green", "TRANSECT": "royalblue", "CROSS-LEG": "lightseagreen", "DIRECTED": "darkorange",
          "PHOTO-ID": "darkorchid", "FOLLOW": "mediumvioletred", "OFF": "gray", "End": "gray", "Other": "darkgray", "ERROR": "red"}
# species marker colors: Spyhop's own for the species its default list has (by code), else these in turn (repeating)
SPECIES_PALETTE = ["crimson", "royalblue", "darkorange", "seagreen", "darkviolet", "goldenrod", "deepskyblue", "sienna",
                   "deeppink", "olivedrab", "teal", "slateblue", "tomato", "darkcyan", "orchid", "peru", "steelblue", "firebrick"]
# the Effort list's Code is NARWC's line-transect LEGTYPE (the export works out POP's from it)
LEG_CODE = {"off watch": "0", "transit": "1", "survey line": "2", "cross-leg": "3", "circling": "4"}
SST = {"key": "SST", "label": "SST", "type": "float", "fill": {"instrument": "water_temp"}, "unit": "°C",
       "hidden_by_default": True,
       "help": "Sea surface temperature from the ship's sensor when the sighting was added (blank without one)."}


def rows(name):
    with open(LISTS / f"{name}.csv", newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def species_colors(rs):
    from spyhop.config import DEFAULT_LISTS
    hdr, default = DEFAULT_LISTS["species"]
    own = {d["code"]: d["color"] for d in (dict(zip(hdr, r)) for r in default) if d["code"] and d["color"]}
    out, k = [], 0
    for r in rs:
        if r["code"] in own:
            out.append(own[r["code"]])
        else:
            out.append(SPECIES_PALETTE[k % len(SPECIES_PALETTE)])
            k += 1
    return out


def lists():
    sp = rows("species")
    out = {"species": [{"name": r["label"], "code": r["code"], "definition": r["definition"], "group": r["group"],
                        "scientific_name": r["scientific_name"], "shown": r["shown"] or "yes", "color": c}
                       for r, c in zip(sp, species_colors(sp))],
           "behaviors": [{"name": r["label"], "code": r["code"], "definition": r["definition"],
                          "group": r["applies_to"] or "Any animal", "shown": "yes"} for r in rows("behaviors")]}
    for n in ("count_precision", "id_reliability", "photos", "cloud", "weather", "glare"):
        out[n] = [{"name": r["label"], "code": r["code"], "definition": r["definition"]} for r in rows(n)]
    for r in out["count_precision"]:          # "unknown" alone is heard as "unid" by speech to text
        if r["name"] == "Unknown":
            r["name"] = "Number unknown"
    # no Cine (nobody shoots film any more); Stills → Photos
    out["photos"] = [r for r in out["photos"] if r["code"] != "3"]
    for r in out["photos"]:
        if r["name"] == "Stills":
            r["name"], r["definition"] = "Photos", "Still photos (digital or film)."
        elif r["code"] == "5":
            r["name"], r["definition"] = "Photos and video", "Both photos and video."
    # any ID reliability may be recorded for vessels, gear and debris: the export writes 9 for them
    for r in out["id_reliability"]:
        if r["code"] == "9":
            r["definition"] = ("Not recorded. (The NARWC export writes this code for vessels, gear, debris and human "
                               "activity whatever is recorded.)")
    for n in ("sea_state", "visibility"):
        out[n] = [{"name": r["label"], "code": r["code"], "value": r["value"], "definition": r["definition"]} for r in rows(n)]
    out["effort"] = [{"name": r["label"], "status": "off" if r["narwc_leg"] == "off watch" else "on",
                      "code": LEG_CODE[r["narwc_leg"]], "definition": r["definition"], "color": COLORS.get(r["label"], "")}
                     for r in rows("effort")]
    return out          # (animal_heading.csv is kept for reference: AnHead is a bearing, coded at export)


def rules():
    on = ["ON", "TRANSECT", "CROSS-LEG", "DIRECTED", "PHOTO-ID", "FOLLOW"]
    r = lambda level, tab, if_, then, msg: {"on": "yes", "table": tab, "level": level, "if": if_, "then": then,  # noqa: E731
                                           "message": "NARWC: " + msg, "resights": "include"}
    return [
        r("error", "sightings", "Calves >= 0 AND Count is not blank", "Count >= [Calves]",
          "more calves than animals: Num must be at least Calves."),
        r("info", "sightings", "Calves > 0 AND Count = [Calves]", "Count > [Calves]",
          "Num equals Calves, so only calves were seen (a calf on its own): say so in the notes."),
        r("warning", "sightings", "Count is blank", "NumConf is Number unknown",
          "with no count, the precision (Prec) should be Number unknown."),
        r("error", "effort", f"Effort is one of {' | '.join(on)}",
          "SeaState is not blank AND Visibility is not blank AND Cloud is not blank",
          "on watch, the sea state, visibility and cloud cover are required."),
        r("error", "sightings", "Species contains Unidentified", "IDrel is Definite",
          "an unidentified species takes ID reliability Definite (sure it couldn't be identified further)."),
        r("error", "sightings", "Calves > 0 AND Count > [Calves]", "Behaviors includes Mother and calf",
          "a sighting with calves and adults needs the behavior Mother and calf."),
        r("error", "sightings", "Behaviors includes Mother and calf", "Calves > 0",
          "Mother and calf needs the number of calves (Calves)."),
        r("warning", "sightings", "Behaviors includes Travelling", "AnHead is not blank",
          "travelling animals should have their heading (AnHead)."),
        # line-transect: the declination angles and right-angle distance are worked out afterwards from the sighting's
        # position (SigLat/SigLon, from Bearing and Dist) and the altitude, so on a survey line those are what's needed.
        # 2.0: a note (the export suggests intermediate when some are missing)
        r("info", "sightings", "@effort is TRANSECT", "Bearing is not blank AND Distance is not blank",
          "on a survey line, a sighting needs its bearing and distance for the line-transect format (its position, "
          "angles and right-angle distance are worked out from them); without them the export suggests intermediate."),
    ]


def build() -> Path:
    name = NAME
    root = Path(tempfile.mkdtemp())
    cfg = Config(root)
    for n, rs in lists().items():
        cfg.save_list(n, rs)
    items = []
    for tab in ("sightings", "effort"):
        it = T.builtin_default(tab)
        if tab == "effort":            # LEGNO, BLOCK and STRATUM come from these (intermediate, line-transect)
            for c in it["columns"]:
                if c["key"] in ("Transect", "Area", "Stratum"):
                    c.pop("off", None)
        if tab == "sightings":
            it["columns"].append(dict(SST))
        items.append(it)
    cfg.save_tables(items + [x for x in (cfg.tables or []) if not x.get("builtin")])
    cfg.save_rules(rules())
    from spyhop.combine import DEFAULT as COMBINE
    # 3.0: only the template's settings (Spyhop 0.95: the Log tab, audio and the unit guess are each computer's)
    cfg.save_settings({"narwc_export": {"format": "auto"}, "resight_combine": dict(COMBINE)})
    p = templates.save_template(cfg, name, "Spyhop", f"{name} {VERSION}", NOTES,
                                ident={"name": name, "version": VERSION, "description": DESCRIPTION}, min_spyhop=MIN_SPYHOP)
    zips = OUT / "zips"
    zips.mkdir(parents=True, exist_ok=True)
    shutil.copy(p, zips / f"{name}.spyhop-template.zip")
    dest = OUT / name
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    with zipfile.ZipFile(p) as z:
        for m in z.namelist():
            if not m.endswith("/"):
                (dest / Path(m).name).write_bytes(z.read(m))
    shutil.rmtree(root, ignore_errors=True)
    return dest


def write_index():
    """index.json: the official templates, for Spyhop's Survey → Templates → Official templates (read from GitHub)."""
    import json
    items = [{"name": NAME, "version": VERSION, "description": DESCRIPTION, "min_spyhop": MIN_SPYHOP,
              "file": f"zips/{NAME}.spyhop-template.zip", "folder": f"{NAME}/"}]
    (OUT / "index.json").write_text(json.dumps({"format": 1, "templates": items}, indent=2, ensure_ascii=False) + "\n",
                                    encoding="utf-8")


if __name__ == "__main__":
    for old in ("narwc-pop", "narwc-intermediate", "narwc-line-transect"):     # 1.1's three templates
        shutil.rmtree(OUT / old, ignore_errors=True)
        (OUT / "zips" / f"{old}.spyhop-template.zip").unlink(missing_ok=True)
    print("built", build())
    write_index()
    print("wrote", OUT / "index.json")
