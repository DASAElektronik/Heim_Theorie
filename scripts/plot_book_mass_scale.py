"""Etappe 57. Plot stored rounding intervals and the predeclared gamma-only diagnostic."""
import argparse
from decimal import Decimal as D
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "05_analysis/book_mass_scale_results.json"
TARGET = ROOT / "07_outputs/figures/buchskala_25.svg"
LABELS = ("η", "e₀", "e⁻", "μ⁻", "K⁰", "K⁺", "π⁰", "π±", "Λ", "Ω⁻", "p", "n",
          "Ξ⁰", "Ξ⁻", "Σ⁺", "Σ⁰", "Σ⁻", "o⁺", "o⁰", "o⁻", "o⁻⁻", "Δ⁺⁺", "Δ⁺", "Δ⁰", "Δ⁻")
INK, DARK, TEAL, RED = "#142f46", "#425d71", "#00766e", "#b63b1c"


def german(value):
    return str(value).replace(".", ",").replace("-", "−")


def render(data):
    profile = data["scale"]["profiles"]["gamma_only"]
    ref = D(profile["center_MeV"])
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="1280" viewBox="0 0 1120 1280" role="img" aria-labelledby="name desc">',
           '<title id="name">Eine Skala für 25 Massen?</title>',
           '<desc id="desc">Die Referenz mit dem DESY-Wert für Gamma trifft 22 Druckintervalle. '
           'Die Bereiche für Eta und das neutrale Elektron sind sogar voneinander getrennt.</desc>',
           '<rect width="1120" height="1280" fill="#ffffff"/>',
           '<g font-family="Segoe UI, DejaVu Sans, sans-serif">']

    def label(x, y, msg, size=17, fill=INK, bold=False, align="start"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" '
                   f'font-weight="{700 if bold else 400}" fill="{fill}">{escape(msg)}</text>')

    def line(x1, y1, x2, y2, color, width=1):
        svg.append(f'<line x1="{x1}" x2="{x2}" y1="{y1}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>')

    label(46, 45, "HEIM   /   BAND II     ·     TABELLE 372     /     ETAPPE 57", 15, TEAL, True)
    label(46, 96, "Eine Skala für 25 Massen?", 39, INK, True)
    label(46, 135, "Mit dem DESY-Wert für γ und den übrigen Buchwerten treffen 22 Zeilen ihre Druckrundung.", 20)
    label(46, 165, "Die Balken für η und e₀ liegen auseinander. Auch eine verschobene Linie kann nicht beide treffen.", 19)
    line(46, 194, 1074, 194, "#abc1ce")
    label(48, 228, "Zeile", 17, DARK, True)
    label(459, 228, "Erforderliche Skala S abzüglich Referenz in meV", 17, DARK, True, "middle")
    label(930, 228, "ΔE in eV", 17, DARK, True, "end")
    label(1074, 228, "Rundung", 17, DARK, True, "end")
    for j in range(25):
        if j % 2 == 0:
            svg.append(f'<rect x="44" y="{274+33*j}" width="1032" height="33" fill="#f3f7f9"/>')
    for j in range(-4, 5):
        x = 459+82*j
        label(x, 260, german(j/2 if j else 0), 16, DARK, j == 0, "middle")
        line(x, 270, x, 1100, INK if j == 0 else "#ccdce3", 2 if j == 0 else 1)
    for j, (name, row) in enumerate(zip(LABELS, data["rows"], strict=True)):
        y = 290+33*j
        low, high = map(D, row["S_outer"])
        left, right = (round(459+164*float((v-ref)*10**9), 3) for v in (low, high))
        miss = row["id"] in profile["central_misses"]
        color = RED if miss else TEAL
        label(51, y+6, name, 19, RED if miss else INK, True)
        line(left, y, right, y, color, 5)
        for x in (left, right):
            line(x, y-7, x, y+7, color, 2)
        if not miss:
            svg.append(f'<circle cx="459" cy="{y}" r="4" fill="white" stroke="{INK}" stroke-width="2"/>')
        diff = D(profile["calculated_minus_print_eV"][row["id"]])
        tol = D(5).scaleb(D(row["printed_MeV"]).as_tuple().exponent+5)
        label(930, y+6, german(f"{diff:+.4f}" if tol < 1 else f"{diff:+.2f}"), 17, color, miss, "end")
        label(1074, y+6, "±"+german(f"{tol:f}"), 17, DARK, False, "end")
    line(46, 1112, 1074, 1112, "#abc1ce")
    label(46, 1146, "Referenz", 17, INK, True)
    label(154, 1146, f"S = {german(format(ref*10**6, '.9f'))} eV   ·   γ = 6,6732 × 10⁻¹¹ SI   ·   c = 299 792 458 m/s", 17)
    label(46, 1178, "Balken zeigen die für jede Zeile zulässige Skala einschließlich Druckrundung der Kopplungen.", 17, DARK)
    label(46, 1206, "ΔE ist Rechenwert minus Buchwert bei festem S und mittleren Kopplungen. Rot markiert die drei Abstände", 17, DARK)
    label(46, 1232, "außerhalb der Rundung. Das sind Vergleiche mit Heims Tabelle und keine Messfehler.", 17, DARK)
    label(46, 1261, "Eigene Rechnung nach B. Heim (1996), S. 343–344 und 371–372. Stand 14.12.2026.", 15, DARK)
    svg.extend(["</g>", "</svg>"])
    return "\n".join(svg)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    svg = render(json.loads(SOURCE.read_text(encoding="utf-8")))
    if args.check:
        if TARGET.read_text(encoding="utf-8") != svg:
            raise SystemExit("Figure differs")
        print("OK: 25-row scale figure")
    else:
        TARGET.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
