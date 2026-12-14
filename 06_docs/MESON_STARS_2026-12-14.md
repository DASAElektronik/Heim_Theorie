# Warum steht η(6) zweimal in Heims Tabelle?

Etappe 63 vom 14. Dezember 2026 · FIND-072 und FIND-073 ·
[Interaktive Darstellung](../07_outputs/Heims_Theorie.html#stars) ·
[Quellen und Seiten](../03_notes/MESON_STARS_SOURCES_2026-12-14.md) ·
[Prüfplan](../00_admin/ETA_STARS_PLAN.md) ·
[Rechenwerte](../05_analysis/meson_stars_results.json)

**Die beiden Einträge lassen sich als zwei Verwendungen derselben
berechneten Masse lesen.** Einmal steht η(6) allein, beim zweiten Mal
bildet es mit η(9) ein markiertes Paar. Diese Lesart erklärt die
Reihenfolge der Tabelle. Eine konkrete Teilchenzuordnung bleibt offen.

## 1. Drei aufeinanderfolgende Einträge

| Position in der η-Liste | Ordnung | Gedruckte Masse in MeV | Lesart |
|---:|---:|---:|---|
| 2 | 6 | 956,8302 | Einzelwert |
| 3 | 6* | 956,8302 | erster Wert des Paars |
| 4 | 9* | 981,0233 | zweiter Wert des Paars |

Das arithmetische Mittel der beiden **markierten** Werte ist

~~~text
(956,8302 + 981,0233) / 2 = 968,92675 MeV.
~~~

Bei einer halben letzten Stelle Spielraum für jeden Druckwert liegt
das Mittel zwischen 968,92670 und 968,92680 MeV. Die zusätzliche
Nachkommastelle entsteht durch die Division. Die beiden Vorkommen von
η(6) liefern im selben Rechenprofil identische Zonen, dieselbe Masse
und dieselbe Ordnung. Die [Rundungslücke aus Etappe 58](FIELD_COEFFICIENT_2026-12-14.md)
verwendet das unmarkierte η(6) und bleibt deshalb bestehen.

### Was Heim erklärt

In Band II auf S. 374 gibt Heim an, dass markierte Terme den Messwert
als Mittelwert liefern. In der Vorschau auf Band II in **Band I,
S. 297** präzisiert er den Gedanken für Spektren mit Doublettziffer
κ = 0. Einzelne berechnete Massenterme könnten außerhalb der
Messtoleranz liegen, ihr arithmetisches Mittel aber den empirischen
Wert ergeben. Heim bezweifelt selbst, dass ein Messgerät ein solches
Mittel erfasst. Er schlägt vor, das Raster der Anregungsfunktion zu
verfeinern.

Seine Bemerkung stützt die Mittelung theoretischer Zahlen. Welche
Zeilen zusammengehören, erschließen wir aus dem Satz der Tabelle.
Ein namentlicher Schlüssel zu den Messwerten fehlt an diesen Stellen.

## 2. Neun Paare in sechs Listen

Wir lesen die Tabelle in Druckreihenfolge und bleiben innerhalb jeder
Familie. Ein Zeilenumbruch unterbricht einen Block nicht. In insgesamt
85 Positionen finden sich 18 Sterne. **Jeder zusammenhängende Block
von Sternen hat genau zwei Einträge.** Bei μ⁻ und π± steht kein Stern.

| Familie | N in Druckreihenfolge | Erster Term in MeV | Zweiter Term in MeV | Arithmetisches Mittel in MeV |
|---|---:|---:|---:|---:|
| η | 6, 9 | 956,8302 | 981,0233 | 968,92675 |
| η | 287, 266 | 3549,922 | 3563,035 | 3556,4785 |
| η | 355, 356 | 4153,663 | 4163,071 | 4158,3670 |
| η | 813, 814 | 9452,464 | 9468,845 | 9460,6545 |
| K⁰ | 22, 23 | 1347,255 | 1354,072 | 1350,6635 |
| K⁰ | 29, 30 | 1417,076 | 1431,685 | 1424,3805 |
| K⁺ | 23, 24 | 1419,573 | 1430,986 | 1425,2795 |
| K⁺ | 116, 117 | 2008,041 | 2012,455 | 2010,2480 |
| π⁰ | 598, 599 | 4157,434 | 4161,781 | 4159,6075 |

Benachbart sind die Einträge im Druck. Bei η(287) und η(266) läuft
die Ordnung sogar rückwärts. Die Paare η(355,356) und K⁺(23,24)
reichen jeweils über einen Zeilenwechsel. Eine Sortierung nach N würde
die Beobachtung verändern.

Nach S. 372 gilt für η und π die Ziffer κ = 0. Bei K gilt κ = 1.
Die vier K-Paare begrenzen damit die Reichweite der Erklärung in
Band I. Der dort speziell für κ = 0 erörterte Rastervorschlag kann
die gesamte Sternkennzeichnung nicht erklären.

## 3. Gegenprobe mit historischen Messwerten

Heim nennt in Band II auf S. 355 die Jahre 1976 bis 1982 für seinen
Vergleich. Wir verwenden die [Mesonentabelle von April 1982](https://pdg.lbl.gov/rpp-archive/files/Physics-Letters-B-1982-v111.pdf),
Tabellenseiten 9 und 12, PDF 30 und 33. Die fünf Vergleichskandidaten
wurden vor der Einsicht in diese Tabelle festgehalten. Sie sind unsere
Auswahl. Die Tabelle gibt die Masse und ihre Unsicherheit getrennt von
der Resonanzbreite an. Wir vergleichen mit dem geschlossenen Bereich
M ± ΔM und berücksichtigen die Druckrundung von Heims Zahlen.

| Verwendung | Historischer Kandidat | PDG 1982 in MeV | Einzelwerte im Bereich | Mittel im Bereich |
|---|---|---:|---|---|
| 6 ohne Stern | η′(958) | 957,57 ± 0,25 | nein | entfällt |
| 6 und 9 | S*(975) | 975 ± 4 | keiner | nein |
| 287 und 266 | χ(3555) | 3555,8 ± 0,6 | keiner | nein |
| 355 und 356 | ψ(4160) | 4159 ± 20 | beide | ja |
| 813 und 814 | Υ(9460) | 9456 ± 10 | nur der erste | ja |

Für S*(975) beginnt der Bereich bei 971 MeV. Das erste Paar bleibt
auch bei günstiger Druckrundung mindestens 2,0732 MeV darunter.
Bei χ(3555) liegt selbst die untere Grenze des Mittels um 0,078 MeV
über dem oberen Vergleichswert 3556,4 MeV.

**In keinem dieser vier Vergleiche liegen beide Einzelwerte außerhalb
und nur ihr Mittel innerhalb.** Das beweist weder eine fehlerhafte
Paarung noch eine falsche Messung. Unbekannt sind die konkret von Heim
herangezogenen Zeilen und Jahrgänge. Außerdem gelten die historischen
Massenintervalle für die jeweiligen Teilchen. Eine Zuordnung über
Quantenzahlen wurde hier nicht nachgewiesen.

## 4. Was das feinere Raster ändert

Der Vorschlag aus Band I setzt j = 2(2−κ) und b′ = 2b/j. Für η ist
j = 4 und b′ = b/2. Mit n als alter und r als neuer Ordnung lautet
der reelle Teil des Vergleichs für n ≥ 2 und r ≥ 4

~~~text
f_alt(n)  = a n/(n+2) + b √(n(n−2))
f_fein(r) = a r/(r+4) + (b/2) √(r(r−4))
f_fein(2n) = f_alt(n).
~~~

Damit bleiben bei sonst gleichen Eingaben alle bisherigen Punkte
an geraden Ordnungen erhalten. Die ungeraden Ordnungen erschließen
Zwischenwerte. Für κ = 1 wäre j = 2 und b′ = b.

**Eigene Gegenprobe.** Wir ändern nur die Rasterformel. Alle übrigen
Eingaben stammen aus der [Rechnung zu Band II](ETA_RESONANCE_2026-12-14.md).
Das ist keine vollständige Neurechnung mit den in Band I ebenfalls
diskutierten Konstanten. Von zwei alten Ordnungen n₁ und n₂ wählen wir
den Punkt r = n₁+n₂ genau zwischen 2n₁ und 2n₂. Heim schreibt diesen
Schritt für die Sternpaare nicht vor.

| Alte η-Ordnungen | Neue Endpunkte | Mitte r | Energie bei r in MeV | Abstand zum gedruckten Mittel in MeV |
|---|---:|---:|---:|---:|
| 6 und 9 | 12 und 18 | 15 | 1025,2766 | +56,3498 |
| 287 und 266 | 574 und 532 | 553 | 3376,4557 | −180,0228 |
| 355 und 356 | 710 und 712 | 711 | 4158,4175 | +0,0505 |
| 813 und 814 | 1626 und 1628 | 1627 | 9442,4873 | −18,1672 |

Die Tabelle verwendet die Kehrwerte des inversen Druckpaares und das
Zentrum der Skala aus η(0). Für r = 15 ergibt die Auswahl (24,38,52,0).
Ihre zweite Bandbreite ist 24³ − (1² + … + 38²) = −5195. Die erste
Zeile verfehlt damit auch eine Strukturbedingung. Bei den übrigen
drei Zwischenpunkten sind im Hauptprofil alle Bandbreiten positiv.

Die Mitte der Ordnungen reproduziert keines der vier Zahlenmittel,
auch bei halben letzten Stellen der gedruckten Werte und der Grundmasse.
Dasselbe gilt mit dem direkten Druckpaar und den Lösungen von (105).
Selbst wenn man statt der Druckwerte die eigenen berechneten Endpunkte
verwendet, ist zweimal die mittlere Energiesumme in keinem Fall gleich
der Summe der beiden äußeren Energiesummen. Die nichtlineare Anregung
und die ganzzahligen Zonen lassen diese Unterscheidung erwarten.

## Was offen bleibt

Der wichtigste fehlende Beleg ist eine Arbeitstabelle mit Heim-Term,
zugeordnetem Messwert, Datenjahr und Unsicherheit. Die Sternchen und
der Text in Band I erklären, weshalb eine Masse zweimal vorkommen kann.
Sie reichen für eine eindeutige historische Identifikation nicht aus.

[Rechner](../scripts/audit_meson_stars.py) · [Tests](../tests/test_meson_stars.py) ·
[Zusätzliche Eingaben](../04_reconstruction/alpha_audit/meson_stars_inputs.json)

~~~powershell
py -3.13 -B scripts/audit_meson_stars.py --check
py -3.13 -B -m unittest discover -s tests -p test_meson_stars.py
py -3.13 -B scripts/build_eta_visual.py --check
~~~
