# Rekonstruktion

Hier liegen Formelbelege, Eingaben und Rekonstruktionsmodelle. Ausführbare
Prüfungen stehen unter [`scripts/`](../scripts/README.md), gespeicherte
Ergebnisse unter [`05_analysis/`](../05_analysis/README.md).

## Stand nach Etappe 87 vom 14.12.2026

Die [neuen Referenzzahlen](alpha_audit/wessel_tests.json) ergänzen
[Wessels Teilchen und Resonanzen](alpha_audit/wessel_inputs.json).
[Herkunft und getrennte Rechenprofile](../03_notes/WESSEL_TESTS_2026-12-14.md)
erklären den Vergleich mit den Typoskripten.

Die [Prüfung der weiteren Etappen](../06_docs/PRUEFUNG_16_BIS_80_2026-12-14.md)
unterscheidet die Übereinstimmung mit den Tabellen und die Erfüllung
der vier Strukturbedingungen. In [J0033](../01_sources/source_register.md)
gehören die Gleichungen (4), (5), (8), (9) und (11) zu verschiedenen
Schritten dieser Rechnung.

Die [Gegenrechnung](../06_docs/GRUNDLAGEN_1_BIS_15_2026-12-14.md) verwendet die
[Druckwerte für α](alpha_audit/inputs.json) und [N₁ und N₂](alpha_audit/order_limit_inputs.json).
Sie prüft die Grenzen vor (98a) und vergleicht drei Rundungsfolgen.
Die Varianten der Massenrechnung bleiben unverändert.

Die [Grundlagenprüfung](../06_docs/GRUNDLAGENPRUEFUNG_2026-12-14.md) vergleicht die beiden frühen Massentabellen
und überprüft die Übergänge zu den späteren Rechnungen.

Der [Skalenvergleich](../06_docs/RESONANCE_SCALE_2026-12-14.md) verwendet die
[η-Eingaben](alpha_audit/eta_prime_inputs.json) und die Koeffizienten
der [Grenzrechnung](alpha_audit/order_limit_inputs.json). Die
Besetzungen aus den b-Intervallen und die Vorwärtsrechnung bleiben getrennt.

Der [Vergleich mit H008](../06_docs/DELTA_COEFFICIENTS_2026-12-14.md)
setzt die Konstanten aus H013 in die Formeln der Excel-Fassung ein.

Die [Eingabe zu (15a)](alpha_audit/order_limit_inputs.json) enthält
W₀, die Grenzordnung und die benötigten Nᵢ aus Anhang B sowie
zwei gesonderte Δ-Massen aus den Typoskripten.
[Belege](../03_notes/ORDER_LIMIT_SOURCES_2026-12-14.md)

Der [Quellenabgleich](alpha_audit/resonance_sources.json) trennt
Ladungsänderungen, Grundmassen und Zeitspalten von der unveränderten
Portreihe. [Belege](../03_notes/RESONANCE_SELECTION_SOURCES_2026-12-14.md)

Der [Vergleichsdatensatz](alpha_audit/wessel_inputs.json) enthält
die Zielwerte und Prüfwerte zu 181 Resonanzzuständen und die 21
Grundzustände des Ports S012. [Quellen](../03_notes/WESSEL_SOURCES_2026-12-14.md)

Die [Eingaben zu η′(958)](alpha_audit/eta_prime_inputs.json) trennen
H013 und H014. Die [Auswertung](../06_docs/ETA_PRIME_2026-12-14.md)
verwendet S010 und S011 als Gegenproben.

Der [Vergleich der Anregerfunktionen](../06_docs/ETA_GRID_2026-12-14.md)
verwendet unveränderte H004-Eingaben und den Rastervorschlag aus H003.
Die erweiterte Fassung dient dem Formelvergleich.

Die [Ergänzung zu den Sternchen](alpha_audit/meson_stars_inputs.json)
enthält die drei zusätzlichen Listen und fünf gesondert gewählte
Vergleichswerte aus PDG 1982. Die [Auswertung](../06_docs/MESON_STARS_2026-12-14.md)
verwendet unverändert die ursprünglichen neutralen Einträge.

Die [Gegenprobe zu (107a)](../06_docs/ETA_107A_2026-12-14.md)
setzt die verschobene vierte Besetzung auf null und erhöht die dritte
um eins. Die Ausgangswerte bleiben neben der eigenen Gegenprobe sichtbar.

Die [Prüfung zu (114)](../06_docs/ETA_114_2026-12-14.md) trennt
Heims Grundquantenzahlen von eigenen Ersetzungen. Die Eingaben für
η(0), η(21) und η(62) bleiben unverändert.

Die [Strukturgrenzen der η-Reihe](../06_docs/ETA_STRUCTURE_2026-12-14.md) verwenden eine Obermenge der zulässigen
Zonenbesetzungen und eine getrennte Prüfung der Summen m.

Die [η-Rekonstruktion](../06_docs/ETA_RESONANCE_2026-12-14.md) verwendet dieselben Abschriften für die Auswahl
aus N. Die [Visualisierung](../07_outputs/Heims_Theorie.html) ergänzt
eine eigene Projektion des Raumkonzepts und ein Spektrum bis N=2488.

Die [neutralen Resonanzen](alpha_audit/neutral_resonances.json)
liefern 58 Positionen für die [Schrittprüfung](../06_docs/FIELD_COEFFICIENT_2026-12-14.md).
Zwei Z-Zuordnungen sind gesondert aufgeführt.

Die [Tabelleneingaben](alpha_audit/book_mass_inputs.json) trennen
Quantenzahlen, Ladungskomponenten, Zonen und Energien. Der
[Skalenvergleich](../06_docs/BOOK_MASS_SCALE_2026-12-14.md)
übernimmt die Zustände für alle 25 gedruckten Massen.

Die [Kalibrierungsprüfung](../06_docs/CALIBRATION_1982_2026-12-14.md)
verwendet ein eigenes Buchprofil für e⁻ und e₀. Dessen absolute Skala
verfehlt unter den geprüften Annahmen die Tabelle.

Lokale Alpha-, Auswahl-, Struktur- und Massenformelprüfungen sind implementiert.
Ein historischer H015-Elektronfall und eine skalenfreie
Neutrinotabellenrelation sind reproduziert. Dies ist kein vollständiger,
quellenübergreifend einheitlicher Massenrechner und kein unabhängiger
physikalischer Vorhersagenachweis.

Die ursprünglichen F_S-/Kalibrierungseingaben und die Neutrino-Messgleichung
bleiben offen. [Wiedereinstieg](../00_admin/RESUME.md) und
[Forschungszweige](../00_admin/RESEARCH_BRANCHES.md) beschreiben die
Voraussetzungen für weitere Rechnungen. Verschiedene Quellenfassungen und
alte Rechenprofile bleiben getrennt erhalten.

## Ursprüngliche Arbeitsschritte

Rekonstruktion der Massenformel:

1. Alle Symbole aus Heim-Quelle erfassen.
2. Einheiten und Dimensionsanalyse pruefen.
3. Rechenweg als Pseudocode formulieren.
4. Implementierung schreiben.
5. Ergebnisse gegen Heim-Tabellen vergleichen.
6. Ergebnisse gegen heutige PDG/NIST-Werte vergleichen.

## Evidence Layers

- `formula_library/`: source-checked formula transcriptions, normalization decisions, and implementation gate.
- `external_evidence/`: online or secondary-source claims used only as research leads for drift analysis.
