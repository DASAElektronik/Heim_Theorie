# Quellen zu Sternchen und arithmetischen Mitteln

Etappe 63 vom 14.12.2026 · [Prüfplan](../00_admin/ETA_STARS_PLAN.md) ·
[Bericht](../06_docs/MESON_STARS_2026-12-14.md) ·
[Fundstellen](../01_sources/source_register.md)

Druck- und PDF-Seiten sind getrennt. Visuelle Prüfung der ganzen
relevanten Seiten, zusätzlich vergrößerte Ausschnitte der Formel,
der K⁺- und π-Listen und der historischen Massen. Die PDFs bleiben im
lokalen Quellenbestand.

## Heims Text und spätere Tabellen

| Quelle | Druck / PDF | Sichtbefund und Grenze |
|---|---|---|
| H004 · Burkhard Heim, Elementarstrukturen der Materie II, 1996 | 337 / 343, 339 / 345 | Anregungsfunktion (110), Basis und Raster (110a,b). Anpassung der Koeffizienten mit Daten von 1974. |
| H004 | 355 / 361 | Heim unterscheidet die Anpassung anhand von 1974 von Bestätigungen in den Jahren 1976 bis 1982. Fußnote 6 verweist auf die Particle Data Group. Die Rolle der Daten ist eine Angabe des Autors. |
| H004 | 372 / 377 | Die letzte Ziffer von BPQκ beträgt für η und π null, für K und μ eins. |
| H004 | 373 / 378 | Nach der Fortsetzung der Grenztabelle folgen die Resonanzen. Der Vorspann nennt den Vergleich theoretischer Werte mit empirischen Werten samt Fehlern. Für bestimmte höhere Mesonenmassen verweist Heim auf mehrere mögliche P-Zuordnungen. In der ersten η-Zeile ist die zweite Zahl unmarkiert, dieselbe dritte Zahl markiert. Es folgen der markierte Eintrag N = 9 und danach der unmarkierte Eintrag N = 12. |
| H004 | 374 / 379 | Nach der Anmerkung zu F± steht der Mittelwerthinweis. Bei K⁰ wird erneut auf markierte Terme hingewiesen. Bei K⁺ gilt derselbe Vermerk. Das Sternpaar 23 und 24 geht über einen Zeilenwechsel. |
| H004 | 375–376 / 380–381 | Das Paar 598 und 599 steht unter π⁰. Bei π± keine entsprechenden Sterne. Die nachfolgenden Baryonen und die Sonderfälle ξ, W und Z gehören nicht zur Zählung der sechs Listen. |
| H003 · Burkhard Heim, Elementarstrukturen der Materie I, 1998 | 296–298 / 302–304, „Vorschau auf Band II“ | S. 296 diskutiert auch Änderungen der Konstanten. S. 297 nennt ausdrücklich arithmetische Mittel rechnerischer Massenterme bei κ = 0. Heim bezweifelt deren direkte Messbarkeit und erwägt eine Verfeinerung von (110). Keine konkrete Liste der Paare oder der einzelnen Vergleichswerte. |
| H012 · Einführung, Heim/Dröscher/Resch, 1998 | 167–169 / 163–165 | Die Listen wiederholen die doppelte η(6), die Sternfolge und den Hinweis. Kein zusätzlicher Nachweis unabhängiger Rechenläufe. |
| S009 · I. von Ludwiger, 2001 | 35 / 35, Tabelle 3b | Die englische Tabelle wiederholt die beiden η(6) und den Mittelwerthinweis. Die Zuschreibung an die DESY-Rechnung in der Bildunterschrift belegt keine Zwischenergebnisse oder Paarformel. |

Die Vorschau in H003 setzt j = 2(2−κ) und den veränderten Koeffizienten
auf 2b/j. Im Anregungsterm werden N+2 und N−2 durch N+j und N−j
ersetzt. Im Nachsatz erwähnt der Text für κ = 1 auch N = 2 unter den
imaginären Fällen. Direkt in der gedruckten Wurzel ist dort N(N−2) = 0.
Wir rechnen nur den reellen η-Zweig mit κ = 0 und neuer Ordnung ab 4.

## M008 · Particle Data Group, April 1982

Die [Archivübersicht der PDG](https://pdg.lbl.gov/rpp-archive/index.html)
verlinkt den [Band von 1982](https://pdg.lbl.gov/rpp-archive/files/Physics-Letters-B-1982-v111.pdf).
Datenstichtag 1. Januar 1982 nach S. 1 der Tabellen, PDF 22.
Der Prüfplan 0d7e1f5 nennt den Jahrgang und die fünf Kandidaten vor
der Einsicht in die Zahlen. Die vorab genannten Teilchen sind eigene
historische Vergleiche. Es liegt kein Schlüssel vor, der die
Sternpositionen bestimmten PDG-Zeilen zuweist.

- *Meson Table* S. 9 / PDF 30 enthält η′(958) und S*(975). Der Stern
  in S* ist Teil des historischen Namens. Fußnote c auf S. 14 / PDF 35
  kennzeichnet einen Wert aus der Polposition. Der dort ebenfalls
  erklärte PDG-Stern beim Skalenfaktor hat eine andere Bedeutung als
  Heims Tabellenzeichen.
- S. 12 / PDF 33 enthält χ(3555) mit Spin 2, ψ(4160) und Υ(9460).
  Maßgeblich ist die Spalte der Masse M mit ihrer Unsicherheit.
  Die Zahl in der Teilchenbezeichnung kann abweichen. Die Breite Γ
  wird nicht als Massentoleranz verwendet.

Die übernommenen Zahlen stehen in der [Abschrift](../04_reconstruction/alpha_audit/meson_stars_inputs.json).
Die neutralen H004-Listen bleiben in der
[ursprünglichen Tabelle](../04_reconstruction/alpha_audit/neutral_resonances.json).

## SHA-256 der verwendeten Kopien

| ID | SHA-256 |
|---|---|
| H003 | 49c79028c4f5b4fee97f0541ef1655c37755c3c3c2fd3a10dd6e72cb454de459 |
| H004 | f094f56ec81d22d17c21c93ba248705dd79100828b813c72682f6a6605593849 |
| H012 | c15e28e035c97cba82e292143e9b546de5ed9a4bc81c69af42c6f7ac3a37f4a4 |
| S009 | 96e559c441cdb79415d0a675a6b1e7c4ef5463d0094e8dd05cfe3b7ab9eaf63d |
| M008 | 765a0acaf41652d703c15139b4792247105e96bfe4e2590d524be37a36e2e8bb |
