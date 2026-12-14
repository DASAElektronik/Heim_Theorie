"""Build the offline reading guide and GitHub figure from the same enclosures."""
import argparse
from html import escape
import json
from pathlib import Path
from string import Template
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "07_outputs"
PAGE = OUT / "Grundlagen.html"
FIGURE = OUT / "figures/auswahl_98a.svg"
INPUT = ROOT / "05_analysis/early_foundations.json"
TEMPLATE = ROOT / "scripts/foundations.html"
REPO = "https://github.com/DASAElektronik/Heim_Theorie/blob/normalization-review/"
REVIEW = "06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md"
SECTIONS = [
    ("ALPHA_AUDIT","Zwei Lösungen für α","Keines der drei gedruckten Paare erfüllt die notwendige Quadratsumme. Die fünf Druckprüfungen verwenden exakte Brüche."),
    ("BOOK_TRACE","Der Faktor Y₃","Ein anderer gemeinsamer Wert für Y₃ kann die Summe der beiden Quadrate nicht ändern."),
    ("CHARGE_DERIVATION","Ladung und Mittelwert","Aus dem angesetzten Energiemittel folgt 1/α′ ≈ 137,038030. Das ist die Näherung vor der Korrektur."),
    ("ENERGY_KINEMATICS","Energie und Wellenlänge","Bei v = 0,6 c ist pc dreimal so groß wie die relativistische kinetische Energie, wenn beide mit demselben Impuls rechnen."),
    ("AUTHOR_RATIONALE","Die gedruckte Matrix","Bei v = 0,6 c liefert der wörtlich gelesene Zweierblock für das Quadrat der Zeilenlänge 17/8. Orthogonalität würde 1 verlangen."),
    ("WAVE_CLOSURE","Die H-Kreiswelle","Auch die zweite Mode schließt sich auf dem Ring. Die Periodizität allein wählt die erste Mode nicht aus."),
    ("CYCLIC_FLOW_AND_FINDINGS","Fluss und Phase","Eine zyklische Rückkehr legt noch keine räumliche Wellenlänge fest. Die Zuordnung zur H-Welle bleibt eine Annahme."),
    ("CONFIGURATION_SELECTION","Die Schranke vor (98a)","Die beiden hier gezeigten Grenzen entstehen aus verschiedenen Zeilen derselben Buchseite. Die dazwischen gedruckte Ungleichung wechselt die Richtung."),
    ("EXPONENTIAL_CONTEXT","Stationäre Radien","Im skalaren Vergleichsmodell können zwei positive stationäre Radien auch bei einem asymptotisch wachsenden Profil vorkommen."),
    ("ETA22_CONTEXT","Was η₂₂ bedeutet","Die Definition liefert gerundet 0,84242385. Die Verwendung als Hilfsgröße und die Zulässigkeit eines Zustands sind getrennte Fragen."),
    ("DELTA_SELECTION","Das Paar (2, 2)","Die Δ⁺⁺-Zuordnung steht im selben Buch. Die detaillierte gedruckte Schranke schließt dieses Paar aus."),
    ("ETA22_ROLES","Drei Rollen von η₂₂","In B55 verschwindet sein Beitrag bei q = 0 und 2. In B47 und B59 wird dieselbe Größe anders verwendet."),
    ("PHI_U_BRIDGE","Die Selbstkopplung","Für k = 1, P = Q oder q = 1 verschwinden die Unterschiede der beiden geprüften Vorzeichen in U. Solche Fälle entscheiden die Lesart nicht."),
    ("GAMMA_QN","Anregung in einem Schritt","Die Ergänzungsseite 20a beschränkt die Forderung steigender Masse auf stufenweise Anregungen. Die Spinänderung bleibt offen."),
    ("UNDERSTANDING_BALANCE","Was offen bleibt","Die spätere Etappe 16 klärt unsere frühere Lesefrage zu ν. Der dort berechenbare Elektronenfall entscheidet die allgemeine Zustandswahl nicht."),
]


def text(x, y, label, size=17, fill="#ecf8fa", anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'fill="{fill}" {extra}>{escape(label)}</text>')


def point(x, y, common):
    if common:
        return f'<path d="M{x} {y-7}l7 7-7 7-7-7Z" fill="#ffce72"/>'
    return f'<circle cx="{x}" cy="{y}" r="4.3" fill="#66dbcc"/>'


