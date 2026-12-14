# Daten für die erneute Prüfung der ersten Vergleichstabelle

14.12.2026 · [Auswertung](../06_docs/GRUNDLAGENPRUEFUNG_2026-12-14.md) ·
[Erfasste Werte](../02_raw_data/initial_mass_sources.csv) ·
[Referenzdaten der ersten Fassung](../02_raw_data/reference_particle_masses_start.csv)

## Was wurde abgelesen?

| Quelle | Ort und Methode | Verwendung |
|---|---|---|
| [H005, englischer Vortragstext mit Anhang](https://heim-theory.com/wp-content/uploads/2025/11/Burkhard-Heim-Basic-thoughts-on-a-unified-field-theory-of-matter-and-gravity-1976.pdf#page=107) | PDF 107, „Addendum / Particle Masses“, Spalte B. Heim am Seitenbild. Die Vergleichsspalte von 1976 bleibt getrennt. | 16 gedruckte Massen, davon e, μ, p und n in der ersten Residualtabelle. Das Jahr im Dateititel datiert den Anhang nicht sicher. |
| [H013, J0033](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=51) | PDF 51, Druck 48, Tabelle II am Seitenbild geprüft. | Zuordnung nach Teilchen und Ladung. K⁰ erscheint bei gleicher Masse mit zwei Lebensdauern. Für den Massenvergleich einmal gezählt. |
| [H008, Arbeitsmappe 0.4](https://burkhardheim.de/assets/Heim_1989_Massenformel_0.4.xlsm) | Blatt Vergleich, B9, B10, B15, B16. Gespeicherte Zellwerte direkt im XML gelesen, keine Ausführung der Mappe. | In den letzten beiden Zellen stehen 938,24730886972884 und 939,54074048485995 MeV. Der frühere CSV-Export verkürzte sie auf 938,2473088697288 und 939,54074048486. Die zusätzlichen Stellen geben den Speicherinhalt wieder, keine höhere physikalische Genauigkeit. |
| [H004, Band II](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=379) | Druck 374 und 376, PDF 379 und 381. τ mit N=2 am Seitenbild geprüft, ebenso die vier α- und β-Fälle für W und Z. | Das Buch formuliert die Deutung als μ-Resonanz als Möglichkeit. Die Zuordnung zu Messwerten bleibt bedingt. |

Die [Quellenkürzel](../01_sources/source_register.md) bezeichnen Fassungen.
Der Abgleich verwendet für e den Eintrag `additional_MeV` aus
[den Eingaben zur Grenzordnung](../04_reconstruction/alpha_audit/order_limit_inputs.json),
sonst die Spalte `M0_MeV_H013` aus
[den Grundzuständen](../04_reconstruction/alpha_audit/resonance_sources.json).
Gleiche Zahlen allein belegen keine Übertragungsrichtung.

## Referenzen mit unverändertem Editionsstand

Am 14.12.2026 erneut mit den angegebenen Ausgaben verglichen.
Die Massen werden numerisch in MeV/c², die Ruheenergien in MeV geführt.
Das Verhältnis von Masse zu Ruheenergie ist durch c² festgelegt.

- [NIST, CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) führt für Elektron, Myon, Proton und Neutron jeweils die Zeile „mass energy equivalent in MeV“. Zentralwert und Standardunsicherheit direkt übernommen.
- [PDG 2025, τ](https://pdg.lbl.gov/2025/listings/rpp2025-list-tau.pdf#page=1) gibt 1776,93 ± 0,09 MeV an.
- [PDG 2025, W](https://pdg.lbl.gov/2025/listings/rpp2025-list-w-boson.pdf#page=1) gibt 80,3692 ± 0,0133 GeV an.
- [PDG 2025, Z](https://pdg.lbl.gov/2025/listings/rpp2025-list-z-boson.pdf#page=1) gibt 91,1880 ± 0,0020 GeV an.

Für W und Z beide Zahlen mit 1000 multipliziert. Diese Referenzen
dienen der Nachrechnung des Maistands. Die gesonderten Angaben von CMS
und LEP im Novemberbericht bleiben unverändert.

## Herkunft der Dateien

Die ursprünglichen Adressen von H004 und H005 unter `burkhardheim.de/assets/`
antworteten am Prüftag mit HTTP 404. Die verlinkten Ersatzdateien unter
`heim-theory.com` stimmen bytegenau mit den lokalen Arbeitskopien überein.
Die [Downloadliste](../01_sources/download_manifest.csv) und das Register
enthalten die erreichbaren Adressen. Bereits archivierte Recheneingaben
samt ihren ursprünglichen URLs und Prüfsummen bleiben erhalten. Die
Dateinamen auf dem neuen Server weichen von den lokalen Namen ab.

Für H002 bis H010 wurden die Downloads anhand von SHA-256 mit den
lokalen Dateien aus dem [älteren Inventar](../01_sources/FILE_INVENTORY.csv)
verglichen. Bei H013 ist der aktuelle Vergleich mit der lokalen Datei
unten dokumentiert. Die Prüfung umfasst die Dateiinhalte, nicht die
Authentizität einer historischen Datierung.

## SHA-256 der geprüften lokalen Fassungen

```text
H005  919665561e2d8bd759802fda0ace8b08978fe95a935157368d84b322535dcb30
H013  50edcee25b22b8e098de27a8fc980b0ea6f887d424ab7ff2d28395d31f8f6045
H008  de1b2a4bd1287a40ec0d88024efcbe20769125d9d716d1dd46f6907bf5b62d66
H004  f094f56ec81d22d17c21c93ba248705dd79100828b813c72682f6a6605593849
```
