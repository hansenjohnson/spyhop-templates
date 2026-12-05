"""Build the NARWC templates (narwc-pop, narwc-intermediate, narwc-line-transect) with Spyhop itself.

    python3 build/build_templates.py <Spyhop source folder> [<out folder>]

<out folder> defaults to this repository's top folder. Each template is written unzipped as <out>/<name>/ (Spyhop can
use one by web address, e.g. https://github.com/<owner>/spyhop-templates/tree/main/narwc-pop) and zipped as
<out>/zips/<name>.spyhop-template.zip. The lists come from build/lists/ (the full NARWC lists, from the NARWC User's
Guide v8; see build/lists/README.md). Change a template by changing this script or the lists, then rebuild and
compare (git diff), so the three stay in step.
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

VERSION = "1.0"
MIN_SPYHOP = "0.82.0"
NOTES = "First version."
_END = (" The full NARWC lists, Effort entries with their leg codes, {extra}the NARWC rules and the NARWC export settings "
        "(Tools → NARWC).")
FORMATS = {
    "pop": ("narwc-pop", "For data submitted to the NARWC Sightings and Effort database in its POP (platforms of "
            "opportunity) format: opportunistic and directed surveys from ships or aircraft, on or off watch." + _END.format(extra="")),
    "intermediate": ("narwc-intermediate", "For data submitted to the NARWC Sightings and Effort database in its "
                     "intermediate format: planned survey lines with break-offs to circle, without right-angle distances."
                     + _END.format(extra="Transect, Area and Stratum, ")),
    "line-transect": ("narwc-line-transect", "For data submitted to the NARWC Sightings and Effort database in its "
                      "line-transect format: density-grade surveys along planned lines with dedicated observers."
                      + _END.format(extra="Transect, Area and Stratum, ")),
}
COLORS = {"Start": "#7a7a7a", "ON": "#00a000", "TRANSECT": "#1f6fd1", "CROSS-LEG": "#3aa0a0", "DIRECTED": "#d97a00",
          "PHOTO-ID": "#9b30d9", "FOLLOW": "#c0306a", "OFF": "#7a7a7a", "End": "#7a7a7a", "Other": "#a0a0a0", "ERROR": "#d00000"}
# the Effort list's Code is NARWC's line-transect LEGTYPE (the export works out POP's from it)
LEG_CODE = {"off watch": "0", "transit": "1", "survey line": "2", "cross-leg": "3", "circling": "4"}
SST = {"key": "SST", "label": "SST", "type": "float", "fill": {"instrument": "water_temp"}, "unit": "°C",
       "hidden_by_default": True,
       "help": "Sea surface temperature from the ship's sensor when the sighting was added (blank without one)."}


def rows(name):
    with open(LISTS / f"{name}.csv", newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def lists():
    out = {"species": [{"name": r["label"], "code": r["code"], "definition": r["definition"], "group": r["group"],
                        "scientific_name": r["scientific_name"], "shown": r["shown"] or "yes", "color": ""}
                       for r in rows("species")],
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
    ]


def build(fmt: str) -> Path:
    name, what = FORMATS[fmt]
    root = Path(tempfile.mkdtemp())
    cfg = Config(root)
    for n, rs in lists().items():
        cfg.save_list(n, rs)
    items = []
    for tab in ("sightings", "effort"):
        it = T.builtin_default(tab)
        if tab == "effort" and fmt != "pop":            # LEGNO, BLOCK and STRATUM come from these
            for c in it["columns"]:
                if c["key"] in ("Transect", "Area", "Stratum"):
                    c.pop("off", None)
        if tab == "sightings":
            it["columns"].append(dict(SST))
        items.append(it)
    cfg.save_tables(items + [x for x in (cfg.tables or []) if not x.get("builtin")])
    cfg.save_rules(rules())
    cfg.save_settings({"narwc_export": {"format": fmt}, "event_log": "hide", "audio": False})
    p = templates.save_template(cfg, name, "Spyhop", f"{name} {VERSION}", NOTES,
                                ident={"name": name, "version": VERSION, "description": what}, min_spyhop=MIN_SPYHOP)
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


if __name__ == "__main__":
    for f in FORMATS:
        print("built", build(f))
