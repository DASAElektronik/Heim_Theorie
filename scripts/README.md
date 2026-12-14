# Skripte

## Prüfstand nach Etappe 88 vom 14.12.2026

655 Tests bestanden im sauberen Export. Alle Aufrufe gelten ab
Projektwurzel. Mit Python 3.13 kann NumPy
in einer eigenen virtuellen Umgebung aus [requirements.txt](../requirements.txt)
installiert werden. Für die kurze Prüfung genügt die Standardbibliothek.
In einem Git-Arbeitsverzeichnis werden die von Git erfassten Pfade geprüft.
Ein sauberer ZIP-Export funktioniert auch ohne Git.

```powershell
py -3.13 -B -X utf8 scripts/check_repository.py
py -3.13 -B -X utf8 scripts/check_repository.py --impact audit_alpha
py -3.13 -B -X utf8 scripts/check_repository.py --full
```

Die kurze Prüfung kontrolliert lokale Verweise, den Berichtsindex,
CSV- und JSON-Strukturen, Formel- und Befundregister sowie alle 13
[frühen Residuen](../05_analysis/initial_mass_residuals.csv).
`--impact MODUL` listet Skripte mit direktem oder indirektem Importpfad
auf. Die Abfrage erfasst keine über Dateien übertragenen Zahlen.
`--full` führt zusätzlich alle `audit_*.py`, die Grafik zur Buchskala,
die vier HTML-Prüfläufe und die Tests aus. Der W-/Z-Rechner schreibt sein
Ergebnis auf die Konsole. Die Fallprüfung dazu steht in `test_book_wz.py`.
Die privaten Quellkopien sind hierfür entbehrlich. Wo vorhanden, prüft
`--verify-sources` zusätzlich die lokalen Dateien.

### Wessels Vergleichsrechnungen und weitere Kontrollen

[Bericht](../06_docs/WESSEL_TESTS_2026-12-14.md) ·
[Quelle und Datenfelder](../03_notes/WESSEL_TESTS_2026-12-14.md)

```powershell
py -3.13 -B -X utf8 scripts/audit_wessel_ground.py --check
py -3.13 -B -X utf8 scripts/audit_wessel_slots.py --check
py -3.13 -B -X utf8 scripts/audit_wessel_transfer.py --check
py -3.13 -B -X utf8 scripts/audit_wessel_propagation.py --check
py -3.13 -B -X utf8 -m unittest discover -s tests -p test_wessel_checks.py
```

`--write` erzeugt die jeweilige Ergebnisdatei und beim zweiten
Aufruf auch die [Grafik](../07_outputs/figures/wessel_zuordnung.svg).
`wessel_grid.py` berechnet die zulässigen Intervalle der letzten
Besetzungszahl für beide Gittertests. Für die Übertragung und die
Δ-Probe bleibt die Auswahl aus `resonance_scale.json` fest.

### K⁰ und die zweite Zone

Die [Prüfung](../06_docs/K0_TRANSFER_2026-12-14.md) verwendet die
Eingaben und die Δ-Skala aus Etappe 81. `audit_k0_transfer.py`
berechnet die zulässigen Bereiche mit einem freien Rest, sucht
getrennt nach passenden Massen und vergleicht die nach K_B
gefilterten Tupel mit `cross_stage.json`. `build_review.py` prüft
auch die Grafik zur Lücke bei N = 98.

`audit_h015_output.py` vergleicht die [Ausgabe auf PDF 38](../04_reconstruction/alpha_audit/h015_output_38.json)
mit dem H015-Profil aus Etappe 60 und der Initialisierung aus Etappe 41.
`--check --verify-sources` prüft zusätzlich den lokalen Scan.

~~~powershell
py -3.13 -B -X utf8 scripts/audit_k0_transfer.py --check
py -3.13 -B -X utf8 scripts/audit_h015_output.py --check
py -3.13 -B -X utf8 -m unittest discover -s tests -p test_k0_transfer.py
~~~

### Übergänge zwischen den Etappen 16 und 80

Die [neue Prüfung](../06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md)
verwendet die hinterlegten Eingaben und Ergebnisse. Sie importiert
keine der früheren Rechenroutinen. Die Einzeltests greifen zusätzlich
auf die älteren Programme zu. Die [Ansicht](../07_outputs/Pruefstand.html)
verbindet die Gegenrechnung mit allen 80 Ausgangsetappen.

