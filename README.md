# <img src="07_outputs/figures/heim_logo.svg" width="36" align="center" alt=""> Heims Theorie

Wir rekonstruieren Burkhard Heims Massenformel aus Büchern, Typoskripten
und historischen Rechenunterlagen. **Die Untersuchung läuft.** Uns
interessiert besonders, welche Teilchenmassen sich aus den Formeln
berechnen lassen, bevor man die Tabellenwerte kennt.

[Berichte nach Themen](06_docs/README.md) · [Quellen](01_sources/source_register.md) ·
[Ergebnisse nachrechnen](scripts/README.md) · [Offene Fragen](00_admin/QUESTIONS.md)

## Was bleibt, wenn man die Quantenzahlen vertauscht?

Wir haben Michael Wessels 21 Python-Referenzmassen und beide
Suchtests nachgerechnet. In der ersten Gruppe findet die Suche
acht von zwölf Massen auf ein Prozent genau. **Jede Vertauschung
der zwölf Massen trifft mindestens acht.** Die Grafik zeigt, warum.

[![Treffer für jede Kombination aus Quantenzahlen und Masse](07_outputs/figures/wessel_zuordnung.svg)](06_docs/WESSEL_TESTS_2026-12-14.md)

Bei den Grundmassen ist die Lage anders. Eine aus 17 Tabellenzeilen
bestimmte Skala bringt 19 von 21 Werten auf ±2 eV an Heims Tabelle
heran. Für die Resonanzen lässt sich dieselbe Skala unter den
geprüften Annahmen nicht durchhalten.

**[Vergleich mit Wessel und mögliche Folgefehler](06_docs/WESSEL_TESTS_2026-12-14.md)** ·
[Quellen und Rechenprofile](03_notes/WESSEL_TESTS_2026-12-14.md) ·
[Fortschritt](00_admin/PROGRESS.md)

## Welche Treffer erfüllen auch die Strukturbedingungen?

[![22 Mesonen, zwei Wege der Besetzungswahl und vier Strukturbedingungen](07_outputs/figures/mesonen_22.svg)](06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md)

Für jede der 22 Zeilen vergleichen wir die Rechnung mit Heims
theoretischen Werten. Die vier Bedingungen aus Gleichung (9) begrenzen,
wie viele Einheiten in den einzelnen Zonen stehen dürfen.

| Wie werden die vier Besetzungszahlen gewählt? | Masse und Bandbreite passen | Zusätzlich alle vier Grenzen erfüllt |
|---|---:|---:|
| Aus der bekannten Tabelle rekonstruiert | 21 von 22 | **14 von 22** |
| Aus der Formel bei vorgegebener Ordnung | 6 von 22 | **5 von 22** |

Beide Wege benutzen dieselbe aus elf Δ-Zeilen ermittelte Energieskala.
Auch ohne die Anregungsformel lassen sich alle ganzzahligen
Besetzungen unter diesen Annahmen prüfen. In 14 Fällen gibt es genau
eine Lösung, in acht Fällen keine. Das betrifft die innere Konsistenz
der verwendeten Tabellen. Die Skala und die Ordnungen sind bereits
bekannt.

**[Etappen 16 bis 80 nachprüfen](06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md)** ·
[Zur früheren Skalenrechnung](06_docs/RESONANCE_SCALE_2026-12-14.md) ·
[Interaktive Ansicht](07_outputs/Pruefstand.html)

Zum Ausprobieren die [HTML-Datei herunterladen](https://raw.githubusercontent.com/DASAElektronik/Heim_Theorie/main/07_outputs/Pruefstand.html)
und lokal im Browser öffnen. Dort lassen sich alle 22 Zeilen mit beiden
Steigungen prüfen. Die Ansicht zeigt auch die 181 Zeilen der weiteren
Suche, die Auslassungsprobe für 25 Grundmassen und die ersten 80 Etappen.

### K⁰ bei N = 98 im Detail

Die Formel trifft die theoretische Masse bis auf **4,99 eV** und gibt
die gedruckte Bandbreite 25 wieder. Dafür setzt sie in der zweiten Zone
44 Einheiten an. Erlaubt sind höchstens 37. Könnte die erste Zone eine
Einheit mehr aufnehmen?

[![Der berechnete Wert liegt zwischen den Bereichen für u bis 26 und u ab 27](07_outputs/figures/k0_98.svg)](06_docs/K0_TRANSFER_2026-12-14.md)

Schon die erste Zone würde dann mehr beanspruchen, als die Formel
bereitstellt. Lassen wir die Anregungsformel weg, gibt es genau eine
Besetzung, die Masse und alle vier Grenzen einhält. Ihre Bandbreite
beträgt **10 statt 25**.
Ein [historischer Ausdruck](03_notes/K0_TRANSFER_SOURCES_2026-12-14.md)
zeigt in einer anderen neutralen Reihe den Sprung von 37 auf 38
bei unveränderter erster Zone. Auch nach der Überschreitung wird eine
Masse ausgegeben. Wie die konkrete K⁰-Zeile entstand, bleibt offen.

[Rechnung, Quellen und die acht betroffenen Fälle](06_docs/K0_TRANSFER_2026-12-14.md)

## Welche Zustände lässt die Formel zu?

[![Das Δ⁺⁺ bei q = 2 und k = 2 erfüllt nur die erste der beiden Bedingungen in Band II.](07_outputs/figures/auswahl_98a.svg)](06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md)

Der weiße Ring markiert das Δ⁺⁺. Band II führt es in der Teilchenliste,
doch die dort gedruckte Schranke schließt genau diese Kombination aus.
Schon zwei Zeilen auf Seite 269 führen zu unterschiedlichen Ergebnissen.

**[Die ersten 15 Etappen nachprüfen](06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md)** ·
[Interaktive Ansicht herunterladen](https://raw.githubusercontent.com/DASAElektronik/Heim_Theorie/main/07_outputs/Grundlagen.html)

In der [Ansicht](07_outputs/Grundlagen.html) lassen sich die Ladungszahl und die
Rundung der Zwischenwerte ändern. Die Datei lokal im Browser öffnen.
Bei einer nachträglich gewählten Rundungsfolge stimmen 16 von 17
teils voneinander abhängigen Werten mit dem Typoskript überein.
Der Gegenfall ist direkt in der Tabelle zu sehen.

## Was hat der Rückblick auf die ersten Daten ergeben?

Die erste Vergleichstabelle enthielt uneinheitliche Vorzeichen. Wir haben alle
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
py -3.13 -B -X utf8 scripts/audit_cross_stage.py --check
py -3.13 -B -X utf8 scripts/audit_k0_transfer.py --check
py -3.13 -B -X utf8 scripts/check_repository.py
py -3.13 -B -X utf8 -m unittest discover -s tests
```

[Alle Prüfläufe und Voraussetzungen](scripts/README.md) ·
[Befundregister mit Annahmen und Grenzen](04_reconstruction/alpha_audit/FINDING_REGISTER.json)

## Aufbau

| Bereich | Inhalt |
|---|---|
| [Arbeitsstand](00_admin/RESUME.md) | [Fortschritt](00_admin/PROGRESS.md), [Nächste Schritte](00_admin/TODO.md), [Forschungszweige](00_admin/RESEARCH_BRANCHES.md) und [Chronik](00_admin/CHRONIK.md) |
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