def plot(rows, interactive=False):
    items = ['<g font-family="Segoe UI,Arial,sans-serif">']
    for k in (1, 2, 5, 10, 15, 17):
        y = 380-20*k
        items += [f'<path d="M47 {y}H620" stroke="#345069" stroke-dasharray="3 5"/>',
                  text(35,y+6,str(k),18,"#c0d3de","end")]
    items += [text(16,23,"k",20,"#c0d3de",extra='font-style="italic"'),
              text(617,398,"q",20,"#c0d3de",extra='font-style="italic"')]
    for row in rows:
        q = row["q"]
        x = 70+(q-1)*47
        attrs = f' data-q="{q}" class="column"' if interactive else ""
        items.append(f'<g{attrs}>')
        if q == 2 or interactive:
            opacity = 1 if q == 2 else 0
            items.append(f'<rect class="band" x="{x-20}" y="14" width="40" height="398" '
                         f'rx="9" fill="#284c66" opacity="{opacity}"/>')
        for k in range(1,18):
            y = 380-20*k
            if k <= row["max_D"]:
                items.append(point(x,y,k <= row["max_B"]))
            else:
                items.append(f'<circle cx="{x}" cy="{y}" r="1.7" fill="#49647b"/>')
        if q == 2:
            items.append(f'<circle cx="{x}" cy="340" r="8.5" stroke="#fff" fill="none" stroke-width="1.6"/>')
        items.append(text(x,398,str(q),18,"#e3eff5","middle"))
        if interactive:
            items.append(f'<rect x="{x-23}" y="10" width="46" height="402" fill="transparent"/>')
        items.append("</g>")
    return "".join(items)+"</g>"


def figure(rows):
    title = "Welche Zustände lässt die Formel zu?"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="462" viewBox="0 0 1120 462" '
             'role="img" aria-labelledby="name desc">',
             f'<title id="name">{title}</title>',
             '<desc id="desc">Spalten zeigen Ladungszahl q, Zeilen die Konfiguration k. '
             'Bei q gleich zwei lässt die gedruckte Grenze nur k gleich eins zu. '
             'Die vorausgehende Bedingung lässt k von eins bis acht zu.</desc>',
             '<rect width="1120" height="462" fill="#0c2237"/>',
             '<g font-family="Segoe UI,Arial,sans-serif">',
             text(44,59,"Band II   /   Seite 269   /   Auswahl vor (98a)",18,"#aac6d5"),
             text(42,121,"Welche Zustände",43,extra='font-family="Georgia,serif"'),
             text(42,171,"lässt die Formel zu?",43,extra='font-family="Georgia,serif"'),
             text(44,224,"q  Ladungszahl",19,"#c5dbe6"),
             text(222,224,"k  Konfiguration",19,"#c5dbe6"),
             point(51,277,True), text(72,284,"Beide Bedingungen",21),
             point(51,318,False), text(72,325,"Nur die erste Bedingung",21),
             '<circle cx="51" cy="369" r="8" stroke="#fff" fill="none" stroke-width="1.6"/>',
             text(72,376,"Δ⁺⁺ im Buch bei (2, 2)",21),
             text(44,424,"Gezeigt sind q = 1 bis 12 und k = 1 bis 17.",17,"#aac6d5"),
             '</g><g transform="translate(458 22)">',plot(rows),"</g></svg>"]
    return "".join(parts)+"\n"


def page(rows):
    logo = ET.parse(OUT / "figures/heim_logo.svg").getroot().find("{*}path").get("d")
    chapters = []
    for i, (slug,title,summary) in enumerate(SECTIONS,1):
        doc = f"06_docs/{slug}_2026-09-06.md"
        if not (ROOT / doc).is_file():
            raise ValueError(doc)
        chapters.append(f'<details><summary><span>{i:02}</span>{escape(title)}</summary>'
                        f'<p>{escape(summary)} <a href="{REPO+doc}">Bericht auf GitHub ↗</a></p></details>')
    tab = "".join(f'<tr><th scope="row">{r["q"]}</th><td>{r["max_B"]}</td><td>{r["max_D"]}</td></tr>'
                  for r in rows)
    rounding = json.loads(INPUT.read_text("utf-8"))["rounding"]
    return Template(TEMPLATE.read_text("utf-8")).substitute(
        logo=logo, plot=plot(rows,True), table=tab, link=REPO+REVIEW,
        rounding=json.dumps(rounding,separators=(",",":")), chapters="\n".join(chapters), data=json.dumps(rows,separators=(",",":")))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    rows = json.loads(INPUT.read_text("utf-8"))["selection"]
    for path, content in ((PAGE,page(rows)),(FIGURE,figure(rows))):
        if args.write:
            path.write_text(content,encoding="utf-8",newline="\n")
        elif path.read_text("utf-8") != content:
            raise SystemExit(f"Out of date: {path.name}")
        print("OK", path.name)