```powershell
py -3.13 -B -X utf8 scripts/audit_cross_stage.py --check
py -3.13 -B -X utf8 scripts/build_review.py --check
py -3.13 -B -X utf8 -m unittest discover -s tests -p test_cross_stage.py
```

Zum Neuerzeugen in dieser Reihenfolge jeweils `--write` verwenden.
Die neue Datei ersetzt kein historisches Ergebnis.

### Grundlagen der ersten 15 Etappen

Die [Gegenrechnung](../06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md) benötigt nur
die Standardbibliothek. Sie prüft die Auswahl und die α-Zweige unabhängig
von den älteren Rechenmodulen. Der zweite Aufruf vergleicht die
[HTML-Ansicht](../07_outputs/Grundlagen.html) und die [SVG-Grafik](../07_outputs/figures/auswahl_98a.svg)
mit den berechneten Werten. Zum Neuerzeugen bei beiden Skripten in
dieser Reihenfolge `--write` anstelle von `--check` verwenden.

```powershell
py -3.13 -B -X utf8 scripts/audit_early_foundations.py --check
py -3.13 -B -X utf8 scripts/build_foundations.py --check
py -3.13 -B -X utf8 -m unittest discover -s tests -p test_early_foundations.py
```

### Einzelaufrufe und Neuerzeugung

Die Resonanzsuche und ihre Tests verwenden NumPy (geprüft mit 2.5.3).
Die vier HTML-Dateien funktionieren nach dem Erstellen offline.
`--check` vergleicht gespeicherte Ergebnisse.

```powershell
py -3.13 -B -m unittest discover -s tests
py -3.13 -B scripts/validate_finding_register.py
py -3.13 -B scripts/audit_initial_masses.py --check
py -3.13 -B scripts/audit_neutrino_table.py --check
py -3.13 -B scripts/audit_calibration_1982.py --check
py -3.13 -B scripts/audit_book_mass_scale.py --check
py -3.13 -B scripts/plot_book_mass_scale.py --check
py -3.13 -B scripts/audit_field_coefficient.py --check
py -3.13 -B scripts/audit_neutral_spacing.py --check
py -3.13 -B scripts/audit_eta_resonance.py --check
py -3.13 -B scripts/audit_eta_structure.py --check
py -3.13 -B scripts/audit_eta_114.py --check
py -3.13 -B scripts/audit_eta_107a.py --check
py -3.13 -B scripts/audit_meson_stars.py --check
py -3.13 -B scripts/audit_eta_grid.py --check
py -3.13 -B scripts/audit_eta_prime.py --check
py -3.13 -B scripts/build_eta_visual.py --check
py -3.13 -B scripts/audit_resonance_search.py --check
py -3.13 -B scripts/audit_extended_lifetimes.py --check
py -3.13 -B scripts/audit_resonance_selection.py --check
py -3.13 -B scripts/audit_time_sources.py --check
py -3.13 -B scripts/audit_excitation_reading.py --check
py -3.13 -B scripts/audit_order_limit.py --check
py -3.13 -B scripts/audit_slope_intervals.py --check
py -3.13 -B scripts/audit_eta_product.py --check
py -3.13 -B scripts/audit_resonance_scale.py --check
py -3.13 -B scripts/audit_delta_slope.py --check
py -3.13 -B scripts/build_resonance_view.py --check
```

Die Registerprüfung bestätigt Metadatenintegrität, nicht die Wahrheit
der Befunde. Tests ersetzen weder Quellenprüfung noch physikalische Validierung.

Zum Neuerstellen der Ergebnisse bei den obigen Aufrufen `--check`
durch `--write` ersetzen und die Reihenfolge beibehalten. `heim_visual.html` ist die Vorlage.
Die fertige [HTML-Datei](../07_outputs/Heims_Theorie.html) direkt im
Browser öffnen. Sie benötigt weder einen Server noch externe Bibliotheken.

Die [zweite Ansicht](../07_outputs/Resonanzvergleich.html) liest beim
Erzeugen Resonanzsuche, Anregung, Δ-Intervalle und Lebensdauern ein.

### Rechner der Etappen 40–79

