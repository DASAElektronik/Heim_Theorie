# <img src="07_outputs/figures/heim_logo.svg" width="36" align="center" alt=""> Heims Theorie

Wir rekonstruieren Burkhard Heims Massenformel aus Büchern, Typoskripten
und historischen Rechenunterlagen. **Die Untersuchung läuft.** Uns
interessiert besonders, welche Teilchenmassen sich aus den Formeln
berechnen lassen, bevor man die Tabellenwerte kennt.

[Berichte nach Themen](06_docs/README.md) · [Quellen](01_sources/source_register.md) ·
[Ergebnisse nachrechnen](scripts/README.md) · [Offene Fragen](00_admin/QUESTIONS.md)

## Welche Zustände lässt die Formel zu?

[![Das Δ⁺⁺ bei q = 2 und k = 2 erfüllt nur die erste der beiden Bedingungen in Band II.](07_outputs/figures/auswahl_98a.svg)](06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md)

Der weiße Ring markiert das Δ⁺⁺. Band II führt es in der Teilchenliste,
doch die dort gedruckte Schranke schließt genau diese Kombination aus.
Schon zwei Zeilen auf Seite 269 führen zu unterschiedlichen Ergebnissen.

**[Die ersten 15 Etappen nachprüfen](06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md)** ·
[Interaktive Ansicht herunterladen](https://raw.githubusercontent.com/DASAElektronik/Heim_Theorie/normalization-review/07_outputs/Grundlagen.html)

In der [Ansicht](07_outputs/Grundlagen.html) lassen sich die Ladungszahl und die
Rundung der Zwischenwerte ändern. Die Datei lokal im Browser öffnen.
Bei einer nachträglich gewählten Rundungsfolge stimmen 16 von 17
teils voneinander abhängigen Werten mit dem Typoskript überein.
Der Gegenfall ist direkt in der Tabelle zu sehen.

## Wo die Rechnung heute steht

**Wie viel erklärt die Energieskala?** Mit den aus der Tabelle rekonstruierten
Besetzungen treffen 21 von 22 Mesonen Masse und Bandbreite. Wenn die Formel
bei vorgegebener Ordnung die Besetzungen selbst wählt, sind es sechs.
Beide Rechnungen verwenden dieselbe aus elf Δ-Zeilen ermittelte Skala.
Verglichen werden Heims theoretische Tabellenwerte.
[Rechnung, Auswahl und Grenzen](06_docs/RESONANCE_SCALE_2026-12-14.md)

**Was hat der Rückblick auf die ersten Daten ergeben?** Die erste
Vergleichstabelle enthielt uneinheitliche Vorzeichen. Wir haben alle
13 Zeilen neu berechnet und die späteren Verwendungen geprüft.
16 Zahlen aus dem englischen Anhang finden sich stellengetreu in
Tabelle II des Typoskripts J0033 wieder.
[Grundlagenprüfung vom 14. Dezember 2026](06_docs/GRUNDLAGENPRUEFUNG_2026-12-14.md)

## Drei Wege ins Projekt

| Einstieg | Was sich damit prüfen lässt |
|---|---|
| [Vom Original zur Formel](04_reconstruction/README.md) | Welche Lesart gehört zu welcher Fassung? Was bleibt bei der Herleitung offen? |
| [Von der Formel zur Masse](06_docs/MASS_CHAIN_2026-09-07.md) | Wie hängen die Energiebeiträge zusammen? Wo gehen [gemessene Größen](06_docs/CONSTANTS_ANCHOR_2026-10-18.md) ein? |
| [Von der Tabelle zur Messung](06_docs/CERN_MESSVERGLEICH_2026-11-30.md) | Welche Größen lassen sich vergleichen? Welche Zuordnung setzt die [W-/Z-Rechnung](06_docs/WZ_BUCHRECHNUNG_2026-11-30.md) voraus? |

## Weitere interaktive Ansichten

[![Projektion eines sechsdimensionalen Würfels](07_outputs/figures/raumidee_6d.png)](07_outputs/Heims_Theorie.html)

[Heims Theorie](07_outputs/Heims_Theorie.html) führt von der Würfelprojektion
über 25 Grundmassen zu den vier Zonen der η-Reihe. Der Würfel veranschaulicht
zusätzliche Koordinaten. Er bildet Heims Metrik nicht ab.

[Resonanzvergleich](07_outputs/Resonanzvergleich.html) zeigt für 181 Zustände,
was sich bei freier Suche und bei festem N ändert. In der
[Δ-Reihe](07_outputs/Resonanzvergleich.html#delta) lassen sich zwei
vertauschte Nachkommablöcke in verschiedenen Fassungen vergleichen.

Die HTML-Dateien auf GitHub herunterladen und lokal im Browser öffnen.
Beide funktionieren offline. [Alle Ansichten und Grafiken](07_outputs/README.md)

## Nachrechnen

Ab der Projektwurzel mit Python 3.13 und NumPy. Der erste Aufruf benötigt
nur die Standardbibliothek und vergleicht die neu gerechneten Zeilen mit der CSV.

```powershell
py -3.13 -B -X utf8 scripts/audit_initial_masses.py --check
py -3.13 -B -X utf8 scripts/audit_early_foundations.py --check
py -3.13 -B -X utf8 scripts/check_repository.py
py -3.13 -B -X utf8 -m unittest discover -s tests
```

[Alle Prüfläufe und Voraussetzungen](scripts/README.md) ·
[Befundregister mit Annahmen und Grenzen](04_reconstruction/alpha_audit/FINDING_REGISTER.json)

## Aufbau

| Bereich | Inhalt |
|---|---|
| [Arbeitsstand](00_admin/RESUME.md) | [Nächste Schritte](00_admin/TODO.md), [Forschungszweige](00_admin/RESEARCH_BRANCHES.md) und [Chronik](00_admin/CHRONIK.md) |
| [Quellen](01_sources/README.md) und [Rohdaten](02_raw_data/README.md) | Quellenkürzel, Fundstellen, Transkriptionen und Referenzwerte |
| [Lesenotizen](03_notes/README.md) und [Rekonstruktion](04_reconstruction/README.md) | Quellenvergleich, [Formelkatalog](04_reconstruction/formula_library/README.md) und Recheneingaben |
| [Auswertung](05_analysis/README.md) und [Berichte](06_docs/README.md) | Ergebnisse pro Zeile, Interpretation und offene Fragen |
| [Ausgaben](07_outputs/README.md) | Interaktive Ansichten, Grafiken und die ältere PDF-Übersicht |
| [Skripte](scripts/README.md) und [Tests](tests/) | Nachrechnung, Gegenproben und Reproduzierbarkeit |

Wir unterscheiden Quellenwortlaut, eigene Rekonstruktion, nachträglich
angepasste Varianten und Vorhersagen. Die Zahl der Tests und Befundgruppen
ist kein Maß für die physikalische Gültigkeit. [Prüfregeln](00_admin/GUARDRAILS.md) ·
[Zuschreibung](00_admin/SOURCE_ATTRIBUTION.md)

## Lizenz und Fremdmaterial

Für eigenen [Code](LICENSE-CODE) gilt Apache-2.0, für die eigene
[Dokumentation](LICENSE-DOCS) CC BY 4.0. Fremdmaterial einschließlich
Scans, OCR und Arbeitsmappen ist ausgenommen.
[Lizenzübersicht](LICENSE) · [Fremdquellen](THIRD_PARTY_NOTICE.md)
