# Quellen zu η′(958) in Tabelle IV

14.12.2026 · [Prüfplan](../00_admin/ETA_PRIME_PLAN.md) ·
[Transkription](../04_reconstruction/alpha_audit/eta_prime_inputs.json) ·
[Auswertung](../06_docs/ETA_PRIME_2026-12-14.md)

## Die beiden Typoskripte

Burkhard Heim, *Ausgewählte Ergebnisse einer einheitlichen Quantenfeldtheorie
der Materie und Gravitation*. [H013, J0033-b, 61 PDF-Seiten](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf)
und [H014, J0032-a, 50 PDF-Seiten](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf).
Die Buchstaben belegen keine zeitliche Reihenfolge. Die folgenden
PDF-Nummern zählen ab der ersten Datei-Seite. Bei abweichender Zählung
steht die Druckseite vor dem Schrägstrich. Die Formeln und Tabellen
wurden am Seitenbild geprüft.

| Stelle | H013 | H014 |
|---|---|---|
| Konstanten, μ und Umrechnung | PDF 3 | PDF 3 |
| Massenansatz, (4a), (5), (6), (8c), (9), (11)–(14) | S. 12–20 / PDF 13–21 | S. 8–15 / PDF 8–15 |
| Ergänzung zu (14d), (14e), Korrektur zu (14e) | S. 20a–21a / PDF 22–24 | S. 15a–16a / PDF 16–18 |
| Vorzeichenwechsel und (16) | S. 22 / PDF 25 | S. 17 / PDF 19 |
| Feinstrukturkonstante | (22), S. 33–34 / PDF 36–37 | (21), S. 26–27 / PDF 28–29 |
| Grundzahlen, Grundmasse, Anregungen | Tabellen I, II, IV auf S. 47, 48, 50 / PDF 50, 51, 53 | S. 38, 39, 40a / PDF 41, 42, 44 |
| Anhang mit numerischen Koeffizienten | S. 54–57 / PDF 57–60 | PDF 48–50 |

H013 PDF 11 und 33 ergänzen die Definitionen zu μ und φ. Bei φ
betrifft der Unterschied hier nur N=0. H013 S. 36–37 / PDF 39–40
beschreibt die Näherung z=0, die Auswahl aus zahlreichen Termen
nach Vergleich mit den Daten und die Bedeutung der Unterstreichung.
Heim äußert selbst Vorbehalte zur η′-Zeile. H014 PDF 28–29 behandelt
die offene Spinänderung. Die Korrekturblätter beschränken (14d)
auf die stufenweise Anregung. Für weitere äußere Schritte gilt
K_B > 0. Der Grundtest (9d) lässt auch den Grenzfall K_B = 0 zu.

Beide Tabellen IV geben η′ mit unterstrichenem N=144, K_B=28
und 956,8400 MeV an. Die zehn Zeilen mit P=0 sind in Druckreihenfolge
übernommen, einschließlich des negativen K_B bei 170 und der
nachfolgenden kleineren Ordnung 153. Unterstrichen sind 144, 170,
253 und 255. Die Masse steht in der theoretischen Spalte. Die
Bezeichnung in Klammern benennt das Teilchen und ist kein Zielwert.

## Der Unterschied bei N₃

Die [frühere Transkription von (8c)](../04_reconstruction/alpha_audit/reviews/ALPHA3_MANUSCRIPT_ORIGIN_REVIEW_2026-09-06.md)
zeigt die Klammerung. Der Faktor k−1 multipliziert nur den ersten
Teil des Logarithmus. Im zweiten Teil bleibt bei q=0 die Kombination
1+√η₀₁ = 2 erhalten. Die Zahlen im Anhang führen dagegen auf N₃=2.
Aus dieser Abweichung allein folgt keine eindeutige Textkorrektur.

- [S010 · Javier Mazzone, Schreiben vom 17.11.2009](https://burkhardheim.de/media/f/3048da6e-e831-5367-81ae-0771f7f12a67).
  PDF 1–3. Er vergleicht eine ältere Gleichung (IX) mit (8c).
  PDF 2 liefert für k=1 und q=0 den Wert 1,9571855627151193.
  Auf PDF 3 multipliziert er versuchsweise den zweiten Exponententerm
  mit q und erhält 2. Die Schlussfragen lassen die Änderung offen.
  Der neutrale Fall allein kann den Faktor q nicht beweisen.
- [S011 · Javier Mazzone, Heim Mass Calculator 1989](https://burkhardheim.de/media/f/fa7448a9-d0a9-5139-907e-fc08f40e940d).
  Einseitige Mathcad-Ausgabe v1.0 vom 06.10.2009, im Kopf als
  „Script 1989 version a (43 pages)“ bezeichnet. Die Seitenzahl
  identifiziert das Dokument nicht eindeutig mit H014. Die Konstanten,
  die erste Zeile mit (18,22,17,14) und die Werte von a₃, W₀ und
  M stimmen mit der H014-Gegenrechnung bei N₃=2 auf Druckgenauigkeit
  überein. Das Blatt enthält keine Rechnung für N=144.

Eine ergänzende methodische Unterscheidung ergibt sich aus dem öffentlichen
[Vergleichsprogramm resonance_wscan.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/main/python/resonance_wscan.py)
(Git-Blob `3c9e93f373f1130666fa5e7675cb82eb8bb64652`).
`match_sector` sucht unter erreichbaren Besetzungen zuerst nach
kleinem Bandbreitenfehler und dann nach kleinem Massenfehler.
Damit beantwortet es eine andere Frage als die Vorwärtsrechnung
mit vorgegebenem N. Für unsere Zahlen wurde kein fremder Code ausgeführt.

## Lokale Prüfsummen

Die PDFs verbleiben lokal in `01_sources/heim_primary/eta22_context/`
und `01_sources/heim_secondary/eta65/`. SHA-256 der geprüften Dateien

```text
H013  50edcee25b22b8e098de27a8fc980b0ea6f887d424ab7ff2d28395d31f8f6045
H014  24d143dcd97a80056ce2abb42a39a1fc4377f540f22876d51be3fb61e6c6bbfe
S010  779f1d2aef52ae5efa5d3094970f7fc5ecfe1a6c23314bf50d1c99d24c93a1db  Mazzone_2009_N3.pdf
S011  9b699917c70b7785c0d704ac1e1be88e59cdafc8253a4afbfc99ff8f259760d2  Mathcad_2009_N3.pdf
```