| Skript | Prüfbereich |
|---|---|
| `check_repository.py` | Verzeichnisse, Querverweise und vollständiger Prüflauf |
| `audit_initial_masses.py` | H005 und H013 sowie 13 Differenzen mit einheitlichem Vorzeichen |
| `heim_extended.py` | Gemeinsame Formeln des Vergleichs mit S012 einschließlich der additiven Ladungsmasse |
| `audit_resonance_search.py` | 181 Zustände, Suchgrenzen und feste Vorwärtsrechnung |
| `audit_extended_lifetimes.py` | 18 positive Zeitreferenzen und die zwei Varianten in b₂ |
| `audit_resonance_selection.py` | Ladungen, frühere Grenzen je Q, vollständige Suche im Fenster |
| `audit_time_sources.py` | Exponenten der Tabellenzeiten und engere Schwellen |
| `audit_excitation_reading.py` | Varianten von (14) bei festem N und Diagnose der letzten Zone |
| `audit_order_limit.py` | Grenzordnung (15a) aus 21 Grundzuständen |
| `audit_slope_intervals.py` | Alle mit den Zahlenfenstern und der Zonenzerlegung vereinbaren Steigungen |
| `audit_eta_product.py` | Nachträgliche Produkthypothese, Bereich für a und b, Vergleich zweier Tabellenfassungen |
| `audit_resonance_scale.py` | Δ- und η-Skala, Konstanten beider Fassungen und Zonenauswahl für K⁰, π⁰ und π± |
| `audit_delta_slope.py` | Formeln in H008 für P=3 und Probe mit b+C. Optional prüft `--workbook PFAD` den Quellstand und ausgewählte Formelteile |
| `build_resonance_view.py` | Offline-Ansicht aus `resonance_view.html` und vier Ergebnisdateien |
| `audit_eta_prime.py` | Tabelle IV bei N=144, sechs Rechenwege und Gegenproben an zehn P=0-Zeilen |
| `audit_eta_grid.py` | Alle Zwischenpunkte des feinen η-Rasters, Zonenvergleich und Ordnungsprüfung |
| `audit_meson_stars.py` | Sternpaare der Mesonen, historische Kontrollen und feineres η-Raster aus Band I |
| `audit_eta_107a.py` | Umbau am Nullrand, gemeinsame Zählung und exakte Prüfung des Exponentialterms in (108) |
| `audit_eta_114.py` | Getrennte Spin- und Ladungsproben für η(62) und η(21) bei fester Grundskala |
| `audit_eta_structure.py` | Strukturgrenzen für η, Energiesummen und bedingte Nachrechnung der Archivzweige |
| `audit_eta_resonance.py` | η-Auswahl aus N, Summen, Bandbreiten und Grenzdiagnose |
| `build_eta_visual.py` | Interaktive HTML-Datei mit den η-Ordnungen 0–2488, 25 Grundmustern und Würfelprojektion |
| `audit_field_coefficient.py` | r-Identität und Eliminierung von Aᵥ mit ν(e₀) |
| `audit_neutral_spacing.py` | Schrittbedingung der 58 neutralen Einträge und getrennte Z-Kontrolle |
| `audit_book_wz.py` | Vier Resonanzordnungen und W-/Z-Strukturprüfung aus dem Novemberbericht |
| `audit_book_mass_scale.py` | 25 Zustände im Buchprofil, vier Skalen, neutrale Ganzzahlsummen und Feldwerte |
| `plot_book_mass_scale.py` | SVG der 25 Rundungsintervalle aus den gespeicherten Ergebnissen |
| `audit_constants_anchor.py` | Bedingte Kalibrierungsinversion und Konstantenkonsistenz |
| `audit_historical_constants.py` | Fotografierter H015-Konstantensatz |
| `audit_h015_electron.py` | Historischer H015-Elektron-Grundzustand |
| `audit_electron_versions.py` | Elektron-Versionsvergleich |
| `audit_alpha_literal_origin.py` | Frühe Alpha-/Beta-Eingabewerte |
| `audit_xi_integer.py` | Xi-Integerdivision und KQ-Zuordnung |
| `audit_neutrino_field_bridge.py` | Begrenzte B65-/C-Feldextraktionsgegenprobe |
| `audit_neutrino_book_algebra.py` | Buchinterner (111)/(118b)-Vergleich |
| `audit_neutrino_table.py` | Skalenfreie Neutrinotabellenrelation mit exakten Schranken |
| `audit_calibration_1982.py` | Formelblätter, DESY-Datierung, Dₑ und Prüfung der Buchskala |

Quellenumfang und Grenzen stehen in den jeweiligen Berichten unter
`06_docs/`; aktuelle Aufgaben in [RESUME](../00_admin/RESUME.md).
Die folgenden Abschnitte bewahren frühere Prüfaufrufe und damalige Testzahlen.

## Etappe38: exakte Massenformel-Identitäten

Kein neuer produktiver Massenrechner; nur synthetische exakte Prüfungen:

```powershell
py -3.13 -B -m unittest discover -s tests -p test_mass_chain.py -v
```

K/F/H koeffizientenweise, rationaler Skalen-/phi-Abgleich, Nullränder und
synthetische Mutation (kein Quellenfehler).12neueTests,354insgesamt;
12alteSnapshotchecks und5Zusatzchecks bestanden. Bericht
`06_docs/MASS_CHAIN_2026-09-07.md`; alte Rechner/Inputs bleiben unverändert.

## Etappe 37: Quellenstatus von (108)

Kein neuer Rechner oder numerischer Input. Bericht
`06_docs/EQ108_STATUS_2026-09-07.md` trennt Näherungsmodell, formale
Gleichheit und diskrete Auswahl. Die 342 bestehenden Tests, zwölf alten
Snapshotchecks und fünf Zusatzprüfungen wurden unverändert bestanden.
Das prüft Regressionen, nicht die Wahrheit der Quelleninterpretation.
FIND-047 ist ein offener Begründungsanschluss; Registervalidierung:

```powershell
py -3.13 -B scripts/validate_finding_register.py
```

## Etappe 36: Buch-Sattigung als begrenzte Diagnose

```powershell
py -3.13 -B scripts/audit_saturation.py --check --verify-sources
py -3.13 -B -m unittest discover -s tests -p test_saturation.py -v
```

Bindet die vier unveraenderten Etappe-35-Zellen. Fuer den z3-Zweig wird
nur die auf H004 Druck341 dokumentierte Kappenregel angewendet. Der Rechner
behandelt `TRC(cap)=0` und die moegliche Promotion auf1 getrennt; beide
ergeben nach der bedingten Korrektur `N4=0`. Kein allgemeiner TRC-Solver,
keine erfundene Messbarkeitsschwelle oder Transferfortsetzung.

Ausgabe z3: `N=(14,10,1,0)`, `n=(11,7,-1,-1)`, direkte Bandbreiten
`(2359,99,1)`, separate Sigma-Groesse `alpha3>0`. Der positive Rest wird
aus direkter Gleichung und Externrest gegengeprueft und nicht als
Massenfehler interpretiert. Baseline-Zellen bleiben Kontrollreproduktionen.
11 neue Tests,342 insgesamt; alte12 Ergebnischecks, vier Zertifikate,
Quellenhash und Registervalidator bestanden. Keine neue Empirie oder
Parameterwahl. Bericht: `06_docs/SATURATION_2026-09-07.md`.

## Etappe 35: gebundene beidseitige A-Sensitivitaet

```powershell
py -3.13 -B scripts/audit_decay_sensitivity.py --check --verify-sources
py -3.13 -B -m unittest discover -s tests -p test_decay_sensitivity.py -v
```

Vier vorab deklarierte Zellen aus zwei alten Alpha-Profilen und
`A(k=1)=1/3` beziehungsweise der eigenen Sensitivitaet `1/5`. Der Rechner
aendert `E_A(N4)`, `g_A=B+E_A(1)` und `W_A=g_A*w` gemeinsam und haelt die
uebrigen Eingaben paarweise fest. Er berichtet ordinary-floor-Auswahl,
Zweiggrenzen, direkte ungewichtete Gates, separate107b-Diagnose, exakte
Integerexistenz und reelle Hilfsdiagnosen getrennt.

Bei `1/3`: `(14,9,13,7)`, `beta=(2459,-10,6)`. Bei `1/5`:
`(N1,N2,N3)=(14,10,1)`, der reelle vierte Wert ueberschreitet die Kappe;
keine erfundene Sattigungs-/Transferfortsetzung. Frische endliche Box
`(14,19,26,25)`, 1239 Tripel und 9231 Integerkandidaten je Zelle; keine
exakte Loesung mit direkten nichtkollabierten Gates. Kein Massenrechner,
Fit, physikalisches Fehlerbudget oder vollstaendiges Buch-TRC.
15 neue Tests,331 insgesamt. Bericht:
`06_docs/DECAY_SENSITIVITY_2026-09-06.md`.

## Etappe 34: eigene positive Fibonacci-Klasse

```powershell
py -3.13 -B scripts/audit_xi_recurrence.py --check
py -3.13 -B -m unittest discover -s tests -p test_xi_recurrence.py -v
```

