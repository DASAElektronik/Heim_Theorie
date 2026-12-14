# Grafischer Einstieg

## Etappe 82 · K⁰ bei N = 98

[Lücke zwischen den Zonenbereichen](k0_98.svg) ·
[Interaktiver Vergleich](../Pruefstand.html#zones) ·
[Herleitung](../../06_docs/K0_TRANSFER_2026-12-14.md)

## Etappe 81 · 22 Mesonen

[Strukturbedingungen und Treffer](mesonen_22.svg) ·
[Interaktiver Vergleich](../Pruefstand.html) ·
[Rechnung](../../06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md)

## Etappe 80 · Die Auswahl vor (98a)

[Vergleich beider Bedingungen](auswahl_98a.svg) · [Interaktive Ansicht](../Grundlagen.html) ·
[Herleitung](../../06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md)

## Etappe 60 · Strukturgrenzen

[Zwei Lücken für η(62)](eta_62_grenzen.png) aus dem
[interaktiven Vergleich](../Heims_Theorie.html#structure).
[Herleitung](../../06_docs/ETA_STRUCTURE_2026-12-14.md)

## Etappe 59 · Raumidee und η-Resonanzen

Das [Projektlogo als SVG](heim_logo.svg) verwendet dieselben Linien und
dieselbe Farbe wie die [interaktive Darstellung](../Heims_Theorie.html).
Die beiden Vorschauen zeigen die [Projektion mit sechs Achsen](raumidee_6d.png)
und die [vier Zonen bei η(6)](eta_zonen.png).

## Etappe 57 · Eine Skala für 25 Massen?

[Bericht und Rundungsannahmen](../../06_docs/BOOK_MASS_SCALE_2026-12-14.md).
Die senkrechte Linie verwendet γ aus GINIT mit den übrigen Buchwerten.
Erzeugung mit `py -3.13 -B scripts/plot_book_mass_scale.py` aus der
Projektwurzel. Mit `--check` wird die gespeicherte SVG geprüft.

![Druckintervalle für die 25 Grundmassen](buchskala_25.svg)

## Etappen 39 und 40

Stand 18.10.2026. Eigene Darstellungen aus dem lokalen Quellen- und
Rechenaudit, keine Abbildungen aus den Quellbüchern.

Die [zweiseitige PDF](../../output/pdf/Heim_Audit_Ueberblick_2026-10-18.pdf)
bündelt die Grafiken mit Einordnung und Quellen. Sie ist eine datierte
Zusammenfassung des geprüften Ausschnitts, kein Abschlussbericht zur
gesamten Theorie. Die Markdown-Berichte bleiben die ausführliche Dokumentation:
[F_S-Provenienz](../../06_docs/FS_PROVENANCE_2026-10-18.md) und
[Konstantenkorrektur](../../06_docs/CONSTANTS_ANCHOR_2026-10-18.md).

## Abhängigkeiten

![Messwerte gehen in die Konstantenrückrechnung ein; der danach erneut berechnete Elektronenwert ist kein unabhängiger Test.](konstanten_rueckrechnung.svg)

D_e bezeichnet den bedingt festgehaltenen dimensionslosen Elektronenfaktor.
Eine erneute empirische Bestimmung von F_S kann diesen Faktor ändern.

## Lichtgeschwindigkeit

![Aus den gerundeten Konstanten folgt ein c-Bereich, der den historischen PDG-Wert einschließt.](lichtgeschwindigkeit_rundung.svg)

Der obere Balken zeigt angenommene Druckrundung der Konstanten; der untere
eine historische Messunsicherheit von einer Standardabweichung.
Diese Größen dürfen nicht als gleichartige Konfidenzintervalle gelesen werden.

## Elementarladung

![Die Rundungsbereiche des gedruckten Ladungswertes und der bedingten Gleichung-29-Auswertung überlappen nicht.](elementarladung_rundung.svg)

Beide Balken zeigen hier angenommene Druckrundung. Die Abweichung von rund
0,87 ppm ist kleiner als die damalige Messunsicherheit von rund2,9 ppm.
Die H003/H004-Editionsbrücke ist eine Voraussetzung des Vergleichs;
Ursache der Abweichung und historische ungerundete Eingaben bleiben offen.

## Reproduktion

Python >=3.10 und ReportLab (`python -m pip install reportlab`). Die
Schriften Vera/VeraBd stammen aus der ReportLab-Installation und werden
in der PDF eingebettet. Die SVGs enthalten Text mit Schrift-Fallback.

```powershell
py -3.13 -B scripts/audit_constants_anchor.py --check
py -3.13 -B scripts/build_audit_overview.py
```

Der Generator liest `05_analysis/constants_anchor_results.json`, schreibt
die drei SVGs und die PDF, verändert aber keine wissenschaftlichen Inputs.
Rationale c-Kontrolle und hochpräzise Ladungsrechnung bleiben im separaten
Diagnosecode; die Grafiken stellen nur dessen Werte dar.
Die Ausgabe ist bei unveränderten Daten und gleicher ReportLab-Version
deterministisch. Beide PDF-Seiten wurden nach Poppler-Rendering visuell geprüft.
Nur die ausdrücklich freigegebene eigene PDF ist von der allgemeinen
PDF-Gitignore-Regel ausgenommen; Quellbücher bleiben lokale Dateien.
