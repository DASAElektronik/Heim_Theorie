# Quellennotiz · Strukturgrenzen der η-Reihe

14.12.2026 · [Prüfplan](../00_admin/ETA_STRUCTURE_PLAN.md) ·
[Bericht](../06_docs/ETA_STRUCTURE_2026-12-14.md)

## H004 · Burkhard Heim, Elementarstrukturen der Materie II, 1996

Druckseiten und PDF-Zählung sind getrennt. Visueller Seitenabgleich in
den Etappen 59 und 60. Der erneute SHA-256-Abgleich von H004, H015 und
den beiden H010-Programmtexten stimmt mit dem
[Inventar aus Etappe 31](STRUCTURE_HANDLING_SOURCES_2026-09-06.md) überein.

| Druck / PDF | Lesart |
|---|---|
| 277–278 / 283–284 | (98b–e), feste Verschiebungen und G₁ bis G₄ |
| 321 / 327 und 323 / 329 | (107) fordert den Vergleich zwischen Zuwachs und Summe der nächsten Zone. Die Zuwächse sind x₁³, x₂², x₃, 1 |
| 328 / 334 | (107a) behandelt den Rand βⱼ = 0 durch Umbau. Unsere Obermenge erlaubt am Rand sogar unveränderte Besetzungen |
| 330 / 336, 334–340 / 340–346 | (108–110c), W₁ und Anregungskoeffizienten wie in Etappe 59 |
| 340–342 / 346–348 | Maximum der aufeinanderfolgenden ganzen Zahlen, Rest und Kappe. Der beschriebene Transfer betrifft Zone 3 zu 4. Für 1 zu 2 und 2 zu 3 wird ein analoger Transfer ausdrücklich ausgeschlossen |
| 343–348 / 349–354 | (111–114), feste neutrale Wahl mit Φ = 0, mögliche Änderung von Spin oder Ladung offen |
| 372–374 / 377–379 | Gedruckte Grundmasse und Zonen, 35 η-Einträge. 1196,644(21) und 1518,788(62) beide ohne Stern im Original kontrolliert |

Der Satz über den Kollaps bei null ist kein allgemeiner Algorithmus für
schon negative Bandbreiten. Der Ausschluss in Etappe 60 benötigt keine
Entscheidung über die richtige Behandlung des Nullrands.

## H015 · fotografiertes FORTRAN-Listing

Physische PDF-Seiten. Abgleich der ganzen Fotoseiten und von Ausschnitten
der relevanten Anweisungen. Eingabewerte wie in
[historical_constants_inputs.json](../04_reconstruction/alpha_audit/historical_constants_inputs.json).
π = 3,1415926535, ξ = 1,61803399, 1/α = 137,03602725 und
1/β = 1,00001411 als feste Literale.

- PDF 5 und 21, GINIT. Für den neutralen Zweig überleben A11, A41 und
  A54. Dem Ausdruck für A41 fehlt der in H004 (110c) zusätzlich
  auftretende Vorfaktor β. Die abweichenden π-, ξ- und Kopplungswerte
  bleiben getrennt vom Buch.
- PDF 22 und 7, GBASE. Für k=1, PG=QG=KAPPA=KQ=0 ergeben sich
  GKQ = 38 + exp(−1/3), WGX = GKQ (1+A11), AGX = A41 und BGX = A54.
- PDF 23, GSTRUC, ISN0007 und 0011–0041. IQINT wird der Reihe nach
  auf die drei Auswahlgrößen angewandt. Die Verzweigung nach W4
  unterscheidet den Nullrest, den Fall oberhalb 1 und den gewöhnlichen
  Logarithmus. Kein Vergleich von IK1³ mit G₂(IK2) erkennbar.
- PDF 4, MAIN, ISN0059–0061. Nach GSTRUC folgen GMASS und die
  Ausgabe. Die Lesart von IQINT als Abschneiden ist eine Annahme,
  keine Emulation der Hardware oder des Compilers.
- PDF 12–13 sowie 27–28 zeigen im betrachteten Ausgabeabschnitt
  den Übergang von den Elektronenzeilen zu MU. Bei N = 21 stehen
  KQ = 1 und QX = −1. Diese Zeilen dürfen nicht als Beleg für das
  neutrale η herangezogen werden. Kein vollständiger Negativnachweis
  für alle archivierten Ausgaben.

## H010 · spätere Pascal- und C-Fassungen

Statische Lektüre der lokalen Programmtexte. Keine fremden Programme
oder Tabellenmakros ausgeführt. π, e und ξ sind in der eigenen Rechnung
mathematische Werte, 1/α = 137,03599976 und 1/β = 1,00001411 die
aktiven Eingaben. Die Portfassungen verwenden wie H015 A41 ohne
β-Vorfaktor. Die Grenzen der Schleife werden nicht geändert.

| Datei | Zeilen | Beobachtung |
|---|---|---|
| C 0.66, gprog_0.66.c | 50–70, 469–499, 579–625, 700, 728, 740 | Voreinstellung nmax=10, aktive Rundung mit Zusatz 10⁻⁷ bei positiven Werten, Konstanten und Koeffizienten |
| C | 786–880, 894–953, 1269–1293 | Im Resonanzzweig GStruc, GMass und Speicherung. Die Meldung zur verbotenen Resonanz in GStruc liegt im Zweig W4 > 1 |
| Pascal 0.62, GPROG 0.62c.PAS | 141–147, 195–215, 286, 313, 325, 412–438 | Gemeinsame reelle Reduktion für den festen η-Fall |
| Pascal | 452–494, 731–748 | Positive Argumente mit Zusatz 10⁻¹⁰ vor TRUNC, Meldung im Zweig W4 > 1. GSTRUC gefolgt von GMASS |

Für η(21) ergibt sich in beiden Archivprofilen 0,369 < W₄ < 0,370.
Die ersten drei Auswahlargumente bleiben bei jedem Zusatz zwischen
0 und 10⁻⁷ unter der nächsten ganzen Zahl. Die vierte Auswahl ist über
exp(−2/3) ≥ W₄ > exp(−(3−10⁻⁷)/3) abgesichert.
Diese Aussage gilt für die nachgerechneten positiven Argumente.

### Reichweite der mitgelieferten Tabellen

- Pascal-Verzeichnis, Datei *comparison GPROGOUT Fortran - Pascal 0.62.txt*,
  Zeilen 1–10 und 291–323. Der η-Block zeigt die Grundmasse, die
  Grenzparameter und die Ordnungen 2 bis 8. Das ist eine spätere
  Vergleichsdatei. SHA-256
  `f30d419b1a753ee59572429484a6cf9c133f5579731e17a052c10938cb87c99b`.
- C-Verzeichnis, Datei *output_plus_neutrino.txt*, Zeilen 1–12 und
  378–400. Der Kopf nennt Version 0.62 und nend=0. Die Datei enthält
  hier die η-Grundmasse. Die Ablage im Ordner 0.66 begründet keine
  identische Programmversion. SHA-256
  `89e2d2dbfadb89d3c16b2fdc90c10796e5cdc27383cd2bafccb14825988a6e9e`.

Die Formelreduktionen sind eigene Folgerungen für feste Quantenzahlen.
Weder die spätere Portierung noch der Archivscan belegen einen
Originalausdruck der neutralen Resonanzen η(21) oder η(62) auf der
Grundlage der Buchformeln von 1996.