Exakte Fraction-Huellen fuer q_n=x_(n+1)/x_n bei positiven Starts und
exakter Fibonacci-Rekurrenz. Cassini-Breite, q22-Rundungszelle fuer acht
Nachkommastellen, Selektorzeuge2^n und unabhaengige Teilerbedingungen.
Kein metronischer Feldsolver, keine physikalische Indexidentifikation,
keine A-/Massenvariation. Schreibt keine Dateien. 12neueTests,316gesamt;
alte12Snapshotchecks erhalten. Bericht `06_docs/XI_ORIGIN_2026-09-06.md`.

## Etappe 33: eigener bedingter Externfehlertransport

```powershell
py -3.13 -B scripts/audit_external_error_transport.py --check
py -3.13 -B -m unittest discover -s tests -p test_external_error_transport.py -v
```

Exakte Fraction-Algebra fuer Nullpunkt, Geruest und Besetzung; fasst gleiche
Argumente vor Intervallhuellen zusammen. Rohe und nullpunktnormierte Fehler
getrennt; gemischte Koeffizienten-/w-Aenderungen und strikte uniforme
Robustheitsgrenze getestet. Nur alte Buchfaktoren w und Luecke zertifiziert,
keine physikalische Fehlerfunktion oder -schranke hergeleitet. Keine Dateien
werden geschrieben; kein neuer Massensolver oder alternatives A-Profil.
16 neue Tests, 304 insgesamt; 12 alte Snapshotchecks unveraendert.
Bericht: `06_docs/EXTERNAL_APPROXIMATION_2026-09-06.md`.

## Etappe 32: eigener rationaler Existenz-Ausschluss

```powershell
py -3.13 -B scripts/audit_coupled_existence.py --check --verify-sources
py -3.13 -B -m unittest discover -s tests -p test_coupled_existence.py -v
```

Bindet dieselben Buchinputs perHash, umschliesst sie durch exakte rationale
Intervalle und prueft fuenf erschoepfende Fallmargen. Keine Dateien werden
geschrieben; kein13.Zahlensnapshot,keineMasse/Y-Suche oderTRC-Ersatzregel.
Eigene Integer-/Taylor-/Machin-Zertifikate statt blosserPraezisionsstabilitaet.
16neueTests/288gesamt;12bestehendeSnapshotchecks unveraendert bestanden.
Bericht06_docs/COUPLED_EXISTENCE_2026-09-06.md,Quellenscope/Naeherungsgrenze
ausdruecklich festgehalten. Zwei unabhaengigeReview-Codebloecke wiederholt.

## Etappe 31: Strukturbehandlung ohne neuen Quellenrechner

`py -3.13 -B -m unittest discover -s tests -p test_structure_handling.py -v`
prueft acht eigene Diagnosen: Greedy versus107, obereTupel versuslokaleGates,
exaktreellePort-Offsets,negativeTruncierung,fehlendeRohwertkappe undein
synthetischerBuch-/Port-Transfervergleich. RationaleLogintervallemitRestschranke.
Keine historischen Programme importiert, keine neuen Konstanten/Massen.
Selbstenthaltener36-Checks-Block in STRUCTURE_HANDLING_CODE_REVIEW.
272Testsinsgesamt,12vorhandeneSnapshotchecks unveraendert.
Bericht: `06_docs/STRUCTURE_HANDLING_2026-09-06.md`.

## Etappe 30: gebundene Buch-Pseudosingulett-Rechnung

```powershell
py -3.13 -B scripts/audit_book_pseudosinglet.py --check --verify-sources
py -3.13 -B -m unittest discover -s tests -p test_book_pseudosinglet.py -v
```

Der neue zwoelfte Ergebnischeck bindet den vorab fixierten Eingabevertrag
per Hash, prueft H004 und den eigenen80-Stellen-Snapshot. Zwei Buchprofile,
Q/alpha_i/A16/W, gewoehnlicher Auswahlzweig, direkte107-Gates und separate
107b-Diagnose; kein allgemeiner TRC-/Kollaps-/Massenloeser.
`--write` erneuert nur den neuen `book_pseudosinglet_results.json`.
17neueTests mit80/120-Vergleich,264gesamt; alle elf alten Checks erhalten.
Unabhaengige Machin-/Fixpunktrechnung120/160 und exakte Strukturpruefung
in den BOOK_PSEUDOSINGLET_NUMERICS-/STRUCTURE-Reviews imAlpha-Audit.
Bericht: `06_docs/BOOK_PSEUDOSINGLET_2026-09-06.md`.

## Etappe 29: exakte Buch-Auswahldiagnosen

