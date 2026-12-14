"""Generate the public chart and an offline guide from the cross-stage checks."""
import argparse
from html import escape
import json
from pathlib import Path
import re
from string import Template
from xml.etree import ElementTree as ET

if __package__:
    from . import build_foundations as early
else:
    import build_foundations as early

ROOT = Path(__file__).resolve().parents[1]
REPORT = "06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md"
OUT = ROOT / "07_outputs"
PAGE = OUT / "Pruefstand.html"
PLATE = OUT / "figures/mesonen_22.svg"
FAMILIES = {"KAPPA_0":"K⁰", "pi_0":"π⁰", "pi_+-":"π±"}
INK, SEA, GOLD, MUTED = "#0c2237", "#66dbcc", "#ffce72", "#b4cdda"


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def chapters():
    entries = [(i,title,note,slug+"_2026-09-06.md")
               for i,(slug,title,note) in enumerate(early.SECTIONS,1)]
    for num, title, doc, note in re.findall(
            r"^\| (\d+) \| \[([^\]]+)\]\(([^)]+)\) \| (.+) \|$",read(REPORT),re.M):
        entries.append((int(num),title,note,doc))
    if [r[0] for r in entries] != list(range(1,81)):
        raise ValueError("Missing or repeated stage")
    blocks = []
    for num,title,note,doc in entries:
        if not (ROOT/"06_docs"/doc).is_file():
            raise ValueError(doc)
        blocks.append(f'<details data-stage="{num}"><summary><span>{num:02}</span>{escape(title)}</summary>'
                      f'<p>{escape(note)} <a href="{early.REPO}06_docs/{doc}">Bericht auf GitHub ↗</a></p></details>')
    return "\n".join(blocks)


def status(r):
    return "miss" if not r["hit"]["previous"] else "partial" if r["failed"] else "pass"


def shape(x,y,key):
    if key == "pass":
        return f'<circle cx="{x}" cy="{y}" r="11" fill="{SEA}"/>'
    if key == "partial":
        return f'<path d="M{x},{y-13}l13,13 -13,13 -13,-13Z" fill="{GOLD}"/>'
    return f'<path d="M{x-7},{y-7}l14,14m0,-14l-14,14" fill="none" stroke="#90aabe" stroke-width="3"/>'


def figure(runs):
    def text(x,y,label,size=19,fill=MUTED,anchor="start",font="Segoe UI, Arial, sans-serif"):
        return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
                f'text-anchor="{anchor}" fill="{fill}">{escape(str(label))}</text>')
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="434" viewBox="0 0 1180 434" role="img">',
             '<title>22 Mesonen bei gleicher Energieskala</title>',
             '<desc>Jede Spalte steht für dieselbe Tabellenzeile in zwei Rechenwegen. '
             'Mit Strukturprüfung bleiben 14 und 5 Treffer.</desc>',
             f'<rect width="1180" height="434" fill="{INK}"/>',
             text(43,46,"HEIMS THEORIE   /   TABELLE IV   ·   22 MESONEN",17,SEA),
             text(42,104,"Was bleibt nach der Strukturprüfung?",46,"#ffffff","start","Georgia, serif"),
             text(42,192,"Ordnung N",18), text(1090,192,"mit (9)",18,MUTED,"middle")]
    pos = []
    for family, start, step in zip(FAMILIES,[236,414,746],[41,35,35],strict=True):
        group = [r for r in runs[0] if r["family"] == family]
        end = start+(len(group)-1)*step
        parts += [text((start+end)/2,150,FAMILIES[family],21,"white","middle"),
                  f'<path stroke="#426178" d="M{start-15},161H{end+15}"/>']
        for j,r in enumerate(group):
            x = start+step*j
            pos.append((x,family,r["N"]))
            parts.append(text(x,192,r["N"],16,MUTED,"middle"))
    for j,run in enumerate(runs):
        y = 233+63*j
        parts.append(text(42,y+7,["Rekonstruiert","Vorwärts"][j],22,"white"))
        for r,(x,family,n) in zip(run,pos,strict=True):
            if (r["family"],r["N"]) != (family,n):
                raise ValueError("Column mismatch")
            parts.append(shape(x,y,status(r)))
        total = sum(status(r) == "pass" for r in run)
        parts.append(text(1090,y+9,f"{total} / 22",25,SEA,"middle"))
    parts += ['<path d="M42 339H1138" stroke="#426178"/>',
              shape(56,381,"pass"),text(78,388,"Masse, Bandbreite und (9)",19,"white"),
              shape(429,381,"partial"),text(453,388,"Nur Masse und Bandbreite",19,"white"),
              shape(807,381,"miss"),text(830,388,"Vergleichsfenster verfehlt",19,"white"),"</svg>"]
    return "".join(parts)+"\n"


def outputs():
    data = json.loads(read("05_analysis/cross_stage.json"))
    runs = [r["rows"] for r in data["comparison"]["cases"][:2]]
    chart = figure(runs)
    logo = ET.parse(OUT/"figures/heim_logo.svg").getroot().find("{*}path").get("d")
    for run in runs:
        for r in run:
            r["status"] = status(r)
            r["family"] = FAMILIES[r["family"]]
    # Keep the independent exhaustive result distinct from the chosen tuple.
    matches = data["comparison"]["exhaustive"]
    for row,t in zip(runs[0], matches, strict=True):
        if (row["family"],row["N"]) != (FAMILIES[t["family"]],t["N"]):
            raise ValueError("Incorrect association for exhaustive test")
        row["matches"] = t["matches"]
    payload = dict(runs=runs, masses=data["masses"]["rows"], records=data["lineage"]["records"])
    page = Template(read("scripts/review.html")).substitute(
        logo=logo, chapters=chapters(), url=early.REPO+REPORT,
        data=json.dumps(payload,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c"))
    return [(PAGE,page),(PLATE,chart)]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    for path, content in outputs():
        if args.write:
            path.write_text(content, encoding="utf-8", newline="\n")
        elif content != path.read_text(encoding="utf-8"):
            raise SystemExit(f"Out of date: {path.name}")
        print("OK",path.name)
