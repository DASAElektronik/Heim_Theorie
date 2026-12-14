# Haben sich frühe Fehler fortgesetzt?

14. Dezember 2026 · Etappe 79 · Ausgang [779c994](https://github.com/DASAElektronik/Heim_Theorie/tree/779c9942183b2f2f667843425a58ec82a7064621)
· [Rechner](../scripts/audit_initial_masses.py) · [Gegenproben](../tests/test_foundations.py)

**In unserer ersten Auswertung haben wir Vorzeichen vermischt.** Das
betrifft die Vergleichstabelle vom Mai. Die vier dort erfassten
W- und Z-Massen sind im November unabhängig davon aus dem Buch geprüft
worden. Eingaben und Ergebnisse der späteren Massenrechnungen bleiben
unverändert. Ein weiterer Befund betrifft die Bewertung der Quellen.
Alle 16 theoretischen Massen des englischen Anhangs H005 stehen
stellengetreu in der Grundtabelle von J0033 (H013).

## Was ist bei der ersten Tabelle passiert?

Die [ursprüngliche Datei](https://github.com/DASAElektronik/Heim_Theorie/blob/1d14acb61623a8da5be85e98f48392e4903d722a/05_analysis/initial_mass_residuals.csv)
enthielt 13 Vergleiche zu sieben Teilchen. Sie kombinierte drei Konventionen.

| Spalte im Mai | Befund | Korrektur |
|---|---|---|
| `difference_modern_minus_heim_mev` | Referenz minus Heimwert. Beim Myon aus H008 war der Betrag um 10⁻¹⁴ MeV zu groß. | `heim_minus_reference_mev` verwendet für alle Zeilen dieselbe Richtung wie die Prozentangabe. |
| `relative_error_percent` | Heimwert minus Referenz, geteilt durch die Referenz. Bei e, μ und n aus H005 stimmen letzte Stellen auch bei Rundung auf die angezeigte Genauigkeit nicht. | Aus Dezimalzahlen neu berechnet, zwölf Nachkommastellen. |
| `uncertainty_sigma` | Die vier H005-Zeilen hatten die Gegenrichtung zu den übrigen neun. | `difference_over_reference_uncertainty` verwendet dieselbe Differenz wie beide anderen Spalten. |

Beim Elektron aus H005 liegt 0,51100343 MeV um 0,00000447931 MeV
**über** 0,51099895069 MeV. Die alte normierte Zahl war −27995,6875,
die korrigierte ist +27995,6875. Das ist der Abstand in Einheiten
der angegebenen Referenzunsicherheit. Unsicherheiten des Modells,
Kalibrierung, Korrelationen und die Zuordnung der Zustände sind darin
nicht enthalten. Daraus folgt keine statistische Signifikanz für die Theorie.

Für alle Zeilen gelten jetzt `Δ = H − R`, `100 Δ/R` und `Δ/u(R)`.
Die [neue CSV](../05_analysis/initial_mass_residuals.csv) ersetzt die
abgeleitete Tabelle am bisherigen Pfad. Wer sie einliest, muss die
geänderten Spaltennamen und die Differenzrichtung beachten. Die Spalten
`source_id` und `locator` ersetzen die frühere Freitextbeschreibung.
Die [sieben Referenzwerte](../02_raw_data/reference_particle_masses_start.csv)
sind unverändert. [Transkription und Fundstellen](../03_notes/GRUNDLAGEN_QUELLEN_2026-12-14.md)

## Bis wohin reicht der Fehler?

| Übergang | Geprüft | Ergebnis |
|---|---|---|
| Mai → Messvergleich | Suche nach Dateinamen und Spalten in Skripten, Tests und Berichten des Ausgangsstands | Kein bisheriger Python-Rechner liest die Residualtabelle. Der [Messvergleich](CERN_MESSVERGLEICH_2026-11-30.md) verweist auf sie und verwendet für W und Z andere Messreihen. |
| Buch → W/Z | H004 Seite 376 gegen [vier feste Fälle](../scripts/audit_book_wz.py) | Massen und Ordnungen 6815, 6823, 8091 und 11366 stimmen überein. Die physikalische Zuordnung bleibt eine Annahme. |
| H005 → Vergleich mit H013 | Alle 16 Zeilen des Anhangs gegen Tabelle II, über das Teilchensymbol zugeordnet | 16 gleiche Zahlen bei acht Nachkommastellen, einschließlich η und beider Ξ-Zustände. Übertragungsrichtung und Entstehungsdatum bleiben offen. |
| Erste α-Rechnung → heutige Auslegung | Summen der Quadrate für drei positive Zweigpaare mit exakten Brüchen und halben Druckstellen | Schon die drei unteren Grenzen übersteigen 1. Der eng gefasste [Befund zu den gedruckten Paaren](ALPHA_AUDIT_2026-09-06.md) bleibt bestehen. |
| Unterschiedliche η-Notation | Alle neun Kombinationen von q,k aus 0,1,2 gegen `η⁴ (π⁴ + (4+k)q⁴) = π⁴` | `eta_k_q(pi, k=…, q=…)` und `eta(q,k)` stimmen bei entsprechend benannten Indizes überein. Ein Tausch bei (1,2) ändert den Wert. Die historische Lesart ist eine eigene Quellenfrage. |
| B3 → Ladungsmasse | [IGW-Transkription](../04_reconstruction/formula_library/formulas/HT-F-1989-MASS.md), [J0060](../03_notes/WESSEL_SOURCES_2026-12-14.md) und aktuelle Rechner | Bei der IGW-Fassung steht die Ladung in der Klammer. Der Programmvergleich und die Intervallrechnung verwenden den additiven Beitrag außerhalb von α₊. Die ältere Abschrift bleibt als eigene Fassung sichtbar. |
| η → neuere Resonanzrechnungen | W₀, N₃, alle zehn Kombinationen aus N, Bandbreite und Masse | Die doppelt erfassten Eingaben stimmen überein. Das prüft die Übergabe, keine unabhängige Vorhersage. |

Der [Vergleich an 22 Mesonen](RESONANCE_SCALE_2026-12-14.md) bleibt eine
Rekonstruktion mit bekannter Ordnung. Er verwendet weder die Residuen
vom Mai noch deren Referenzwerte. Die 21 Treffer mit rückgerechneten
Besetzungen und die sechs Treffer der direkten Zonenwahl haben verschiedene
Voraussetzungen. Die frühe Tabelle erklärt diesen Unterschied nicht.

## Welche frühen Module wirken bis heute?

Eine statische Prüfung der lokalen Python-Importe macht sichtbar, wo ein
Fehler viele Rechnungen betreffen könnte. Der Aufruf mit `--impact`
verfolgt direkte und indirekte Importe unter `scripts/`. Für den geprüften
Stand ergeben sich folgende Zahlen.

| Modul | Weitere Skripte mit Importpfad | Darunter der Skalenvergleich aus Etappe 78 |
|---|---:|---|
| `audit_alpha` | 30 | ja |
| `heim_extended` | 10 | ja |
| `audit_eta_prime` | 2 | ja |
| `audit_book_wz` | 0 | nein |

Die Gruppen überschneiden sich. Die Zahl der Importpfade sagt nichts
darüber aus, welche Funktion tatsächlich ausgeführt wird. Beispielsweise
kann ein Skript aus dem α-Modul allein die Berechnung von π übernehmen.
Über Dateien weitergereichte Zahlen erfasst die Importprüfung nicht.
Deshalb wurden die doppelt erfassten Werte zusätzlich direkt verglichen.
Eine Korrektur an alten Hilfsfunktionen sollte mit dem vollständigen
Prüflauf verbunden werden.

## Aufbau des Projekts

Die [Startseite](../README.md) führt zu [Themen](README.md),
[Ansichten](../07_outputs/README.md) und [Prüfbefehlen](../scripts/README.md).
Die [Chronik](../00_admin/CHRONIK.md) bewahrt frühere Zwischenstände.
Die Untersuchung geht über den Novembervergleich hinaus. Seine beiden
Fachberichte zu [Messgrößen](CERN_MESSVERGLEICH_2026-11-30.md) und
[W-/Z-Kandidaten](WZ_BUCHRECHNUNG_2026-11-30.md) bleiben einzeln auffindbar.

Die Startnotiz vom Mai nennt elf Formelgruppen. Schon der erste
Projektcommit `1d14acb` enthält 14 Katalogeinträge. Der damalige
Arbeitsauftrag für die Texterkennung umfasst elf Einträge. Für die
heutige Prüfung sind die 14 Formeldateien und ihre Quellenzeilen
maßgeblich. Alle 49 Einträge im [Entscheidungsregister](../04_reconstruction/formula_library/normalization/NORMALIZATION_DECISIONS.csv)
verweisen auf vorhandene Belege. Offen bleiben `NORM-1982-N-003`
für Γ und Q(N) sowie `NORM-1989-FPHI-003` für das Vorzeichen in B50.
Der Status einer Formel im frühen Katalog deckt nur dessen damaligen
Implementierungsumfang ab.

## Prüfumfang und Grenzen

```powershell
py -3.13 -B -X utf8 scripts/check_repository.py --impact audit_alpha
py -3.13 -B -X utf8 scripts/check_repository.py --full
```

Ein sauberer Export ohne lokale Fremdquellen durchlief alle 49 Rechenskripte,
die Grafikprüfung, beide HTML-Prüfungen und 561 Tests. Neun Tests kamen
bei dieser Durchsicht hinzu. Die 15 vorhandenen Rechner mit der Option
`--verify-sources` wurden zusätzlich mit den lokalen Belegen ausgeführt.

Der Lauf prüft lokale Markdown-Dateipfade und eingebettete Bilder,
das Themenverzeichnis, CSV-Spalten, doppelte JSON-Schlüssel, Formel-
und Befundregister sowie Rechenläufe und Tests. Er benötigt keine
lokalen Fremdquellen. Die Dateiprüfung erfasst weder externe URLs noch
Zielmarken innerhalb einer Seite. Eine Prüfung von Dateinamen und
Übergängen kann keine vollständige inhaltliche Neulesung ersetzen.

Die Prüfung begann bei den öffentlich sichtbaren Zweigen und dem ersten
Projektcommit und verfolgte ausgewählte, häufig verwendete Rechenwege
bis Etappe 78. Sie umfasst keine zeilenweise fachliche Neubewertung aller
94 Befundgruppen. Die offenen Fragen zu den letzten Zonen, zur Herkunft
der gemeinsamen Tabelle und zur Auswahl der Zustände bleiben im
[Arbeitsplan](../00_admin/TODO.md).