`py -3.13 -B -m unittest discover -s tests -p test_book_selection.py -v`
prueft13eigene skalare Faelle: sukzessive Maxima, gemeinsame Integerausgabe
zweier Inputs, affine A-Inversion, Floor-/Kappen-/Transferreste und Gates.
Rationale Log-/Exp-Helfer aus Etappe25; keine physikalischen Buchinputs,
vollstaendigen107-Gates, allgemeine TRC-Implementierung oder Masse.
Unabhaengiger selbstenthaltener37-Pruefungen-Block in
`04_reconstruction/alpha_audit/reviews/BOOK_SELECTION_MATH_REVIEW_2026-09-06.md`.
Gesamtsuite247Tests,elfalteChecks; keine bisherigen Snapshots geaendert.
Bericht: `06_docs/BOOK_SELECTION_2026-09-06.md`.

## Etappe 28: reduzierte F16-Bestimmtheitsdiagnosen

`py -3.13 -B -m unittest discover -s tests -p test_f16_determinacy.py -v`
prueft zehn exakte Fraction-Faelle: verschiedene Grenzwerte, explizite
Restschranken, Geruestschalter und bedingte108-Inversion. Eigene skalare
Folgen, keine metronischen Loesungen, Konstantenprofile, Y9-Fits oder Massen.
Allgemeine Beweise im Bericht `06_docs/F16_DETERMINACY_2026-09-06.md`;
endliche Stichproben allein beweisen keine Konvergenz. 234Tests insgesamt,
elf alteChecks erhalten; unabhaengigerReviewblock52Faelle erneut ausgefuehrt.

## Etappe 27: exakte A16-Identitaeten und Quellenstatus

`py -3.13 -B -m unittest discover -s tests -p test_a16_origin.py -v`
prueft zehn P/L-/Y9-Identitaeten, Vorzeichen, Termrollen und K4-Schwellen.
Synthetische Fraction-Zeugen und zuvor zitierte W4-Werte; kein Fit,
keine neue Quellenrechnung oder Masse. Beide unabhaengigen Codebloecke
stehen in `reviews/A16_ALGEBRA_REVIEW_2026-09-06.md` im Alpha-Audit.
224Tests insgesamt; alle elf bisherigen Snapshots erhalten.

## Etappe 26: H006-Myoninput, W und Auswahl ohne Masse

`py -3.13 -B scripts/audit_muon_selection.py --check --verify-sources`
prueft den neuen 80-stelligen Snapshot und den festen H006-Hash.
Zwoelf vorab benannte Quellen-/Lesartprofile; keine Masseneinheit,
Messdaten oder Sollbesetzung. `--write` erneuert nur den neuen Snapshot.
`py -3.13 -B -m unittest discover -s tests -p test_muon_selection.py -v`
prueft15Faelle mit80/120-Stellenvergleich; keinIntervallzertifikat.
Gesamtsuite214Tests,elfSnapshots; alteRechner/Outputs unveraendert.
Bericht: `06_docs/MUON_SELECTION_2026-09-06.md`.

## Etappe 25: isolierte K4/W4-Restpruefung

`py -3.13 -B -m unittest discover -s tests -p test_k4_w4_selection.py -v`
prueft 14 synthetische Fraction-/Intervallfaelle einschliesslich
Gleichungsresten, Ganzzahlgrenzen und getrennten Strukturbedingungen.
Kein allgemeiner Auswahl- oder Massenrechner. Gesamtsuite: 199 Tests;
zehn alte Snapshot-/Quellchecks bleiben unveraendert.
Bericht: `06_docs/K4_W4_SELECTION_2026-09-06.md`.

## Implementiert: Alpha-Audit (2026-09-06)

`audit_alpha.py` berechnet den isolierten 1982/1989-Konsistenz-Audit mit der
Python-Standardbibliothek. `py -3.13 scripts/audit_alpha.py --check --verify-sources`
prueft gespeicherte Ergebnisse und lokale PDF-Hashes.
`py -3.13 -m unittest discover -s tests -v` fuehrt die Tests aus.
Details: `04_reconstruction/alpha_audit/README.md`.

## Befundregister: nur Metadatenpruefung

`py -3.13 scripts/validate_finding_register.py` prueft Schema, eindeutige
Befund-IDs, bekannte Quell-IDs und sichere existierende Nachweisdateien in
`04_reconstruction/alpha_audit/FINDING_REGISTER.json`. Kein Ausfuehren der
dort vermerkten Nachprueftexte, keine Wahrheitspruefung der Befunde.
Die physikalisch-algebraischen Audits bleiben davon getrennt.

