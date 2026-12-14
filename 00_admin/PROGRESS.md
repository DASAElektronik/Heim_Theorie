# Fortschritt

**Stand vom 14. Dezember 2026 · Etappe 88**

Die Untersuchung läuft. Wir haben Michael Wessels Python-Massen und
beide Suchtests nachgerechnet. Eine gemeinsame Anpassung der Skala
bringt 19 von 21 Grundmassen auf ±2 eV an H013 heran. In der ersten
Suchgruppe liefern alle Vertauschungen der zwölf Massen mindestens
die acht ursprünglichen Treffer. Bei Δ kann eine neue Suche die
Wirkung einer Korrektur verdecken.

[Projektübersicht](../README.md) · [Berichte nach Themen](../06_docs/README.md) ·
[Offene Fragen](QUESTIONS.md) · [Nächste Schritte](TODO.md)

Die neuesten Ergebnisse stehen oben. Testzahlen und Arbeitsaufträge
in älteren Einträgen gelten für den jeweiligen Stand. Die beiden
Rückblicke zu den [Etappen 1 bis 15](../06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md)
und [16 bis 80](../06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md) verlinken
die Einzelberichte und ordnen spätere Korrekturen ein.

## 14.12.2026 – Etappe 88, alternative Λ-Besetzungen

[FIND-112](../06_docs/WESSEL_TESTS_2026-12-14.md) lässt alle Tupel
im vorher festgelegten Fenster zu. Bei festem a=0 und frei wählbarem
gemeinsamem b treffen höchstens acht von zwölf markierten Λ-Zeilen.
Mit (9a–d) bleiben höchstens vier. Der Formelwert trifft in beiden
Fällen zwei. Die [Ergebnisse](../05_analysis/wessel_transfer_results.json)
enthalten auch alle 16 Λ-Zeilen.

## 14.12.2026 – Etappe 87, die zwölf Λ-Besetzungen

[FIND-111 und Bericht](../06_docs/WESSEL_TESTS_2026-12-14.md) ·
[Zahlen und prüfbares Beispiel](../05_analysis/wessel_transfer_results.json)

Die Steigungen aus Formel und Rückanpassung runden beide auf
0,007001. Vorwärts folgt eine der zwölf durch Zielsuche gewählten
Besetzungen. Auch bei freien a und b sind höchstens fünf gemeinsam
möglich. Offen bleibt die Suche nach alternativen Besetzungen.

## 14.12.2026 – Etappen 83–86, Wessels Rechnungen und mögliche Folgefehler

[Bericht](../06_docs/WESSEL_TESTS_2026-12-14.md) ·
[Quellen](../03_notes/WESSEL_TESTS_2026-12-14.md) ·
[Prüfplan](WESSEL_TESTPLAN.md) in `b40f789` mit Nachtrag `5c5c5fa` ·
[Grafik](../07_outputs/figures/wessel_zuordnung.svg)

- **83 · FIND-104 und 105.** Die 21 Python-Referenzen stimmen
  auf acht Nachkommastellen. Bei festen `heim_1989`-Werten erreicht
  keine H013-Masse ±2 eV. Der Dichtetest findet nur eines von 18
  vorgesehenen Tupeln. Mit Grundterm und negativen Einträgen alle 18.
- **84 · FIND-106.** Bei 1 % erreichen drei Viertel der vertauschten
  Zuordnungen in Gruppe 1 sogar neun Treffer. In Gruppe 2 erreichen
  fünf Sechstel mindestens die ursprünglichen fünf.
- **85 · FIND-107 bis 109.** Alle 23 neutralen Mesonen treffen nach
  Zielsuche. Bei sieben von zehn Kurven bleiben keine Freiheitsgrade.
  Die zusätzliche Probe bis N=25 und die ganzzahligen η-Stufen grenzen
  die Übertragbarkeit ein. Die Skalen der 17 Grundmassen und elf
  Δ-Resonanzen sind unter den geprüften Annahmen getrennt.
- **86 · FIND-110.** Die Δ-Reihe wurde mit q=0 verarbeitet. Wir trennen
  Ladung, zwei abweichende Tabellenzeilen und N₃. Die letzte Änderung
  wechselt zehn der zwölf gewählten Tupel bei gleicher Trefferzahl.

## 14.12.2026 – Etappe 82, Grenze der zweiten Zone

[Prüfplan](K0_TRANSFER_PLAN.md) in `17133c7` ·
[Herleitung](../06_docs/K0_TRANSFER_2026-12-14.md) ·
[Fundstellen](../03_notes/K0_TRANSFER_SOURCES_2026-12-14.md)

FIND-101 prüft die Lücken in T ohne Rundung der letzten Zone.
FIND-102 lässt K_B zunächst frei. Bei K⁰ mit N = 98 bleibt eine
einzige Massenlösung mit K_B = 10. Die Suche über das gesamte
gemeinsame Δ-Intervall wurde anschließend auf alle 22 Zeilen
ausgedehnt. Der Prüfstand zeigt beide Steigungen je Zeile.

**Ergänzung in `dcd00c9`.** FIND-103 überprüft den Ausdruck
auf PDF 38 des DESY-Scans. Die 16 vollständigen Zeilen stimmen mit
der H015-Rechnung für den neutralen η-Zweig überein. Fünf Zeilen
haben mindestens eine negative strukturelle Differenz. Der Beleg
für eine eigene neutrale K⁰-Ausgabe bei N = 98 bleibt offen.

**Prüfstand nach Etappe 82.** Im sauberen Git-Export bestanden alle
624 Tests und 53 Rechenprüfungen. Alle 16 Programme mit der Option
`--verify-sources` bestätigten die lokalen Quellenkopien. Das
[Befundregister](../04_reconstruction/alpha_audit/FINDING_REGISTER.json)
enthält 103 Gruppen. Die [interaktive Ansicht](../07_outputs/Pruefstand.html)
zeigt für alle 22 Zeilen beide Steigungen und die Zonengrenzen.

## 14.12.2026 – Etappe 81, Prüfung der Etappen 16 bis 80

[Prüfplan](PRUEFPLAN_16_BIS_80.md) in `b231f32` ·
[Bericht](../06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md) ·
[Interaktive Ansicht](../07_outputs/Pruefstand.html)

FIND-097 trennt die beiden Randzeilen von den 23 vollständig
verträglichen Auslassungsproben. FIND-098 verfolgt 181 Zeilen durch
die verschiedenen Berechnungen. FIND-099 trennt die Fenster für
Masse und K_B von den Bedingungen (9a–d). Frühe Gegenproben betreffen
u. a. alle 64 Elektronenkombinationen und zwölf Myonprofile.
FIND-100 ergibt bei der vollständigen Suche für die 22 Mesonen 14
Zeilen mit genau einer Lösung und acht ohne Lösung. 30 neue Tests,
insgesamt 611. Alle 15 Programme mit der Option
`--verify-sources` bestanden den Abgleich. Browserprüfung von 320 bis
1220 Pixeln, einschließlich Filter und Tastaturbedienung.

## 14.12.2026 – Etappe 80, Gegenrechnung zu den ersten 15 Etappen

[Bericht](../06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md) · [Ansicht](../07_outputs/Grundlagen.html)
· [Rechnung](../05_analysis/early_foundations.json)

Die unabhängige Rechnung bestätigt beide α-Zweige in allen acht
Profilen. Doppelwurzel und Druckintervall sind korrigiert. FIND-095
belegt für alle q ab 5 die unterschiedlichen Folgen der beiden
Auswahlbedingungen. FIND-096 prüft drei Rundungsfolgen an 17 Zahlen
in J0033. 20 neue Tests, insgesamt 581. Die Browserprüfung umfasste
fünf Fensterbreiten zwischen 320 und 1220 Pixeln.

## 14.12.2026 – Etappe 79, Grundlagen und Projektstruktur

[Grundlagenprüfung](../06_docs/GRUNDLAGENPRUEFUNG_2026-12-14.md). Die erste Residualtabelle wird aus belegten Eingaben
neu berechnet. Sämtliche 16 H005-Massen stimmen mit H013 überein.
Neue Gegenproben betreffen auch die frühen α-Zweige, die Reihenfolge
der η-Indizes und die Weitergabe der Ladung. Die Novemberzusammenfassung
entfällt. Die Einzelarbeiten bleiben erhalten. Im sauberen Export bestanden alle
561 Tests, darunter neun neue. Die frühere ausführliche
Startseite steht in der [Chronik](CHRONIK.md) und unter [Ansichten](../07_outputs/README.md).

## 14.12.2026 – Etappen 77–78, Energieskala und letzte Zonen

[Skalenvergleich](../06_docs/RESONANCE_SCALE_2026-12-14.md) nach dem [Prüfplan](RESONANCE_SCALE_PLAN.md).
Die aus elf Δ-Zeilen bestimmte Stufe von 9,287183700376 keV liegt
im Rundungsbereich von H014. Bei K⁰, π⁰ und π± ergeben sich mit
rückgerechneten Tupeln 21 von 22 Treffern, mit der Formellesart sechs.
FIND-092 bis FIND-094. Zehn neue Tests, 552 bestanden.

## 14.12.2026 – Etappe 76, Vergleich mit der Excel-Fassung

[Englische Rechennotiz](../06_docs/DELTA_COEFFICIENTS_2026-12-14.md).
Nachträgliche Prüfung von D117–D121 anhand von H008. Die Mappe
belegt das η-Produkt als spätere Implementierung. Die Probe b+C
geteilt durch zehn erklärt weder die Δ-Reihe noch die Grenzordnung.
FIND-090 und FIND-091. Vier neue Tests, 542 bestanden.

## 14.12.2026 – Etappen 73–75, Grenzordnung und Δ-Reihe

