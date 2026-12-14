# Wie sind die Ladungen und Zeiten in den Quellen angegeben?

14.12.2026 · Etappen 69–72 · [Eingabe](../04_reconstruction/alpha_audit/resonance_sources.json) ·
[Auswertung](../06_docs/RESONANCE_SELECTION_2026-12-14.md)

## 69 · Originale und Tabellenausgabe

Die Seitenzahlen in der Tabelle zählen ab PDF-Seite 1. H013 und H014
sind zwei undatierte Fassungen von Burkhard Heims *Ausgewählte Ergebnisse*.
S006 ist eine Zusammenstellung des Forschungskreises Heimsche Theorie.
Die relevanten Druckzeichen wurden am Seitenbild geprüft.

| Beleg | Gelesene Stelle |
|---|---|
| [H013, J0033-b, PDF 40](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=40) | Druck 37. Klammern für geladene Komponenten, q=2 für die Δ-Zustände, Näherung z=0. Heim nennt drei unsichere Fälle. |
| [H014, J0032-a, PDF 30](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=30) | Ergänzung 27a. Ebenfalls q=2 bei Δ. Die Resonanzen wurden schon beim Erstellen der Tabelle mit empirischen Daten verglichen und ausgewählt. |
| H013 PDF 50 und 53–56, H014 PDF 44, 46–47 | Tabelle I trennt Ξ⁻ und Antiteilchen. In der Resonanzspalte V a steht nur ±. In V b stehen von links nach rechts +, neutral, −, in der ersten Zeile auch an den Zahlen. |
| [S006, IGW 2003, PDF 7–8](https://heim-theory.com/wp-content/uploads/2026/03/G_Ausgewaehlte_Ergebnisse.pdf#page=8) | V b und V c der Neuausgabe. Wieder ± bei Ξ, gleiche dreifache Spaltenfolge bei Σ. Σ(2620) hat (27)−12(26), Σ(3000) hat (−85)38(12). |
| [S012, g_tables.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L272-L324) | Die Dreiergruppe wird als −, neutral, + aufgefasst. Bei Σ(2620) steht zuerst −27. Die [berechnete Liste](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/baryon_z0_classification.txt#L66-L154) setzt Δ neutral und den zweiten Ξ-Eintrag positiv. |

Die lokale S006 entspricht bytegenau der [Vorlage von S012](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/downloads/G_Ausgewaehlte_Ergebnisse.pdf).
Die Git-Blob-ID lautet `27759f7329ad6c968c175dfa94191e2706575fc3`.
Die beiden Tabellennamen V a und V b sind damit nur innerhalb
einer Fassung eindeutig. Die Datei zu S012 bleibt unverändert.
Die Identität jeder Zeile folgt der ursprünglichen Position, auch
wenn sich das Symbol ändert. Bei Ξ ist −1 für ε=+1 eine aus der
Grundfamilie übertragene Annahme. Der Zusatz − an K*(892) in Tabelle IV
ist in der ±-Bezeichnung des Ports nicht enthalten. Bei diesen
Mesonen ist die Rechnung invariant unter dem Vorzeichenwechsel.

## 70 · Grenzen

H013 PDF 17, Druck 16, definiert (9a–d) mit den verschobenen
Besetzungen u, v, w, d. Für (9a) gilt 2μα₊N₁u³ ≤ (P+1)M₀, hier
in Energieeinheiten. M₀ kommt aus H013 PDF 51, Tabelle II. Als
Familien verwenden wir die Zuordnung der [Etappen 66–68](WESSEL_SOURCES_2026-12-14.md).
Bei ω und Φ mit Q=2 fehlt hier ein Grundpartner, daher kein Wert
für (9a). H013 PDF 23–25, Druck 21, 21a und 22, liefert (14e), die
Korrektur und das Verfahren (16). Negative Bandbreite bedeutet auf
dem Korrekturblatt, dass keine weitere äußere Anregung möglich ist.
Die strenge Anwendung von (9d) auf alle Anregungen bleibt eine Probe.

## 71 · Lebensdauern

Die [Referenzen](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/particle.py#L86-L120)
stammen aus `particle.py`. Bei K⁰ verwenden die Werte in der Liste
5,116·10⁻⁸ s. Der vorangestellte Kommentar zu K_S passt dazu nicht.
Der [Aufruf](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/heim_lifetime.py#L45-L90)
berechnet den dekadischen Logarithmus und gibt ihn auf zwei
Nachkommastellen aus. Er zählt keine Treffer bei 12 % oder 1 %.

[Commit d79113f](https://github.com/lambdamikel/heim-mass-formula-reconsidered/commit/d79113f4a3b69ae1efca0641b2b4f2f04ad7f89f)
enthält bereits die 15er-Liste. `particle.py` und `heim_lifetime.py`
sind dort im Textvergleich mit 887848b gleich. Die [frühere Ladungsmasse](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/d79113f4a3b69ae1efca0641b2b4f2f04ad7f89f/python/formulae.py#L614-L619)
wird zusätzlich isoliert nachgerechnet. Das ist keine Ausführung
des alten Programms. [Commit 2a409be](https://github.com/lambdamikel/heim-mass-formula-reconsidered/commit/2a409bee7311f4e3f533505b9e59f8587f445760)
nennt für Ω⁻ selbst einen logarithmischen Abstand von +0,21.

H013 PDF 50–51, Druck 47–48, enthält Besetzungen und Zeiten.
H014 PDF 42, Druck 39, enthält hier stattdessen eine empirische
Massenspalte. In [S006 PDF 3](https://heim-theory.com/wp-content/uploads/2026/03/G_Ausgewaehlte_Ergebnisse.pdf#page=3)
und H013 gilt der Spaltenfaktor 10⁻⁸ s zusätzlich zu den einzelnen
Zehnerpotenzen. Wir vergleichen die längere K⁰-Zeit. Die vier
o-Zeilen werden wie in S012 den vier Δ-Grundzuständen gegenübergestellt.
[`g_tables.py`](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L79-L106)
enthält separate Tabellenzeiten, die von `particle.py` unabhängig sind.

## 72 · Lesart von (14)

[H013 PDF 20–22](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=20),
Druck 19 bis 20a, und [H014 PDF 14–16](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=14),
Druck 14 bis 15a, werden dem [Rechenweg von S012](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anregung_ab_initio.py#L105-L201)
gegenübergestellt. Die Relation 3ω=4c steht in H013 PDF 16, (8c₁).
Den Buchstaben vor a bezeichnen wir einheitlich mit T.

- (14a) enthält ω−k(ω−c). Die Abweichung ist algebraisch prüfbar.
- In (14a₁) steht links κ. Das Zeichen im kleinen Nenner rechts
  lesen wir als ϑ wie in (14b). Das überdruckte Vorzeichen vor
  5α² wird in beiden Varianten gerechnet. Für κ=0 setzen wir T=1.
- In (14b₁) lesen wir 3πη im Zähler, εqₓ im Summanden mit (3−P)
  und die zweite runde Schlussklammer der Folgezeile als Ende des
  mit P/k³ multiplizierten Ausdrucks. Die Ergänzung auf dem
  Zusatzblatt bleibt in beiden Varianten enthalten.

Die letzte Gruppe sind begründete Lesarten. Die Seiten teilen
Satzmerkmale und bilden keine unabhängigen Bestätigungen.
Die α- und Massenskala in der Zusatzprobe stammt aus
[Etappe 65](ETA_PRIME_SOURCES_2026-12-14.md). W₀ und die Nᵢ bleiben
aus dem Port. Zum Beispiel steht in H013 PDF 58 für N₃(2,2)
der Wert 2,12190443, im Port rund 2,01677571. Damit bleibt
die Δ-Rechnung auch nach Korrektur von (14a) eine Mischrechnung.

### SHA-256 der drei geprüften Dateien

```text
H013  50edcee25b22b8e098de27a8fc980b0ea6f887d424ab7ff2d28395d31f8f6045
H014  24d143dcd97a80056ce2abb42a39a1fc4377f540f22876d51be3fb61e6c6bbfe
S006  5c408ba0e408de69567e3e3d536b58e11f94946eaff53f6db4b492451f97b160
```