## Konfigurationsauswahl und gesamter Snapshotcheck

`audit_configuration_selection.py` trennt die drei gedruckten Aussageebenen
vor Buch(98a), rechnet u_q und dokumentiert die bedingte positive Paarmenge.
`--write` erneuert nur `05_analysis/configuration_selection_diagnostics.json`;
`--check` vergleicht ohne Schreiben. Mathematisches pi, keine Messwerte/Fits.
Vollstaendige Nachpruefung des aktuellen Rechenstands:

```powershell
py -3.13 scripts/audit_alpha.py --check --verify-sources
py -3.13 scripts/audit_alpha_book.py --check
py -3.13 scripts/audit_charge_averaging.py --check --verify-sources
py -3.13 scripts/audit_energy_kinematics.py --check --verify-sources
py -3.13 scripts/audit_lorentz_meaning.py --check --verify-sources
py -3.13 scripts/audit_wave_closure.py --check --verify-sources
py -3.13 scripts/audit_configuration_selection.py --check --verify-sources
py -3.13 scripts/audit_exponential_context.py --check --verify-sources
py -3.13 scripts/audit_n0_electron.py --check --verify-sources
py -3.13 scripts/audit_historical_n0.py --check --verify-sources
py -3.13 scripts/audit_muon_selection.py --check --verify-sources
py -3.13 scripts/validate_finding_register.py
py -3.13 -m unittest discover -s tests -q
```

Ohne lokale Fremdquellen `--verify-sources` weglassen. Die elf numerischen
Snapshots sind dann weiter pruefbar, die Quelldateien nicht. 224 Tests bestehen.

## Historische Exponenten: Quellenlesarten getrennt pruefen

`tests/test_historical_exponents.py` prueft sieben exakte algebraische
Eigenschaften der getrennten A/B-Exponenten: Abstand, Sondergleichheit,
N0-Punkt, Nachbarpunkte, lokalen Bereich und Anschluss der Logumkehrung.
Keine neuen Massen, keine Aenderung bestehender Normalisierungen.
Unabhaengiger, von Root erneut ausgefuehrter Fraction-Block:
`04_reconstruction/alpha_audit/reviews/HISTORICAL_EXPONENT_MATH_REVIEW_2026-09-06.md`.
Quellenvergleich und FIND-027-Nachtrag:
`06_docs/HISTORICAL_EXPONENTS_2026-09-06.md`.

## Gekoppelte Potentialpfade: reine exakte Diagnostik

`tests/test_potential_paths.py` ergaenzt zehn Fraction-Tests fuer die
vier normierten (98)-Paare, Grenzen einer gemeinsamen unveraenderten
Komponentenkurve, gekoppelte endliche Spruenge und synthetische H-Pfade.
Getrennte positive Hilfskanaele sind nicht widerlegt; ihre Interpolation
wird nicht als Quelldynamik ausgegeben. Keine neuen Masseneingaben.
Unabhaengiger, von Root erneut ausgefuehrter Code in
`04_reconstruction/alpha_audit/reviews/POTENTIAL_PATH_MATH_REVIEW_2026-09-06.md`.
Bericht `06_docs/POTENTIAL_PATHS_2026-09-06.md`; alte Snapshots unveraendert.

## Skalierter Schritt und bedingte H/G-Rekurrenz

`tests/test_metronic_step.py` ergaenzt zehn Tests: nichtlineare Skalierung
versus innerer Argumentshift, gemischte H/G-Gewichte, positive Rekurrenz,
ganzer Logrest, X-only-Zeugen und gleiche Endpunkte bei verschiedenen
Zwischenwerten. Synthetische Werte und zusaetzliches gemeinsames Gitter,
keine Quellen-Potentialpfade. Unabhaengiger Code:
`04_reconstruction/alpha_audit/reviews/METRONIC_STEP_MATH_REVIEW_2026-09-06.md`.
Bericht `06_docs/METRONIC_STEP_2026-09-06.md`; kein elfter Snapshot.

## Metronische Integration: exakte Operatorzeugen

`tests/test_metronic_integration.py` prueft14 neue Faelle: inklusive
Teleskopie, indizierte Untergrenze, korrigierte Produkt-/Quotientenregel,
endliche Kettenregel, Logfehlergrenzen, signierte Gewichte, Skalierung,
Fibonacci-Zeugen und die vier bedingten Potentialquotienten. Fraction-
Logintervalle mit expliziter Restschranke; keine Teilchen-Schrittweiten,
neuen Massen oder Fits. Der eigenstaendige Code in
`04_reconstruction/alpha_audit/reviews/METRONIC_MATH_REVIEW_2026-09-06.md`
wurde separat von Root ausgefuehrt (13Felder80/120Stellen). Alte Rechner,
Inputs und Snapshots bleiben unveraendert.