[Auswertung](../06_docs/DELTA_INTERVALL_2026-12-14.md) ·
[Grafik](../07_outputs/Resonanzvergleich.html#delta).
Pläne 41e8f8d, a28e93f und 920fa0c. Alle 21 Grenzordnungen und
181 Intervallmengen geprüft. Bei Δ ergeben 84 bzw. 168 Kombinationen
denselben Bereich. Die zwei auffälligen Abweichungen führten zur
Quellenkontrolle der Nachkommastellen. Beide Fassungen getrennt
erhalten. Zusätzliche Dezimalrechnung mit 50 Stellen.
FIND-086 bis FIND-089. 16 neue Tests, 538 bestanden.

## 14.12.2026 – Etappen 69–72, Spalten, Zeitangaben und Anregung

[Auswertung](../06_docs/RESONANCE_SELECTION_2026-12-14.md) ·
[Vergleich](../07_outputs/Resonanzvergleich.html#formula-mesons).
Pläne 0f2430c und 4677b91. Die Quellenspalten und die bisherige
Portbelegung sind getrennt nachgerechnet. Der Faktor in (14a) ist
algebraisch überprüft. Sensitivität gegenüber weiteren Lesarten,
Rangfolge der Zonengrenzen und Zeiteinheiten dokumentiert.
FIND-082 bis FIND-085. 19 neue Tests, 522 bestanden.

## 14.12.2026 – Etappen 66–68, Originalbeleg und Vergleich mit S012

[Bericht](../06_docs/RESONANCE_CROSSCHECK_2026-12-14.md) ·
[Grafik](../07_outputs/Resonanzvergleich.html). Plan 8ced6ef.
J0060 als H021 mit Seitenbildern geprüft. Eigene Rechnung für die
Suchgrenzen und bei festem N. Die Öffnung der vierten Grenze ist
eine nachträgliche Zusatzprobe. 21 Grundgewichte und 18 Zeitwerte
kontrolliert. FIND-078 bis FIND-081. Zwölf neue Tests, 503 bestanden.

## 14.12.2026 – Etappe 65, η′(958) in Tabelle IV

[Bericht](../06_docs/ETA_PRIME_2026-12-14.md) · [Grafik](../07_outputs/Heims_Theorie.html#etaPrime).
Prüfplan 860b02f. FIND-076 trennt die beiden Fassungen und die
Lesarten von (8c) bei festem N=144. Mazzones Schreiben und
Mathcad-Ausgabe als S010 und S011 erfasst. FIND-077 vergleicht
die zehn P=0-Zeilen. Die Rückrechnung der Energiestufen und des
Intervalls für b erfolgte nach der Vorwärtsrechnung.
Neun neue Tests, 491 bestanden.

## 14.12.2026 – Etappe 64, Verwendung des feineren Rasters

[Bericht](../06_docs/ETA_GRID_2026-12-14.md) · [Grafik](../07_outputs/Heims_Theorie.html#raster).
Prüfplan efdb165. FIND-074 vergleicht Formeln und historische
Programmstellen. H014 Druck 16 und 16a sind im Scan vorhanden.
Seitenanker zu FIND-025 und FIND-026 korrigiert. FIND-075 zählt
alle Zwischenpunkte im festen Vergleichsbereich. Der Beweis für
den Anstieg entstand nach der Zählung. Acht neue Tests, 482 bestanden.

## 14.12.2026 – Etappe 63, Sternchen und Resonanzraster

[Bericht](../06_docs/MESON_STARS_2026-12-14.md) · [Grafik](../07_outputs/Heims_Theorie.html#stars).
Prüfplan 0d7e1f5. FIND-072 trennt die Sternfolgen und den historischen
Vergleich M008. FIND-073 prüft den Vorschlag aus H003 S. 297 bei
festen übrigen Eingaben aus H004. Neun neue Tests, 474 insgesamt
bestanden. Alle 71 bisherigen Befunde erhalten.

## 14.12.2026 – Etappe 62, Umbau bei Bandbreite null

[Bericht](../06_docs/ETA_107A_2026-12-14.md) · [Grafik](../07_outputs/Heims_Theorie.html#eta107a).
Prüfplan 9f68b96. FIND-070 behandelt die drei besetzten und zwei leeren
Randfälle. FIND-071 trennt die exakte Gleichung (108) von der numerischen
Auswahl für alle 34 η-Ordnungen. Zehn neue Tests, 465 insgesamt bestanden.
Alle 69 alten Befunde erhalten.

## 14.12.2026 – Etappe 61, Zuordnung nach (114)

[Bericht](../06_docs/ETA_114_2026-12-14.md) · [Interaktive Gegenprobe](../07_outputs/Heims_Theorie.html#eta114).
Prüfplan 692736f vor der neuen Rechnung. FIND-069 grenzt die
Möglichkeiten direkter Ersetzungen für Spin und Ladung ein. Der
Kurzbeweis für q = 2 entstand nach der Zählung. Neun neue Tests,
455 insgesamt bestanden. Alle 68 alten Befunde erhalten.

## 14.12.2026 – Etappe 60, Strukturgrenzen für η

[Strukturgrenzen der η-Reihe](../06_docs/ETA_STRUCTURE_2026-12-14.md) · [Grafischer Vergleich](../07_outputs/Heims_Theorie.html#structure). Prüfplan 70da7f3. FIND-067
schließt 14 verschiedene Ordnungen unter gelockerten Bedingungen aus.
FIND-068 isoliert für η(62) eine Lücke unabhängig von der Anregung.
Der kurze Beweis und die breitere Toleranz für η(62) sind nachträgliche
Kontrollen. Zehn neue Tests, 446 insgesamt bestanden. Alle 66 alten
Befunde erhalten.

## 14.12.2026 – Etappe 59, η-Rekonstruktion und interaktive Darstellung

[η-Rekonstruktion](../06_docs/ETA_RESONANCE_2026-12-14.md) · [Interaktive Darstellung](../07_outputs/Heims_Theorie.html). Plan 62242ad vor
der neuen Auswertung. FIND-066 bestätigt die ganzzahligen Schritte
für η(6) und η(373) mit den Druckkopplungen. 35 Resonanzpositionen,
drei Kopplungsprofile und eine separate nachträgliche Grenzdiagnose.
13 neue Tests, 436 insgesamt bestanden. Alle 65 alten Befunde erhalten.
Die lokale HTML-Datei enthält die Visualisierungen der Raumidee,
der Grundmuster und des η-Spektrums.

## 14.12.2026 – Etappe 58, Feldterm und neutrale Resonanzen

[Bericht](../06_docs/FIELD_COEFFICIENT_2026-12-14.md) und
[Quellen](../03_notes/FIELD_COEFFICIENT_SOURCES_2026-12-14.md).
FIND-064 trennt die Eliminierung von r und von Aᵥ. Mit ν(e₀)
als zusätzlicher Eingabe passen alle 25 Grundmassen bei halber Stelle.
FIND-065 prüft die ganzzahligen Schritte bei 58 neutralen Positionen.
Die unmarkierten η(6) und η(373) verlangen bei halber Stelle
unterschiedliche Skalen. S009 ergänzt die Überlieferung der Tabelle.
13 neue Tests, 423 insgesamt bestanden. Alle 63 alten Befunde erhalten.

## 14.12.2026 – Zusammenführung mit dem Novemberstand

Der Novemberstand in Commit d26226f enthält die Etappen 54 und 55. Die beiden Nachträge
vom 14. Dezember wurden ursprünglich lokal ebenfalls als 54 und 55
geführt und bei der Zusammenführung als 56 und 57 eingeordnet.
Die Testzahlen unten beziehen sich auf die damaligen lokalen Läufe.
Mit den drei W-/Z-Tests bestehen insgesamt 410 Tests.

## 14.12.2026 – Etappe 57, die 25 Grundmassen

[Bericht](../06_docs/BOOK_MASS_SCALE_2026-12-14.md) und
[Grafik](../07_outputs/figures/buchskala_25.svg).
FIND-062 vergleicht vier vorab festgelegte Skalen. Der γ-Vergleich
trifft 22 von 25 Druckrundungen und alle 25 bei doppelter Toleranz.
FIND-063 trennt den rundungsempfindlichen η/e₀-Konflikt vom robusteren
Unterschied des Feldbeitrags. Elf neue Tests, 407 insgesamt bestanden.
Alle 61 bisherigen Befundobjekte unverändert.

## 14.12.2026 – Etappe 56, Kalibrierung

[Bericht](../06_docs/CALIBRATION_1982_2026-12-14.md) und
[Quellen](../03_notes/CALIBRATION_1982_SOURCES_2026-12-14.md).
H018–H020 und S007–S008 ergänzt. FIND-060 ordnet die Kopplungswerte
zwei Typoskripten zu und trennt das Datum des Grußes vom Jobstart.
FIND-061 hält die bedingte Abweichung der Buchskala fest. Verhältnis
e₀/e⁻ verträglich, e⁻ absolut um 13,56 eV zu hoch. Neutrale Gegenprobe
mit exakter unterer Schranke. Keine originale F_S-Arbeitstabelle belegt.
Sieben neue Tests, 396 insgesamt bestanden. 59 alte Befunde erhalten.

## 30.11.2026 – Etappen 54 und 55, Messvergleich und W-/Z-Kandidaten

[Messvergleich](../06_docs/CERN_MESSVERGLEICH_2026-11-30.md) und
[W-/Z-Rechnung](../06_docs/WZ_BUCHRECHNUNG_2026-11-30.md) aus d26226f.

## 2026-10-20 – Projektübersichten aktualisiert

Forschungsstand bleibt Etappe 53 vom 2026-10-18, 59 Befundgruppen.
README, Wiedereinstieg, TODO, Roadmap, offene Fragen sowie Arbeits-,
Rekonstruktions-, Analyse- und Skriptübersichten auf diesen Stand gebracht.
Historische Berichte und Rechenergebnisse bleiben erhalten.

389 Tests erneut erfolgreich ausgeführt; Neutrinotabellen-Snapshot und
Metadatenintegrität des Befundregisters bestätigt. Kein neuer Quellenbefund,
keine neue Rechnung oder physikalische Bewertung.

## 2026-10-18 – Etappen 39–53 (nachgetragener Überblick)

Die Einzelberichte dokumentieren den jeweiligen Prüfbereich und seine Grenzen:

| Etappen | Abschluss | Bericht |
|---|---|---|
| 39/40 | 17 F_S-Komponenten und empirische Eingaberollen eingegrenzt; Elektronen-Kalibrierungsanker belegt, vollständige Eingabeliste offen | [F_S-Provenienz](../06_docs/FS_PROVENANCE_2026-10-18.md), [Konstantenanker](../06_docs/CONSTANTS_ANCHOR_2026-10-18.md) |
| 41/42 | 17 Initialisierungszeilen und Elektron-Grundzustand des fotografierten H015-Programms innerhalb Druckrundung reproduziert | [Konstanten](../06_docs/HISTORICAL_CONSTANTS_2026-10-18.md), [Elektron](../06_docs/H015_ELECTRON_2026-10-18.md) |
| 43/44 | H015-/H010-Differenz erklärt; frühe Alpha-/Beta-Literale belegt, gemeinsame mathematische Paarherleitung weiterhin inkonsistent | [Versionen](../06_docs/ELECTRON_VERSIONS_2026-10-18.md), [Literale](../06_docs/ALPHA_LITERAL_ORIGIN_2026-10-18.md) |
| 45/46 | Archivprüfung begrenzt; 127 DESY-Fotos gruppiert, fünf Formelblätter H015 zugeordnet; ursprüngliche F_S-Arbeitstabelle im Detailumfang nicht gefunden | [Archiv](../06_docs/FS_ARCHIVE_2026-10-18.md), [DESY](../06_docs/DESY_COLLECTION_2026-10-18.md) |
| 47/48 | Xi-Integerfehler bestätigt; bedingte KQ-Umordnung und spätere Übertragungen geprüft, historischer Lauf nicht rekonstruiert | [Integerfehler](../06_docs/XI_INTEGER_2026-10-18.md), [Folgen](../06_docs/XI_DOWNSTREAM_2026-10-18.md) |
| 49/50 | Neutrino-Quellengrößen und C-Port getrennt; direkte B65-/C-Feldextraktionsidentität am begrenzten Zustandspaar widerlegt | [Messgrößenfrage](../06_docs/NEUTRINO_OBSERVABLE_2026-10-18.md), [Feldextraktion](../06_docs/NEUTRINO_FIELD_BRIDGE_2026-10-18.md) |
| 51 | Buchfilter hat Quellenmotiv; zitierter Versuch liefert eine bedingte Obergrenze | [Buch und Messverweis](../06_docs/NEUTRINO_BOOK_2026-10-18.md) |
| 52/53 | Lokaler pi-Faktor zwischen (111) und (118b) eingegrenzt; skalenfreie Tabellenrelation stützt (111) innerhalb Druckrundung | [Algebra](../06_docs/NEUTRINO_BOOK_ALGEBRA_2026-10-18.md), [Tabelle](../06_docs/NEUTRINO_TABLE_2026-10-18.md) |

Stand nach Etappe 53: 59 Befundgruppen, 389 Tests. Die Tabellenrelation
verwendet zwei Tabellenwerte als Eingaben und ist keine unabhängige
Massenvorhersage. Nächste Aufgaben und Wiederaufnahmebedingungen:
[TODO](TODO.md), [Forschungszweige](RESEARCH_BRANCHES.md).

## Historischer Detailverlauf bis Etappe 38

## 2026-09-07 - Etappe38: Massenformelkette algebraisch bestätigt

- (98d/e)->(112): exakte K/F/H-Polynomzerlegung, Faktor4 aus97 und
  phi-Umgruppierung bestätigt. Keine zusätzliche Herkunft von F_S oder
  physikalische Auswahl aus dieser Identität abgeleitet.
- F_S342:17 empirische Ausgangspunkte und gemeinsame vorgeschlagene
  Funktion, plausible Extrapolation getrennt. Keine Massenrechnung/Fitwahl.
- Root-Vollsicht253,276-278,323,342-344. K2-Ziffer3 bestätigt; B_v
  mit xi^(-2); anfängliche Leseartefakte nicht als Fehler gezählt.
- 12 neue Tests/354gesamt;12alteSnapshotchecks und5Zusatzchecks bestanden.
  Root wiederholt1841exakteReviewkontrollen. AlteDaten/49CSV unverändert.
  FIND-048 positive_reproduction; Bericht `06_docs/MASS_CHAIN_2026-09-07.md`.
- Weiter: Provenienz der17F_S-Punkte und Y41-44-Eingaberollen, ohneFit.

## 2026-09-07 - Siebenunddreissigste Etappe: (108)-Status und Auswahlanschluss

- H004 Druck322--335 und340--347 vollständig gegengelesen. (108) auf330
  ist eine formale Selektorgleichheit; der Externterm bleibt über322/324
  an (79b)/(79c) als "überaus gute Näherung" gebunden. Keine der beiden
  Aussagen still zur allgemeinen Feldexaktheit ausgebaut.
- Diskrete Auswahl samt internen Restgrößen vorhanden; keine gefundene
  finale (108)-Restgarantie oder Sättigungs-/TRC-Kompensationsregel.
  Lokaler Nichtfund, keine Gesamtwerk- oder Autorenabsichtsaussage.
- Messbarkeit334 (Grenzwertsubstitution) und341 (TRC-Neuner-Ausnahme)
  sind keine allgemeine R-Toleranz. `delta F_S=0` auf323 und empirische `F_S`-Bestimmung mit17
  Quellendatenpunkten auf342 erlauben bei festem Zustand keine Restreparatur;
  die mehrdeutige `f`-Folge343 bleibt offen.
- Keine Rechner-, Input-, Test- oder49-CSV-Änderung. FIND-047 ist ein
  `open_justification`-Anschluss, kein neuer unabhängiger Fehler. Bericht
  `06_docs/EQ108_STATUS_2026-09-07.md`, Scope
  `03_notes/EQ108_STATUS_SOURCES_2026-09-07.md`, Plancheckpoint `f32f89a`.
  342 bestehende Tests,12 alte Snapshotchecks und5 Zusatzprüfungen sowie
  Registervalidator bestanden; H004-Hash unverändert.
  Weiter: (98d/e)->(112) und `F_S` quellengetreu rekonstruieren, ohne
  Massenkalibrierung oder Fit.

## 2026-09-07 - Sechsunddreissigste Etappe: Buch-Sattigung im z3-Zweig

- Vier feste Etappe-35-Zellen; Baselines unveraendert, z3 nur mit der auf
  Druck341 dokumentierten Sattigungsregel fortgesetzt. Kein Parameterfit.
- Bei `cap=alpha3~=0.97866` ergeben Abschneiden auf0 und moegliche
  Neuner-Promotion auf1 mit bedingtem Abzug beide `N4=0`. Allgemeines
  Lemma fuer die zusammengesetzte Regel; kein pauschales `ceil(cap)-1`.
- z3-Tupel `N=(14,10,1,0)`, `n=(11,7,-1,-1)`. Druck322/328 erlauben
  negative `n_j` innerhalb `n_j>=-Q_j`; daraus keine vollstaendige
  physikalische Zulassung abgeleitet.
- Direkte107a-Bandbreiten `(2359,99,1)` bestanden; separate107b-Groesse
  `alpha3>0`, trotz `alpha3<1`. Integer- und gewichtete Bedingung getrennt.
- Gleichungsrest bleibt primaer `0.943249254966522970`, Druckalpha
  `0.943249258949052267`. Sattigung schliesst die feste Gleichung nicht;
  kein Massenfehler oder neue Gesamtwiderlegung daraus gemacht.
- Root-Vollsicht Druck321--323,328--330,340--342; keine neue Empirie.
  `audit_saturation.py`,11neueTests/342gesamt; alte12 Ergebnischecks,
  vier Zertifikate, Quellenhash und Registervalidator bestanden. Unabhaengig
  42 Numerikfelder und14 rationale Rest-/Sigma-Huellen gegengeprueft.
  FIND-046:46 Befundgruppen,nicht46 Fehler, kein neuer unabhaengiger Fehler.
- Bericht `06_docs/SATURATION_2026-09-07.md`, Scope
  `03_notes/SATURATION_SOURCES_2026-09-07.md`, Plancheckpoint `fa25c42`.
  Weiter: Quellenstatus (108)-Gleichheit versus diskrete Projektion/Restregel,
  ohne neue A-Suche oder Wiederholung der allgemeinen79-Luecke.

## 2026-09-06 - Fuenfunddreissigste Etappe: beidseitige A-Sensitivitaet

- Vier Zellen vor Rechnung gebunden: beide alten Buch-Alpha-Profile mal
  `A(k=1)=1/3` und eigene z3-Sensitivitaet `A(k=1)=1/5`. Letztere ist
  keine Heim-Korrektur; keine Auswahl nach Rest, Masse oder Treffer.
- Externterm und Geruestreferenz `g/W` gemeinsam geaendert. `a_j`, `w`,
  A16, eta und Y paarweise pro Alpha-Profil fest; `mu_+`/Masse inaktiv.
- `1/3`: ordinary-floor-Ausgabe `(14,9,13,7)`, direkte Bandbreite
  `(2459,-10,6)`. `1/5`: `(14,10,1)`, aber reeller N4-Wert oberhalb der
  Strukturkappe; Sattigungsgrenze, keine N4-/Transferfortsetzung erfunden.
- Frische Box `(14,19,26,25)`; je Zelle 1239 Tripel und 9231 ganze Tupel.
  Keine exakte Loesung mit direkten nichtkollabierten Gates. Enge
  vertragliche Realdiagnose und zusaetzlicher Bereich bis `N4<N3` getrennt
  ausgeschlossen; (107b), ordinary floor und Quellen-TRC bleiben getrennt.
- 15 neue Tests,331 insgesamt; alte12 Ergebnischecks sowie Existenz-,
  Transport-, Rekurrenz- und Registerchecks bestanden. FIND-045:45
  Befundgruppen, nicht45 Fehler. Alte
  Profile/Rechner/Snapshots historisch erhalten; keine Masse/Gesamtwiderlegung.
- Bericht `06_docs/DECAY_SENSITIVITY_2026-09-06.md`, Scope
  `03_notes/DECAY_SENSITIVITY_SCOPE_2026-09-06.md`, Plancheckpoint `3a3ad73`.
  Weiter: gedruckte Buch-Sattigungsregel im erreichten z3-Zweig anwenden
  und Gleichungserhalt separat pruefen, ohne A-/Y-/Restfit.

## 2026-09-06 - Vierunddreissigste Etappe: xi-Ursprung und Selektorgrenze

- H003 M14 definiert Fibonacci als Auswahlklasse; H004248-251 gewinnt
  unter F-/Selektorannahmen korrekt xi und die Identitaet mit5. Kein
  unbegruendeter Zahlenwert, aber keine ausformulierte Feldherleitung.
- II275: positiver X/Y=xi^2-Anschluss. II324: Sigma darf denselben
  Selektor gerade nicht voraussetzen, A!=lnxi. II325 bleibt Heuristik;
  grosser Metronindex und kleiner Teiler z sind verschiedene Rollen.
- Eigene Rekurrenzpraezisierung fuer alle positiven Starts: exakte
  Fehlerform und uniforme rationale Huelle. q22=x23/x22 rundet stets
  auf1.61803399; keine physikalische Index-/Fehlerbudgetzuordnung.
- Reduzierter skalarer2^n-Zeuge trennt Exponentialform und Selektor;
  goldene Identitaet plus Teilerbedingungen erlaubt weiterz3 undz5.
- 12 neue Tests,316 insgesamt,480 unabhaengigeKontrollen wiederholt;
  alte12Snapshotchecks undZertifikate erhalten. Drei interneReviews,
  FIND-044:44Befundgruppen,nicht44Fehler. Keine A-/Massenvariation.
- Bericht `06_docs/XI_ORIGIN_2026-09-06.md`, Plancheckpoint `38377a7`.
  Weiter: eigene A-Sensitivitaet erst nach fixiertem beidseitigem Vertrag.

## 2026-09-06 - Dreiunddreissigste Etappe: Externnormierung und Fehleranschluss

- H004 175-179 und 322-330: Nullpunkt- und Geruestnormierung explizit
  rekonstruiert; leeren Zustand, Geruest und Resonanzgrundordnung getrennt.
- A(1)=1/3 wird auf S. 325 explizit heuristisch aus z=5 motiviert. Die
  Teilerbedingungen lassen zuvor z=3,5; (96b)-Rueckverweis gezielt offen.
- Keine quantitative r-/nu-/N4- und Feldamplituden-/Fehlerbruecke im
  geprueften Anschluss gefunden; alte skalare Asymptote nicht neu gezaehlt.
- Eigene Dreipunktidentitaet h(N4)-w*h(1)+(w-1)*h(0); konstantes rohes h
  verschwindet, identische Argumente sind korreliert. w-Intervall rational
  zertifiziert, aber kein physikalisches Fehlerbudget daraus erfunden.
- Uniforme Korrektur kleiner als alte Luecke waere ausreichend; grosse
  Fehlerhuelle beweist keine Loesung. Alte N4<=25-Box nicht ungeprueft
  nach W-Aenderung verwenden. FIND-042 bleibt bedingt gueltig.
- 16 neue Tests, 304 insgesamt; 12 alte Checks, alter Quellen-/Existenzcheck,
  neuer Transportcheck. Drei Reviews; Root wiederholt 179 rationale
  Kontrollen und unabhaengige Et32-Kette samt w. FIND-043: 43 Gruppen.
- Bericht `06_docs/EXTERNAL_APPROXIMATION_2026-09-06.md`, Plan `3185574`.
  Keine neue Masse, keine A-/Y9-/Restwahl, alte Profile und 49 CSV erhalten.

## 2026-09-06 - Zweiunddreissigste Etappe: gekoppelte Nicht-Existenz

- Historische Nutzerfrage gesichert: bewusst offeneF_im/110d-Deduktion,
  aber kein Beleg fuer Autorenwissen oder Lebensendstand der107-Frage.
- UnveraenderteBuchprofile,exakte108 plusdirekteungewichtete107-Gates:
  fuenferschoepfendeFaelle schliessen alleIntegerbesetzungen aus. Nurzwei
  Gatesnoetig,N4sogarreell>=0. KeinegreedyReparaturoderbestpassendeBesetzung.
- Budget/Strukturbeweis gibtfiniteObermenge; Fraction-Machin/Taylor/isqrt
  zertifiziertInputs. GrobeMarge7/5000; unabhaengigenger abs(T-W)>=.057144067635.
  KeinMassenfehler,keineGesamtwiderlegung/Autorenkorrektur.
- H004322kennzeichnetExternzoneals79b/79c-Naeherung. NaechsterengerAuftrag:
  gemeinsameFehler-/NormierungskettezumReferenzterming/W,nichtnurlinkeSeite.
- DreiReviews,RootwiederholtbeideCodebloecke,16neueTests/288gesamt,
  12alteSnapshotchecksplusneuerZertifikatscheck. AlteRechnungen/49CSVerhalten.
  FIND-042,42Gruppennicht42Fehler; Planb56a0af,Rechner851f7da.
  Bericht06_docs/COUPLED_EXISTENCE_2026-09-06.md.

## 2026-09-06 - Einunddreissigste Etappe: Strukturfehlerbehandlung

- Buch nennt Kollaps bei beta=0, Zone4-Kappe und k2/W5<0-Transfer3->4;
  kein belegter Reparaturpfad fuer FIND-040 beta3=-10. 107-Verweis ist
  keine implementierte gekoppelte Neuwahl; keine allgemeine G/delta-Umdefinition.
- H015 GSTRUC/Caller statisch: kein107-Gate; Sonderzweig W4>1 liest
  IK4-Vorbestand. NurlokaleDatenflussaussage,keineGarbage-/Autorenbehauptung.
- H010C/Pascal integerisieren zuvorLog, warnen dann beiW4>1 ohneSperre.
  K3-NACHwert,eineStufe,keine Buchkappe/Loop/aktuellen107-Gates.
- GLIMIT hat gewichtete Grenzalgebra,keinen Einzelzustandsfilter.
  Eigene exakte Gegenbeispiele trennen obereGrenzen undZustandszulaessigkeit.
- DreiReviews,36eigeneReviewchecks erneut,achtneueTests/272gesamt,
  12Rechenchecks. FIND-041,41Gruppen; keineMasse/F_S/Y9-Wahl,alte49CSVerhalten.
  Checkpoints ec5e5a9/0118ae9; Bericht STRUCTURE_HANDLING_2026-09-06.md.
- NaechsterAuftrag eigene gekoppelte Existenzpruefung unterfixenBuchinputs,
  erstvollstaendigeGrenzen undGenauigkeitsvertrag;keineErsatzbesetzungperFit.

## 2026-09-06 - Dreissigste Etappe: Buch-Pseudosingulett und direkter Strukturkonflikt

- H004-Eingaben vor Rechnung in05a0bab fixiert: Buch105/Y3=1 und separat
  Druckalpha; Buch-q,k-Indizes, xi,98c,A16/Y9=1, Q_j und linearerW-Pfad.
- N=0 nicht n_j=0; aktiver Kanal liefert in beiden Profilen N=(14,9,13,7).
  Direkte ungewichtete107/107a prueft81>91: beta3=-10, kein Kollapsrand.
- Spaetere107b-Gewichtung separat; positive108-Reste nicht als Massenfehler.
  NurN3-Senken bei festen Vorstufen kann Struktur und exakte108 nicht retten.
- Neuer gebundener Rechner/Tests/Snapshot in4213148; alte Rechner/Inputs/
  Snapshots/49CSV erhalten. Plan2d53bfc. VierReviews von dreiAgenten,
  unabhaengige Numerik/1773Strukturchecks vonRoot erneut ausgefuehrt.
- 17neueTests,264gesamt,12Rechenchecks; FIND-040,40Gruppen,nicht40Fehler.
  Bericht `06_docs/BOOK_PSEUDOSINGLET_2026-09-06.md`; keine Masse/Fitwahl.
- Naechster Auftrag: Buch/historische GSTRUC auf explizite Behandlung von
  Strukturverletzungen pruefen, statisch und versionsgetrennt.

## 2026-09-06 - Neunundzwanzigste Etappe: Buch-Auswahl und A16-Rueckschluss

- H004340-342 samt107/107a/107b/108 visuell rekonstruiert; Vorwaertskette
  W1->N_(j), TRC-Ausnahme, Kappe und alter Ersttransferwert unterschieden.
- Wiederholungssumme nur deklarierte Lesart; Rohwertkappe/Nichtnegativitaet
  und beta4-/Kollapsanschluss nicht als vollstaendigen Solver geglaettet.
- Feste Restgleichung wird durch Floor/Saettigung/Transfer nicht allgemein
  erhalten. Transferrest ist streng negativ, unabhaengig von Summenlesart.
- A16-Auswahl liefert bedingte Intervalle; zwei synthetische Eingaben mit
  gleichem Tupel belegt. Keine vollstaendigen Heim-Gegenloesungen oder Masse.
- H006/H015 separat verglichen: Buch genauer, kein rueckwirkendes Erratum.
- Drei interne Reviews, Root37rationaleZertifikate erneut;13neueTests,
  247gesamt,elfalteChecks und Quellhashes bestanden. FIND-039,39Gruppen.
  Alte Rechner/Inputs/Snapshots/49CSV erhalten. Plancheckpoint4da02b3.
- Naechster Einzelauftrag: rein buchinterner N0-Pseudosingulett-Vertrag;
  dann nur bei geschlossenen Inputs Auswahl/Struktur/Rest pruefen.

## 2026-09-06 - Achtundzwanzigste Etappe: F16-Bestimmtheit

- H004330-335 Bedingungen statt nur Symbolen gelesen: mu-Ursprung,
  endlicher reeller Grenzwert, Spinorrolle; kein explizites F16-Randwertproblem.
- 98/98a/101a/101b/105a liefern Konfigurationen/Parameter, keine F16-Dynamik.
  Einfuehrung2-3 nennt Deduktion offen;110d340 fasst109b/110c zusammen.
- Geruestschalter kalibriert A16 nicht. Eigene skalare Folgen beweisen
  nur reduzierte Nicht-Eindeutigkeit/fehlende uniforme Rate; keine Heim-Loesungen.
- Positive bedingte108-Inversion bei unabhaengigenT108,g,d,f; ansonsten
  Kopplung offen. Heuristische Formel mitfestemY9 bleibt berechenbar.
- Drei interneReviews,Root52exakteChecks erneut;10neueTests,234gesamt,
  elf alteChecks. FIND-038; alteRechner/Inputs/Snapshots/49CSV erhalten.
- Plancheckpointc153e02. Naechster Einzelauftrag Buch340-342Exhaustion,
  getrennt vonH006/H015, keineMasse/Y9-Anpassung oder blindeF16-Suche.

## 2026-09-06 - Siebenundzwanzigste Etappe: A16-Herkunft

- H015-GINIT/PDF21 belegt /(5eta), H004335/PDF341 zusaetzlich Y9 am
  gesamten A16-Ausdruck. H010 bestaetigt die lokale Klammerung statisch.
- Buch330-335: F16-Spinorrolle und Grenzwert A16 angeschlossen; konkrete
  Koeffizienten nach eigener Aussage heuristisch aus Grundzustandsdaten,
  keine explizite F_im/A_im-Herleitung. Zahlen5/6 und Basis hier nicht deduziert.
- Y_k=1 nur fuer Tabellenanhang (Druck1/PDF12), kein Fehlerbalken/Fitauftrag.
- Drei Reviews, eigene exakte P/L-/Y9-Algebra, beide Reviewbloecke erneut
  ausgefuehrt. Zehn neue Tests,224gesamt; elf alte Snapshotchecks und Register.
- FIND-037,37Befundgruppen; alte Rechner/Inputs/Snapshots/49CSV-Zeilen erhalten.
  Plancheckpointf26321a. Naechster Auftrag F16/A16-Bestimmtheit aus expliziten
  Quellenbedingungen, keine neue Masse oder Auswahl nach kleinerem Rest.

## 2026-09-06 - Sechsundzwanzigste Etappe: quellengebundene Myon-Auswahl

- H006x3-Komponenten: beide x-Indizes geben exakt qx=-1; Pseudosingulett-
  Identifikation nicht als physikalische Herleitung ausgegeben.
- W=g(1+d*A16) nach regularem w1/w2-Quellenanschluss; explizitN0/f0.
- Vorab3x2x2Profile: alle(b),K1..3=(14,9,3); A16-NennerproduktK4=0,
  LinkassoziationK4=1. Rest nachfloor in beiden positiv; keine Masse.
- NeueRechnung/Input/Snapshot und drei Reviews; Root80/120 und unabhaengig
  120/160 stabil. 252FeldergegenRoot<1e-115,keinIntervallzertifikat.
- 15neueTests,214gesamt,elfSnapshot-/jeweiligeQuellchecks undRegistercheck.
  FIND-036,jetzt36Befundgruppen. AlteRechner/Inputs/Snapshots/49Normalisierungen
  unveraendert. QuellenideenHeim,eigeneRekonstruktion/Sensitivitaet getrennt.
- Plancheckpointd960144. NaechsterAuftrag A16-Fassungs-/Herleitungsanschluss:
  H010 hat explizit /(5eta); fotografierteH015-Stelle/Buchanker suchen.
  Noch keine Masse und kein Lesartwechsel nach kleinerem Rest.

## 2026-09-06 - Fuenfundzwanzigste Etappe: K4/W4-Auswahl

- H006p9 und H015 PDF42/Blatt6 visuell geprueft: Sonderfaelle und
  Ganzzahlvermerk in beiden Quellen, K3-Vor-/Nachwert nicht explizit benannt.
- Unter alpha3>0 und festem W3/a: endliche Nullrest-Saettigung ist nicht
  exakt; Logwert vor Abschneiden exakt, danach Rest mit bewiesenen Schranken;
  W4>1 hat kein nichtnegatives K3/K4-Paar mit ganzzahligem K3 bei gleichem W3.
- Zaehl-/Endlichkeitsmotivation belegt, diskrete Ersatzinterpretation
  nicht pauschal widerlegt. Eigene synthetische Zeugen, kein Teilchenmassenfehler.
- FIND-035 als ein bedingter Befund, jetzt 35 Gruppen. Drei Gegenreviews,
  Root-Originalseiten/Algebra/Testcode; 14 neue Tests, 199 insgesamt,
  zehn alte Snapshot-/Quellchecks und Registerintegritaet bestanden.
- Plancheckpoint28a9edc; alte Rechner/Inputs/Snapshots und Normalisierungen
  unveraendert. Naechster vorab benannter Kandidat: H006x3/mu-,N0,
  Eingabe-/W-/Auswahlvertrag ohne Masse, H006S3/(III) als Komponentenanker.

## 2026-09-06 - Vierundzwanzigste Etappe: Verstaendnis- und Versionsbilanz

- Etappen16-23 in UNDERSTANDING_BALANCE_STAGE24_2026-09-06.md zusammengefuehrt:
  lokaler Rechenanschluss, Formbelege und physikalische Herleitung getrennt.
- Drei BALANCE24*-Reviews: begrenzte Fassungsbruecken, alle34Befunde einmal,
  Voraussetzungen und ein konkreter Folgeauftrag. Alte Etappe15 sichtbar
  ergaenzt, nicht ueberschrieben; Zuschreibungsgrundsatz angewendet.
- H006-N0-Basisfall bedingt geschlossen, H010-alpha3-Quellenanschluss gefunden,
  H006XIV lokalisiert. Keine gemeinsame Gesamtfassung oder neue Widerlegung.
- Zehn alte Rechen-/Quellchecks und185Tests erneut bestanden; Register-
  und Tabellenintegritaet bestaetigt. Alte Rechner/Inputs/Tests/Snapshots,
  FINDING_REGISTER und49Normalisierungen unveraendert. Keine neue Rechnung.
- Plancheckpoint7d60d4b. Naechster Auftrag: H006p9-K4/W4-Faelle samt
  Ganzzahlregel auf Gleichungserhalt, Rest und Strukturbedingungen pruefen;
  H015PDF42 separat vergleichen. Noch keine weitere Teilchenmasse.

## 2026-09-06 - Dreiundzwanzigste Etappe: historische Exponenten

- H015-Typoskript zeigt gruppierte Auswahl-/N0-Exponenten, passende
  Wiederholungen und den zugehoerigen Logarithmusschritt. In der kleinen
  H006-Kette weicht nur XIV ab; XXVII/XXIX hochaufgeloest nachgeprueft.
- FIND-027 eingegrenzt: Darstellungsbefund der IGW-Wiedergabe, nicht
  pauschal der Heim-Urschrift zuzuschreiben. Datum/Signaturabbildung
  ersetzt keine gesicherte Ueberlieferung; konkrete Fehlerursache offen.
- Exakt A-B=(2Q4-n4)/(3Q4), Sondergleichheit n4=2Q4; B passt zur
  Logumkehrung. Keine neue Teilchenmasse oder Korrektur alter Profile.
- Drei Reviews, Root-Vollseiten/Detailkontrolle, unabhaengiger Code erneut
  ausgefuehrt. Sieben neue Tests, 185 insgesamt, zehn alte Rechenchecks.
  Weiterhin 34 Befundgruppen, alte Inputs/Snapshots/Normalisierungen erhalten.
- Quellen-/Zuschreibungsgrundsatz nach Nutzerwunsch dauerhaft festgehalten.
  Plancheckpoint125da3a. Naechster Schritt: Verstaendnisbilanz Etappen16-23.

## 2026-09-06 - Zweiundzwanzigste Etappe: gekoppelte Potentiale und Kanaele

- H004(98) liefert eine gekoppelte normierteKurve fuer genauvierH/G-Paare.
  Bei festenq,k,Radius undepsilon keine freieVariation dieserSkalarwerte.
- Gemeinsame ungewichteteH-Startkurve scheitert ans0=0 vs1, gewichteter
  A1-Zielwert liegt ausserhalbroherU-Kurve. NurZusatzlesart ausgeschlossen:
  Quelle setzt getrennteGrenzen, p-Zonenanteil, Abklingen undW-Komponentenwechsel.
- Gekoppelte endlicheSpruenge exakt; zwei synthetischeH-Pfade mitgleichen
  Endkomponenten ergeben16800/21659 vs98000/123261. KeineQuellenpfade/Massen.
- DreiReviews,RootVollseiten undseparaterFraction-Gegencode. ZehnneueTests,
  178gesamt undzehnalteRechen-/Quellchecks bestanden. FIND-034 offeneFrage,
  nun34Befundgruppen,keine34Fehler. Plan79cf5d0;alteProfile/Snapshots erhalten.
- H/G-Verstaendnisgrenze konkret dokumentiert; neuePfadrechnung brauchtneuenBeleg.
  Naechster vorgemerkterTextvergleich:H015PDF39/41 gegenH006XIV/XXVI.

## 2026-09-06 - Einundzwanzigste Etappe: Skalierung versus innerer Shift

- M7-innerer Exponentialshift phi-delta_e phi quellenseitig bestaetigt;
  keine Herleitung seiner Gleichheit mit a*delta auf nichtlinearen Folgen.
  Exakter3/2vs2-Zeuge und small-a-Grenze trennen Identitaet und Genauigkeit.
- H004II273 behaelt unskaliertes delta anH/G/X, delta_e anPotentialen.
  Ein gemeinsames Argumentgitter bleibt unbewiesen. Kleinesx nichtgrossesX.
- Eigene bedingte positive RekurrenzHn/Hprev=1/(1-S_H) mitganzemLogrest;
  log-additiver Grundansatz waere anderesModell, keine eingesetzteReparatur.
- GleicheEndpunkte-Zeuge16/9vs12/7; X-only-Reste mit verschiedenenVorzeichen.
  Keine tatsaechlichen Potentialpfade oder Massenfehler daraus erschlossen.
- DreiReviews,Root-Bildkontrolle und Gegenrechnung:10Felder80/120Stellen,
  max.rel.Differenz2.550612081569e-80.10neueTests,168gesamt undzehnalte
  Rechen-/Quellchecks bestanden. FIND-033/33Befundgruppen. Plan94a049c.
- AlteProfile/Snapshots/49CSV-Zeilen unveraendert. NaechsterAnker:(98)-
  Potentialpfade und gemeinsame Parametrisierung bei festemk.

## 2026-09-06 - Zwanzigste Etappe: metronische Integration

- H003 M2/M2a liefert exakt die H004-lnY-Randstruktur mit z-1; untere
  Potentialgrenzen erfordern korrekten Nachfolgerindex, im Text unindiziert.
- M7 ist ausdruecklich approximativ. Unter unskaliertem M2 hat die
  Fibonacci-X-Folge bleibenden relativen Sprung; grosses z begruendet den
  Austausch deltaX/X gegen delta lnX nicht. FIND-032 ist bedingter Konflikt,
  kein berechneter Massenfehler oder Widerspruch jeder Operatorlesart.
- Vier Potentialquotienten aus(98) und gesetzten Endwerten algebraisch
  bestaetigt; A/B-Auswahl und Genauigkeit dadurch nicht hergeleitet.
- Exakte Restform E(r), signierte Schranken und gewichtete Fehlerbilanz;
  Skalierung und echter Argumentshift getrennt. Voller H/G-Rest noch offen.
- Zwei Quellenreviews und Mathematikreview, Root-Vollseiten/Gegencode;
  13Felder80/120Stellen max.rel.Differenz3.072074353802e-80. 14 neue Tests,
  158gesamt und zehn alte Snapshot-/Quellchecks bestanden.32Befundgruppen.
- Plancheckpoint2b12a48; alte Rechner/Inputs/Snapshots/49CSV-Zeilen erhalten.
  Naechster Schritt: delta/delta_e-Pfad und tatsaechliche relative Spruenge.

## 2026-09-06 - Neunzehnte Etappe: Bestimmtheit der alpha3-Koeffizienten

- H004271-275 quellengetreu in Ansatz, gesetzte Potentialgrenzen, Integration
  und freie empirische A/B-Wahl zerlegt. Kein Vollwerk-Nichtexistenzbeweis.
- Eigene Verschiebungen A3/B3+1 erhalten gepruefte Minimalbedingungen
  und sogar fuehrende d->1-Grenzterme, aendern aber H/G. Separate rationale
  Ankerfamilie demonstriert beschraenkte Information eines Einzelwerts.
- Ausreichende unabhaengige Bedingungen koennen diese Freiheit beseitigen;
  keine pauschale Unbestimmbarkeits- oder Sieben-Fitparameterbehauptung.
- C_k=2^(k-2) dagegen bedingt eindeutig aus vorgegebenem Sigma-Anschluss.
- Zwei Quellen-/Mathematikreviews, unabhaengiger389-Kontrollblock von Root
  erneut ausgefuehrt. Elf neue Tests,144 insgesamt; zehn alte Rechenchecks,
  Quellhashes und Registervalidator bestanden. FIND-031/31 Befundgruppen.
- Alte Rechner/Inputs/Snapshots und49 Normalisierungszeilen erhalten.
  Naechster enger Schritt: metronische Integrationsregel und konkrete
  Potentialverhaeltnisse aus(98), kein neuer Fit und keine Fremdausfuehrung.

## 2026-09-06 - Achtzehnte Etappe: Herkunft der alpha3-Terme

- H004II275/278(98c) traegt beide H010-Formbereiche. H/G-Korrekturen
  getrennt von gleichnamigen KGH-Massenpolynomen; alpha3=f-qF nachvollzogen.
- Buch nennt spekulativen Potentialschritt und empirische A/B-Wahl fuer
  Elektron/Proton. Letzte gewoehnliche Exponentialumformung korrekt,
  aber keine abgeschlossene Erstprinzipien-Herleitung oder unabh. Vorhersage.
- Neu archivierter H015-Fotoscan: GBASEPDF22, ISN0021/00003710-00003713
  zeigt beide H010-Terme, datierte Kopfzeilen1982; keine Fremdausfuehrung.
  Daher kein erstmals spaeter Pascal/C-Eingriff. H006-Abweichungsursache offen.
- H013/H014 neue N3-Form zu H007B8 lokal verbunden, nicht mit altem xi-Term fusioniert.
- Zwei Quellenagenten/drei Reviews, Root-Gegenlesung, sechs neue exakte Tests.
  Zehn Rechenchecks, Quellhashes, 133 Tests und Registervalidator bestanden.
  FIND-030, nun 30 Befundgruppen/keine 30 Fehler; alte Rechner/Inputs/Snapshots erhalten.
- Naechste konkrete Frage: Tragfaehigkeit der Potential-/Variationsannahmen
  und Bestimmtheit empirischer A/B-Wahl. Originalnaehe-Exponentenanker
  H015PDF39/41 separat vorgemerkt, nicht vorzeitig als Erratum behandelt.

## 2026-09-06 - Siebzehnte Etappe: H006/H010-Elektronvergleich

- Formel-/Konstanten-/Rundungsreviews getrennt, keine fremden Programme ausgefuehrt.
- Zwei aktive alpha3-Unterschiede: Potenzklammer und Wurzelfaktor; KGH/Phi/mu
  im N0-Fall formgleich. H010 setzt nacktes Alpha als Eingabe, nicht als Herleitung.
- 64 vorab festgelegte Gegenfaktorzellen plus alternative H006-Wurzellesart;
  alte Rechnung unveraendert. Vorab-Vertrag ca9abb1, Plan f6d7598 gepusht.
- Eigener H010-Endpunkt0.510998846703200... MeV/c^2 reproduziert gespeicherte
  Ausgabe innerhalb Druckauflösung; C0.62-Banner/C0.66-Dateigrenze bleibt.
- Gegen H006 +0.3454876 Prozent, Potenz dominiert beide geprueften Ketten.
  Beitraege wegen Wechselwirkungen reihenfolgeabhaengig, kein kausaler Prozentfit.
- Separater n4=-1-Schritt passt zum archivierten Pascal0.61-Wert; keine
  bitgenaue Laufbehauptung oder allgemeine Rechtfertigung der Code-Offsets.
- Unabhaengige Machin-/Reihen-/Newtonrechnung: 65 Zellen mal21 Felder,
  drei Vergleichsgruppen; Root hat alle drei eigenen Reviewbloecke ausgefuehrt.
- Zehn Rechenchecks, Quellhashes und127 Tests bestanden; 16 neue Tests.
  Register29 Befundgruppen, keine29 Fehler; Normalisierungs-CSV49 unveraendert.
- Naechster enger Auftrag: Herkunft/Herleitung der zwei alpha3-Terme;
  konkrete Spur H010(3-5) und selbstberichtetes Formelblattdatum17.9.1978.
  Keine breite moderne Widerlegungsrecherche oder neue Hardware noetig.

## 2026-09-06 – Etappen 9 bis 16

Am 14. Dezember 2026 aus den damaligen Berichten ergänzt. Die
Commit-Kürzel verweisen auf die [Entwicklung vor der Zusammenführung](https://github.com/DASAElektronik/Heim_Theorie/pull/2/commits).

| Etappe | Bericht | Ergebnis und offene Frage | Commit |
|---:|---|---|---|
| 9 | [Exponentieller Verlauf](../06_docs/EXPONENTIAL_CONTEXT_2026-09-06.md) | Für a > λ > 0 ergibt das skalare Modell bei großen Abständen die Abklingrate a − λ. Die Wahl dieses Bereichs bleibt offen. | `342841a` |
| 10 | [Definition von η₂₂](../06_docs/ETA22_CONTEXT_2026-09-06.md) | Die Definition ergibt gerundet 0,84242385. Ob ein Zustand zulässig ist, erfordert eine eigene Prüfung. | `e50cab8` |
| 11 | [Auswahl des Δ⁺⁺](../06_docs/DELTA_SELECTION_2026-09-06.md) | Band II führt das Paar (2, 2) auf. Die dort gedruckte Schranke schließt es aus. | `94c55a0` |
| 12 | [Verwendung von η₂₂](../06_docs/ETA22_ROLES_2026-09-06.md) | In B55 verschwindet der Beitrag für q = 0 und 2. B47 und B59 verwenden den Faktor in anderen Zusammenhängen. | `bf96741` |
| 13 | [Selbstkopplung und Masse](../06_docs/PHI_U_BRIDGE_2026-09-06.md) | Das Typoskript ergänzt den Ausdruck im Abschnitt über die Existenzzeiten. Wie die empirisch bestimmten Größen aus den Grundannahmen folgen, bleibt offen. | `e2f9cfe` |
| 14 | [Spin und Anregung](../06_docs/GAMMA_QN_2026-09-06.md) | Heim unterscheidet stufenweise Anregungen und den Übergang in einem Schritt. Für die Spinänderung bleibt eine Näherung nötig. | `bfdb806` |
| 15 | [Erste Bilanz](../06_docs/UNDERSTANDING_BALANCE_2026-09-06.md) | Die Bilanz ordnet die bisherigen Herleitungen und offenen Fragen. Die damalige Lesefrage zu v und ν klärt Etappe 16. | `7a00e46` |
| 16 | [Elektron im Grundzustand](../06_docs/N0_ELECTRON_2026-09-06.md) | Für die vorgegebene Elektronenkomponente ergibt die Auswahl (3, 3, 2, 1). Die allgemeine Zustandswahl bleibt offen. | `99a2efa` |

## 2026-09-06 - Achte Etappe: Konfiguration und Zusammenhangskarte

- Nutzer betont Gesamtzusammenhang vor Urteil. Neue Zusammenhangskarte mit
  Quellverbindungen, Status und konkreten Anlaessen fuer erneute Pruefung.
- q-Ganzzahligkeit I244 lokalisiert; k-Konfiguration II263/264, moeglicher
  Ansatz L*Delta=k/L4 und bedingter Anschluss an eta_qk rekonstruiert.
- II268/269: gedruckte V/Q-Richtung widerspricht vorheriger F/G-Bedingung;
  nachfolgende eta-Schranke hat umgekehrte Richtung und anderen Term.
  Zusammenhaengender lokaler Knoten, keine eindeutige Autorenkorrektur.
- Q2=sqrt(eta) ohne q nach 3 Lesern/500dpi gesichert; eigene Fehllesung verworfen.
- Neue Grenzrechnung: u2=1.963489... nicht 2..3; vier positive (q,k)-Paare.
  Andere gedruckte Bereiche und globale Maxima k2/q3 bleiben; q>=5 rational bewiesen.
- Beide Buch-Alpha-Paare bleiben erlaubt. 1989 B59 verwendet wirklich eta22,
  Anwendbarkeit der Buchregel/realer Zustandsstatus aber ungeklaert; keine Vermischung.
- Neuer isolierter Rechner, Snapshot und 9 Tests; 86 gesamt. 1057 Zahlen/Bool-Felder
  unabhaengig geprueft. Alte 6 Rechner/Inputs/Snapshots unveraendert, alle 7 Checks OK.
- Drei Reviews und Berichts-/Registergegenlesung abgeschlossen; Zweig-/Rundungs-
  wortlaut praezisiert. Register16 Befundgruppen; NORM48/46 resolved/2 blocked.
- Plan3abd70c und gepruefter Checkpoint033617d gepusht. Abschlusscommit:
  `Complete configuration audit and context-first research handoff`.
- Naechster Block: (79)/(79a), Exponentialnaeherung, F/G-Potentialzuordnung;
  konkrete Querverbindung weiterverfolgen. Moderne Bewertung weiter zurueckgestellt.

## 2026-09-06 - Siebte Etappe: zyklischer Fluss und Befundregister

- (75)/(76)/(76a,b), II157-162 und172-174 visuell rekonstruiert:
  zyklische Zustandsrueckkehr, Frequenz eta, lambda=w_f/eta als Aggregatdiameter.
  Zustands-A/C, Integrations-A, Korrelations-C und Matrix-C getrennt.
- Positive Teilbruecke: H-Stabilitaet II300 -> w=c fuer Im(Y); allgemeiner
  Fluss II173/174 -> w_f=w. Bei gleicher Objektzuordnung bedingt w_f=c.
  H-Wellenobjekt, Phasengeschwindigkeit und Moden-/Kreiszuordnung bleiben offen.
- Proportionalitaet m*lambda=const liefert allein keine absolute Normierung;
  Heim nennt mc*lambda=h hier selbst empirisch. Kein Verschweigen behauptet.
- C/Y3-Kette erneut samt Querverweisen geprueft: A bei festen Endwerten
  gebunden; A=4C separate physikalische Setzung. C=P und Y3=1 sind berechenbar,
  keine gefundene unabhaengige Begruendung. Manuskriptversion nicht vermischt.
-13 Befundgruppen mit Quellen, Praemissen, Reichweite, Nichtfolgerungen
  und Nachweisen; enthaelt auch positive Befunde, keine13 Fehler.
  Lokale negative Befunde erhalten, kein Gesamturteil und kein Allfehleranspruch.
- Neuer reiner Metadatenvalidator+8 Tests,77 insgesamt. Alle sechs bisherigen
  Rechner/Inputs/Snapshots unveraendert und erfolgreich reproduziert/gehasht.
  Normalisierungsregister weiter47:45 resolved,2 alte Massenblocker.
- Drei Reviews fertig; rootseitige Sichtung und Register-/Berichtsgegenlesung
  abgeschlossen. Bibliografische Auflagenangabe in neuer Review korrigiert.
- Bericht `06_docs/CYCLIC_FLOW_AND_FINDINGS_2026-09-06.md`;
  Plan6db53b5 und gepruefter Quellen-/Registercheckpoint5199680 gepusht.
  Abschlusscommit: `Complete reviewed cyclic flow audit and continuity handoff`.
- Naechster begrenzter Block: L*Delta=k und Auswahl(98a), q/k-Konfigurationen.
  Keine neue moderne Widerlegungsrecherche und keine Hardwarearbeit jetzt.

## 2026-09-06 - Sechste Etappe: explizite Wellen-Schliessung

- Nutzer erlaubt begruendete Ergaenzungen und offene negative Ergebnisse;
  lokale Fehler, Unterbestimmtheit und Gesamtwiderlegung bleiben getrennt.
- H-Quellensuche: lambda=2*pi*r gesetzt, stehend/Kugeloberflaeche/s-Niveau;
  kein dort ausgeschriebenes Ring-Eigenproblem. Neuer Kontext II161, (76).
- Eigener skalarer periodischer Ring vollstaendig hergeleitet: ganzzahlige
  Moden, Nullmode, keine automatische N1-/Radius-/Dynamikbestimmung.
- Historische Phasenreferenz deBroglie1929 visuell geprueft/gehasht, M005.
  Gleiche Welle/Energie/Impuls verlangt bedingt zeta=1/beta, nicht zeta=1.
- Neuer Rechner K=N*zeta*f*s: ungefittete N1/2/3-Vorwaertsdiagnosen und
  getrennte Phase-Ersetzung; keine konsistente neue Atomtheorie behauptet.
- MS/Buch-Ak unterscheiden sich durch eta^+1 gegen eta^-1/2; keine
  Fassungsidentitaet. A=4C bleibt modal (Integrationsfreiheit vs vier Zonen).
  Eigene effektive rho*Y3-Diagnose nur fuer das festgehaltene Buchprofil.
- Energieordnungs-Konflikt schon in MS1981 p4 belegt; keine stille Reparatur.
- Drei Reviews abgeschlossen, 69 Tests, 192 zusaetzliche rationale
  Gegenrechnungen. Zwei Randfaelle des neuen Rechners lokal behoben und
  mit exakten Domaenen-/Doppelwurzelregressionen geprueft.
- Alte fuenf Rechner/Inputs/Snapshots unveraendert. Register47:45 resolved,
  2 historische Massenblocker. Plan7e69b13, Checkpointe88f000 gepusht.
  Abschlusscommit: `Complete wave closure findings and reproducible handoff`.
- Naechster Einstieg: zyklischer Fluss/Eigenfrequenz (76) und Bruecke zur
  H-Welle, danach C/Y3-Schliessung. Keine moderne Widerlegungsliteratur jetzt.

## 2026-09-06 - Fuenfte Etappe: Heims Warum und Invarianz

- Eigene Motivation auf II276/277 gefunden: bekannte Alpha'-Abweichung,
  als richtig angenommener Ladungswert, Bindungs-Internstruktur als Ursache;
  Quantendualismus motiviert die Elektronen-Kreiswelle.
- Zusaetzlicher Autorenfund: datiertes/unterzeichnetes Manuskript1981,
  Magnetfeld und Drehimpulsdichte, p1-5 mit derselben Kernkette. H011/H012
  aufgenommen, URLs/Hashes/Pruefumfang dauerhaft dokumentiert. Kein
  verifizierter Journalstatus, keine lueckenlose Nachlassrecherche.
- Manuskript p5: A=4C mit freier Integrationskonstante, Y statt Buch-Y3;
  Versionen nicht gleichgesetzt, kein stiller Austausch von Recheninputs.
- A_-/pc-Quellenkette rekonstruiert. Motivation ist nicht Herleitung des
  konkreten Wellenproblems, der Energiearbeitszuordnung oder Meridianregel.
- Exakte Fraction-Diagnosen trennen Skalar von Gleichungsform; passive
  Boosts und simultaner statischer Kreis -> Ellipse mit strikten Schranken.
- Neuer lokaler Matrixkonflikt I21/PDF29 unter gewoehnlicher komplexer
  Trigonometrie; Vergleich I56/PDF63 ist Kontexthinweis, kein Erratum.
  Eigene Variante EC-MATRIX-01 getrennt, Original unveraendert.
-12 neue Tests,56 insgesamt; unabhaengige Quellen-, Such- und Mathematik-
  reviews abgeschlossen. Register46:44 resolved,2 historische Massenblocker.
- Alte vier Rechner/Snapshots unveraendert. Plan cd5cd0b und Checkpoint
  b34ba7d gepusht; Abschlusscommit-Nachricht:
  `Complete reviewed author rationale and invariance findings`.
- Naechste begrenzte Einheit: H-Wellenproblem/Randbedingungen und
  Versionsunterschied A=4C nachvollziehen. Moderne Gegenbelege spaeter.

## 2026-09-06 - Vierte Etappe: Energie-/Wellenlaengenbegriffe

- Quellanker fuer E=pc, Transversalmasse und drei Wellenkontexte visuell
  gesichert. Bedeutungen/Modellidentifikationen von Folgerungen getrennt.
- pc ist nicht die konventionelle Bewegungsenergie T; im kleinen Buchzweig
  pc/T=274.068273..., h/p relativ zu h/(mc)=137.035960995... . Alles bedingt,
  ohne Messwerte und ohne neue externe Widerlegungsrecherche.
- Historische Standarddefinition aus Einstein1905 Druck920 visuell gegengeprueft.
  Aeltere eigene Bezeichnung von mc^2 als Ruheenergie korrigiert.
- Quellenmatrix zeigt: Compton-Skala im Neutralteilchenkontext nichtzirkulaer;
  photonische Kreiswelle ist kein Beweis fuer die Elektronen-Kreiswelle.
- Dimensionsloser Rechner mit drei offen getrennten Schliessungen K=g*f*s,
  11 neuen Tests (44 gesamt), unabhaengiger Quellen- und Mathematikreview.
- Eine scoped Normalisierung hinzugefuegt:45 Entscheidungen,43 resolved,
  zwei alte Massenblocker. Alte Inputs/Snapshots unveraendert.
- Plancheckpoint d1e31bc und Rechner-/Berichtcheckpoint c1c6a32 gepusht.
  Abschlusscommit: `Complete reviewed energy and wavelength reconstruction`.
- Naechster Einstieg: A_-, invariante Form versus Skalar, Energie/Arbeit,
  dann explizite Kreisgeometrie. Keine komplette Theorievalidierung.

## 2026-09-06 - Dritte Etappe: Ladungsmittelung und Quellenbruecken

- BandI(27b)-(29a) schrittweise rekonstruiert; unterschiedliche Ladungs- und
  Energiemittelung erklaert. inverseAlphaPrime137.038030... reproduziert137.038.
- Ungefittete lambda-Gewichtungsdiagnose implementiert, ohne moderne Inputs
  oder Y3.10 neue Tests,33 insgesamt; Mathematikreview samt Grenztests akzeptiert.
- Buch-Indexbruecke gefunden: EDM2 Druck266/267, (98), eta_qk; eta_q0=eta_q,
  eta_10=eta. IGW1982(V) bleibt als abweichende lokale Schreibweise erhalten.
- Vor(105): s(varrho)+s(delta)=s(omega) als Heuristik identifiziert;
  algebraischer Faktor4 inA=4A1A2 vom angenommenen Faktor4 inA=4C getrennt.
- Druck299/300: Energieintervalle und-E_k=V-W fuerEk>0 unvereinbar.
  Zweifache Bildkontrolle und unabhaengige Algebra. Eigenen lokalen
  Korrekturkandidaten getrennt dokumentiert; keine Autorenabsicht behauptet.
- Zwei neue Normalisierungen:44 Entscheidungen,42 resolved,2 alte Massenblocker.
- Report CHARGE_DERIVATION_2026-09-06.md und Wiedereinstieg gepflegt.
  Checkpoints d53738e/59dde16 gepusht; Abschlusscommit-Nachricht
  `Complete charge derivation, book index bridge and energy-order findings`.
- Naechster Schritt: QuellenbegriffeE_k,m(v_H),lambda_H und K-Schalenmodell;
  weiter keine breite moderne Widerlegungsrecherche.

## 2026-09-06 - Zweite Etappe: Buchstruktur und Diagnose abgeschlossen

- Quellenreview EDM2 und lokale Fortsetzung in EDM1 dokumentiert. Unindiziertes
  eta/vartheta gefunden; zweifache Indexbruecke und physikalische Schliessung offen.
- Vorwortregel Y_k=1 und Annahmencharakter der Ladungsmittelung sichtbar gemacht.
- Y3-Inversion getrennt implementiert: ex-post, keine Vorhersage; ein Faktor
  kann das gedruckte Zweigpaar nicht retten.
- Cancellation-Pruefung: binary64 viel zu klein; 8 Dezimalstellen koennen
  Fehler aehnlicher Groessenordnung erzeugen. Historische Ursache bleibt offen.
- Unabhaengige Mathematikreview fand Randfall bei unzureichender Decimal-
  Praezision; mit expliziter Ablehnung und zwei Regressionen behoben/reviewt.
  23 Tests bestehen, beide Ergebnis-Snapshots reproduzierbar.
- Editions-/Zitatreview: 1989-Rehost identisch, keine alpha-spezifische Errata
  gefunden; PTB-Messunsicherheit bis Publisherabstract verfolgt; exakte
  angebliche 1992-Paarung weiter nicht primaer belegt.
- NORM-BOOK-ALPHA-001 ergaenzt: 42 Entscheidungen, 40 resolved, zwei blocked.
- Korrektur-/Erweiterungskandidaten mit Parameterzaehlung dokumentiert.
- Nutzerprioritaet gesichert: zuerst Verstaendnis, danach neuere Gegenbelege.
- Checkpoints c679891 und b99395e gepusht; Abschlusscommit-Nachricht
  `Complete reviewed book diagnostics and understanding roadmap`.
- Fortsetzung: eta-Konfigurationen und Mittelungs-/Korrelationsannahmen,
  nach `UNDERSTANDING_ROADMAP.md`; kein Gesamtverstaendnis behauptet.

## 2026-09-06 – Etappe 1, Alpha-Audit abgeschlossen

- 13 Tests erfolgreich; Mathematikreview akzeptiert, unabhaengige 1989-Zahl
  als zusaetzliche Regression aufgenommen. Ergebnis-Snapshot reproduzierbar.
- 1982/1989 ALPHA auf `audit_implemented` gesetzt; Quellstatus bleibt
  `source_checked`. Keine komplette Massenimplementierung behauptet.
- Zwei neue scoped Normalisierungen: Alpha-Audit und 1989-eta-Referenzkette.
  Register: 41 Entscheidungen, davon 39 resolved und zwei blocked.
- Fuenf Rundungspruefungen dokumentieren widerspruechliche gedruckte Angaben.
- Frueheren Reproduktionsclaim zur 1982-Fitvariante korrigiert: nur Annaeherung.
- Buchseiten 301-303 visuell geprueft: gleiches Paar in (105), zusaetzlicher
  Y3-Faktor fuer die dortige Zahlenrechnung auf 1 gesetzt. Buchdatei gehasht.
- Bericht, Model Card, Quellenreview, Mathematikreview und Wiedereinstieg
  gepflegt. Checkpoints `f9eeeee` und `df02845` erfolgreich gepusht;
  Abschlusscommit folgt mit Nachricht `Complete audited alpha findings and recovery handoff`.
- Naechster Quellenblock: eta/A_k/Y3-Herleitung und Ausgaben-/Erratavergleich.

## 2026-09-06 - Alpha-Audit, Implementierungscheckpoint

- Auftrag fuer Plan, bedarfsgerechte Agenten und wiederholte Sicherung erhalten.
- `ALPHA_AUDIT_PLAN.md` und `RESUME.md` mit Checkpoint `f9eeeee` gepusht.
- Quellenreview (GPT-5.6 Terra) und mathematische Gegenpruefung (GPT-6 Astra)
  getrennt beauftragt; Hauptagent integriert.
- 1989-Indexkonvention ueber PDF-Seite 3 / IX auf `(q,k)` zurueckverfolgt.
- Eigenen Decimal-Rechner, Eingabeprofil, Model Card und Ergebnis-JSON erstellt.
- 12 Tests bestanden, inklusive 80/120-Stellen-Konvergenz; zwei PDF-Hashes passen.
- Fuenf gedruckte Paar-/Kehrwertpruefungen zeigen Inkompatibilitaet auch mit
  Halb-Letzte-Stelle-Intervallen. Das ist ein Befund zur IGW-Darstellung.
- Unabhaengige Implementierungsreview und Ergebnisbericht noch in Arbeit.

## Projektbeginn im Mai 2026

Die folgenden ersten Protokolle stehen in ihrer ursprünglichen zeitlichen
Reihenfolge. Der spätere Stand der Formelprüfung steht im
[Entscheidungsregister](../04_reconstruction/formula_library/normalization/NORMALIZATION_DECISIONS.csv).

## 2026-05-14

- Projektordner `Heims_Theorie` angelegt.
- Struktur fuer Quellen, Rohdaten, Notizen, Rekonstruktion, Analyse und Dokumentation erstellt.
- Erste oeffentliche Quellen identifiziert:
  - burkhardheim.de Archiv mit Heim-Unterlagen und PDFs.
  - heim-theory.com als aktueller Ordnungs- und Rekonstruktionskontext.
  - PDG 2025 Review of Particle Physics fuer Teilchendaten.
  - NIST/CODATA 2022 Werte fuer Naturkonstanten.
  - HEPData und CERN Open Data als optionale spaetere Datenquellen.
- Startdokumentation und TODO angelegt.
- Priorisierte Heim-Dateien aus dem Manifest lokal nach `01_sources/heim_primary/` geladen.
- Datei-Inventur mit Groesse und SHA256 unter `01_sources/FILE_INVENTORY.csv` erzeugt.
- Drei Agenten eingesetzt:
  - Quellen-Agent: relevante Heim-Dateien, Tabellen, XLSM-Blattbereiche und Risiken identifiziert.
  - Referenzdaten-Agent: PDG 2025 und NIST/CODATA 2022 Startwerte fuer e, mu, tau, p, n, W, Z gesammelt.
  - Critic-Agent: Guardrails gegen Ex-post-Fit, Quellenvermischung und Cherry Picking geliefert.
- Guardrails in `00_admin/GUARDRAILS.md` dokumentiert.
- PDF-Texte in `07_outputs/extracted_text/` erzeugt.
- XLSM statisch nach `07_outputs/xlsm_static_export/` exportiert.
- ZIPs in `01_sources/heim_primary_unpacked_untrusted/` entpackt, aber nichts ausgefuehrt.
- Erste Referenzwerte in `02_raw_data/reference_particle_masses_start.csv` eingetragen.
- Erste Residualtabelle in `05_analysis/initial_mass_residuals.csv` angelegt.
- Sekundaeren C-Output `output_plus_neutrino.txt` nach `05_analysis/gprog_066_output_plus_neutrino.csv` geparst.
- Formelbibliothek unter `04_reconstruction/formula_library/` angelegt.
- 11 Formel-IDs katalogisiert und fuer alle 11 Einzelformel-Dateien erstellt.
- Source-Check-Queue fuer Formelpruefung gegen PDF-Bilder angelegt.
- PDF-Seiten der 1982- und 1989-Massenformel als PNG nach `07_outputs/source_check_images/` exportiert.

### Erste Einschätzung vom 14. Mai 2026

Die sinnvolle erste Arbeitsrichtung ist die Massenformel. Fuer Rohdaten im engen Sinn brauchen wir zunaechst keine LHC-Ereignisdaten, sondern kuratierte Referenzwerte aus PDG/NIST und die behaupteten Heim-Werte aus den Heim-Quellen.

Erster Befund: e, mu, p und n sind in mehreren Heim-nahen Tabellen vorhanden. Tau, W und Z tauchen im Tabellenanhang von `Elementarstrukturen der Materie 2` auf, aber branch-/OCR-/Interpretationsstatus ist noch offen. Die sekundaere C-Implementierung liefert sehr gute Treffer fuer p/n/e, darf aber wegen spaeterer Konstanten-/Referenzdatenwahl nicht als Primaerbeleg gewertet werden.

## 2026-05-15

- Prioritaet-1-Source-Checks fuer die 1982-Massenformel begonnen.
- `HT-F-1982-MU` gegen `1982_massenformel/page-04.png` geprueft und von `raw_ocr` auf `source_checked` gesetzt.
- Review-Korrektur: Der erste Faktor in `HT-F-1982-MU` ist `fourth_root(pi)`, nicht `fourth_root(pi^3)`.
- `HT-F-1982-AUX` gegen `page-04.png` und `page-05.png` geprueft und von `raw_ocr` auf `source_checked` gesetzt.
  - `Phi` ist als sichtbarer Glyphen-Pass transkribiert, bleibt aber wegen Klammern, Exponenten und Bruch-/Produktpraezedenz high-risk fuer Normalisierung.
- `HT-F-1982-SELECTION` gegen `page-06.png` geprueft und von `raw_ocr` auf `source_checked` gesetzt.
  - `(XIII)` enthaelt im Bild rechts `alpha_3`; das bleibt als auffaellige Normalisierungsfrage markiert.
  - `(XIV)` enthaelt im Bild `b_nu_x sqrt(N(N-2))`; OCR hatte den Wurzelterm verloren.
  - Scope praezisiert: `HT-F-1982-SELECTION` deckt nur den Kern `(XIII)` bis `(XV)` ab, nicht den vollstaendigen Zustandsauswahl-Algorithmus.
- Neue offene Queue-Eintraege fuer die Fortsetzung der Auswahlregel angelegt:
  - `HT-F-1982-SELECTION-WVX` fuer `w_nu_x`, `w(1)`, `w(2)`, `a_nu_x`, `b_nu_x` und A-Matrix-Terme.
  - `HT-F-1982-SELECTION-N` fuer Resonanzordnung `N`.
  - `HT-F-1982-SELECTION-ALGO` fuer die algorithmische Quadrupelwahl und W4-Faelle.
- `formula_catalog.csv`, `SOURCE_CHECK_QUEUE.csv`, Einzelformel-Dateien und `DERIVATION_INDEX.md` synchronisiert.
- `PARAMETER_BOOK.md` mit den source-geprueften Konstanten aus dem 1982-Block ergaenzt.
- Review-Korrekturen nachgezogen: `HT-F-1982-MU` korrigiert auf `fourth_root(pi)`; `HT-F-1982-SELECTION` explizit als Core-Check abgegrenzt; `HT-F-1982-AUX/Phi` vorsichtiger als sichtbarer Transkriptionspass formuliert.
- Agenten-Workspace unter `04_reconstruction/formula_library/agent_workspace/` eingerichtet:
  - getrennte Worker-Pakete und Critic-Reviews.
  - eigene Task-Queue fuer OCR-Arbeit.
  - Protokolle fuer Worker, Critic und Integration.
  - erster Fokus: `HT-F-1982-SELECTION-WVX`, `HT-F-1982-SELECTION-N`, `HT-F-1982-SELECTION-ALGO`.
- Erster Agenten-Workflow ausgefuehrt:
  - Zwei Worker-Pakete fuer `OCR-1982-SELECTION-WVX` erzeugt.
  - Critic-Review mit Verdict `critic_ready` erstellt.
  - `HT-F-1982-SELECTION-WVX` als neue Formeldatei integriert und Queue/Katalog/Derivation-Index aktualisiert.
  - Status bleibt `not_implemented`; Slash-Bindungen, dichte Exponenten und Matrixterme brauchen Normalisierung.
- `OCR-1982-SELECTION-N` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Erster Critic-Review ergab `worker_conflict` wegen `nu x` vs. `vx`.
  - Hochaufgeloeste Seite 8 und Crops unter `07_outputs/source_check_images/1982_massenformel_hi/` erzeugt.
  - Resolver-Review ergab `conflict_resolved`; akzeptiert ist source-lokal `vx`.
  - `HT-F-1982-SELECTION-N` integriert; `sqrt(N(N-2))`, sichtbares `+ + exp[...]` und gedrucktes `(XVII)`-Label bleiben erhalten.
- `OCR-1982-SELECTION-ALGO` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1982-SELECTION-ALGO` integriert; korrigierter Zeilenbereich ist `395-435`.
  - Erhalten bleiben `Q = Q(0)` des `x_v`, die source-lokale `vx`-Notation, das sichtbare `K < 0` in Fall `(c)` und die `K_j`-Dezimalstellenregel aus dem `Vermerk`.
- `OCR-1982-QNUM` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1982-QNUM` von `raw_ocr` auf `source_checked` gesetzt.
  - Korrigiert wurden die Kronecker-Deltas `delta_{1lambda}`/`delta_{1P}`, `q = |q_x|` und der sichtbare Stack `P` ueber `2`; die Bindung der zwei unterstrichenen `Q(P)`-Zeilen an `P_1/P_2` bleibt offen.
- `OCR-1982-ALPHA` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1982-ALPHA` von `raw_ocr` auf `source_checked` gesetzt; korrigierter Zeilenbereich ist `117-147`.
  - Bestaetigt wurden `9 vartheta`, die reziproken Zweigwerte `alpha_(+)^-1` und `alpha_(-)^-1` sowie griechisches `beta` statt OCR-`ss`/`ß`.
  - `C_pm` bleibt nur Kontext; die spaetere `eta_kq`/`eta_qk`-Normalisierung bleibt offen.
- Nachreview der integrierten OCR-Bloecke ausgefuehrt:
  - Ein kleiner Transkriptionspunkt in `HT-F-1982-ALPHA` wurde korrigiert: die gedruckten reziproken Werte stehen nun mit Dezimalkomma.
  - Symbolregister-Hinweis fuer `alpha_plus` an die source-gepruefte Branch-Notation angepasst.
- `OCR-1982-MASS` als fehlender Agenten-Task nachgetragen und ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1982-MASS` von `raw_ocr` auf `source_checked` gesetzt.
  - Quelle ist `page-05.png`; source-sichtbar bleiben `µα+` und das unterstrichene `G`.
- `OCR-1989-QX` als fehlender 1989-Task nachgetragen und ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1989-QX` von `raw_ocr` auf `source_checked` gesetzt.
  - Quelle ist `1989_erweiterte_massenformel/page-02.png`; `C/k` bleibt source-sichtbare Prosa getrennt von `(B2)`, und der Stack `P` ueber `2` in `(B1)` bleibt Normalisierungsrisiko.
- `OCR-1989-MASS` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1989-MASS` von `raw_ocr` auf `source_checked` gesetzt.
  - `(B3)` ist image-bestaetigt als `M = µα+ [(G + S + F + Φ) + 4 q α_-]`; `(B4)` bleibt Kontext/Abhaengigkeit fuer die Alpha-Konstanten und wird nicht in die Massengleichung normalisiert.
- `OCR-1989-FPHI` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1989-FPHI` von `raw_ocr` auf `source_checked` gesetzt.
  - Quellen sind `page-02.png` fuer `(B5)` und `page-03.png` fuer `(B6)` bis `(B14)`.
  - Bewusst erhalten bleiben u.a. `BUW^{-1}_{N=0}`, die sichtbare Doppel-Minus-Stelle in `(B50)`, `(Q/3)` in der Selbstkopplungszeile und der fuehrende Faktor `4` innerhalb der quadrierten Klammer in `(B13)`.
- `OCR-1989-ALPHA` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1989-ALPHA` von `raw_ocr` auf `source_checked` gesetzt.
  - Quelle ist `1989_erweiterte_massenformel/page-09.png`.
  - Korrigiert wurde vor allem `(B59)`: die alte Kurzform `1 - C_prime = 1 - K_alpha` war strukturell falsch; erhalten bleibt die volle source-sichtbare Gleichungskette bis `= K_α`.
  - Der Vergleich mit Nistler & Weirauch 2002 bleibt Quellenkontext, kein historischer Prognosebeleg fuer 1989.
- `OCR-1989-NEUTRINO` ausgefuehrt:
  - Zwei Worker-Pakete erzeugt.
  - Critic-Review ergab `critic_ready`.
  - `HT-F-1989-NEUTRINO` von `raw_ocr` auf `source_checked` gesetzt.
  - Quellen sind `page-09.png` fuer den Abschnittsbeginn und `page-10.png` fuer `(B63)` bis Zustandsliste/Interpretation.
  - Zeilenbereich wurde von `491-552` auf `491-554` erweitert, damit der letzte Interpretationssatz vollstaendig ist.
  - Erhalten bleiben `M_ν = µα_+ (Φ + φ_0)`, die Zustandsliste `ν_1(1010)` bis `ν_5(2111)`, die barred Antistruktur `\bar{ν}_i` und die Trennung zwischen Heim-interner Neutrino-Interpretation und moderner Validierung.

Naechster harter Schritt: Normalisierungsreview fuer die source-geprueften 1982/1989-Bloecke, bevor eine Implementierung begonnen wird.

## 2026-05-18

- Normalisierungsreview fortgesetzt; Agentenaufrufe waren durch Usage-Limit blockiert, daher lokaler Quellenabgleich plus Critic-Disziplin angewendet.
- `NORM-1989-NEUTRINO-001` aufgeloest:
  - Neue Entscheidung `NORM-1989-NEUTRINO-FIELD-MASS-BOUNDARY.md`.
  - `M_nu` darf nur als Heim-interne Feldmasse modelliert werden.
  - Moderne Neutrino-Vergleiche muessen in ein separates, datiertes und zitiertes Vergleichsprofil.
- `NORM-1989-FPHI-001` aufgeloest:
  - Neue Entscheidung `NORM-1989-FPHI-B49-SCOPE.md`.
  - Wiederholung von `(B49)` auf `1989_erweiterte_massenformel/page-08.png` stuetzt die Denominator-Product-Lesart fuer `kappa(1-q)/(2 alpha vartheta)`.
  - Der finale Stack `(Q over 3)` im B49-Tail wird ueber `NORM-STACKED-BINOMIAL` als `choose(Q,3)` normalisiert.
  - Numerische Auswertung bleibt trotzdem blockiert, weil `BUW^{-1}_{N=0}` separat offen ist.
- `NORM-1989-FPHI-003` nach Bildabgleich aktualisiert:
  - `page-03.png` zeigt same-line `--`.
  - `page-08.png` zeigt dieselbe Stelle als Zeilenumbruch mit Minus am Zeilenende und Minus am Zeilenanfang.
  - Signwahl bleibt blockiert; single-minus und double-negative bleiben nur explizite Zukunftsvarianten.
- `NORM-1989-FPHI-002` aufgeloest:
  - Neue Entscheidung `NORM-1989-FPHI-BUW-PRODUCT-SCOPE.md`.
  - Der kompakte B49-Cluster wird als `B_1989_B28 * U_B50 * reciprocal(W_N0_1989)` normalisiert.
  - Belege: `W_N0` aus `(B22)`/`(B48)`, `U` aus `(B50)`, `B` aus `(B28)`, und die Hoch-/Tiefstellung haengt in den Bildern an `W`.
  - Numerische Auswertung bleibt wegen B50-Signatur blockiert.
- `NORM-1982-N-003` revalidiert:
  - Quelle formuliert Gamma/Q_N selbst als offene Beziehung, kein OCR-Drift.
  - Algorithmusnotiz stuetzt nur `Q = Q(0)` fuer die numerische Tuple-Bestimmung, nicht `Q_N = Q(N)`.
  - Blocker bleibt P1 bis ein eigener Gamma-Worksheet erstellt ist.
- Aktueller Entscheidungsstand nach diesem Schritt:
  - P0 blocked: 1
  - P0 resolved: 25
  - P1 blocked: 1
  - P1 resolved: 11
  - P2 resolved: 1