## Alpha3: lokale Bestimmtheitszeugen

`tests/test_alpha3_assumptions.py` enthaelt elf neue exakte Tests fuer
Koeffizientenverschiebungen, stetige Grenzfortsetzungen, synthetische
Anker und bedingte Eindeutigkeit. Keine neuen Teilchenmassen oder Fits.
Der unabhaengige ausfuehrbare Reviewblock in
`04_reconstruction/alpha_audit/reviews/ALPHA3_ASSUMPTIONS_MATH_REVIEW_2026-09-06.md`
prueft dieselbe Fragestellung ohne Import des Root-Testcodes.

## Alpha3: letzte Buchalgebra, kein neuer Massenrechner

`tests/test_alpha3_origin.py` prueft sechs elementare Zusammenhaenge mit
exakten rationalen Beispielwerten. Empirisch gewaehlte Buchkoeffizienten
werden vorausgesetzt; keine Validierung metronischer Integration oder
physikalischer Vorhersagen. Kein elfter Snapshot und kein Fremdprogrammlauf.

## H006/H010: getrennte N0-Vergleichsprofile

`audit_historical_n0.py` rechnet 64 vorab festgelegte Formel-/Inputkombinationen
plus eine alternative H006-Wurzelreichweite. Reelle Hochpraezisionsrechnung,
kein Pascal-/C-Binary-Replay. Historischer Ausgabewert dient nur zum Vergleich
nach der Berechnung; eigene mathematische K4-Zertifizierung statt Code-Offsets.
`--write` erneuert ausschliesslich `05_analysis/historical_n0_results.json`.
16 neue Tests und unabhaengige 65-Zellen-Gegenrechnung. Bericht:
`06_docs/HISTORICAL_N0_2026-09-06.md`. Alle alten Rechner bleiben unveraendert.

## H006: begrenzter N0-Elektronfall

`audit_n0_electron.py` verwendet ausschliesslich die festgelegte
H006-Konfiguration x2/e-, N=0, den expliziten XXVI-/Algorithmuspfad und
historische dimensionale Konstanten. Drei vorab deklarierte reine
Zahlenprofile, keine Zielmasse und kein gemessenes Alpha als Input.
Die alte v/nu-Lesung wird durch eine dokumentierte H006-Indexbruecke
korrigiert; XIV bleibt als abweichende Exponentenlesart sichtbar.
K4=1 folgt in diesem Fall aus einer exakten Identitaet, nicht aus Epsilon-Rundung.
`--write` erzeugt nur `05_analysis/n0_electron_results.json`; `--check`
vergleicht ohne Schreiben. Keine allgemeine Teilchen-/Resonanz-Enumeration.
13 neue Tests und unabhaengige Zahlenanker; Bericht `06_docs/N0_ELECTRON_2026-09-06.md`.

## Bedingtes skalares Exponentialabbild

`audit_exponential_context.py` berechnet die explizite E=1-Abbildung von
EDM2(79) mit H(0)=1, Asymptote, relativen Rest und ein exaktes skalares
Extremumsgegenbeispiel. Keine Rekonstruktion metronischer Operatoren oder
der F/G-Zuordnung; nur synthetische Parameter. `--write` erneuert nur
`05_analysis/exponential_context_diagnostics.json`. `--check` schreibt nichts.
12 neue Tests, einschliesslich separat nachgerechneter Endpunktrandfaelle;
Bericht `06_docs/EXPONENTIAL_CONTEXT_2026-09-06.md`.

## Fruehere Planung und Quellenimport

Hier kommen spaeter Import- und Analyse-Skripte hinein.

Geplante Skripte:

- `fetch_reference_data.ps1`: Referenzdatenquellen dokumentiert herunterladen, falls noetig.
- `extract_heim_tables.ps1`: Tabellen aus lokalen Heim-Dateien extrahieren, soweit technisch moeglich.
- `compare_masses.py`: Heim-Werte gegen PDG/NIST-Werte vergleichen.

Fuer neue Quellenimporte muessen Quellen und Dateiformate zuvor feststehen.
Der oben beschriebene eigene Alpha-Audit ist geprueft; Fremdprogramme und
Makros werden weiterhin nicht ausgefuehrt.
