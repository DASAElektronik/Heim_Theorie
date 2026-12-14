# Welche Zahlen stehen in Anhang B und in der Δ-Tabelle?

14.12.2026 · Etappen 73–75 · [Rechnung](../06_docs/DELTA_INTERVALL_2026-12-14.md) ·
[Eingaben](../04_reconstruction/alpha_audit/order_limit_inputs.json)

Wir zählen die PDF-Seiten ab 1. Die Seitenbilder wurden am Scan geprüft.
Die Buchstaben o⁺⁺, o⁺, o⁰ und o⁻ der Grundtabelle folgen im Programm
der Δ-Bezeichnung des Vergleichsprojekts. Das ist eine Zuordnung.

## Von den Grundzuständen zu L(N)

| Stelle im Typoskript H013 | Verwendung |
|---|---|
| [J0033 PDF 16–18](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=17) | Koeffizienten, Schranken (9) und Besetzung in (11). Die additive Ladungsmasse und der Term in N₃ sind getrennte Fragen. |
| [PDF 20–22](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=20) | (14a) hat am Binomialkoeffizienten für zwei Auswahlen η₁₁. Das Produkt η₁₁η₁₂ steht in (14b). Die [zweite Fassung H014](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=14) zeigt dieselbe Unterscheidung. |
| [PDF 23–25](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=23) | Druck 21, 21a und 22. Verkettung der vier Maximalbesetzungen für (15a), Hinweis zur Bandbreite, Vorzeichenwechsel (16). |
| [PDF 50–51](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=50) | Tabellen I und II. Quantenzahlen und theoretische Grundmassen. Die beiden K⁰-Zeilen haben dieselbe Grenzordnung. |
| [PDF 57–60](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=57) | Anhang B, Druck 54–57. Konstanten, N₁, N₂, N₃, N₅, N₆, W₀ und L(N). In der letzten Spalte auf [PDF 60](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=60) steht für o⁺⁺ die Zahl 35510. |

[H014 PDF 50](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=50)
bietet eine Kontrolle für W₀. Die hier geprüfte Liste der Grenzordnungen
stammt aus H013. Für o⁺⁺ sind W₀=18115,38391620, P=Q=3, κ=0,
k=q=2 und M₀=1232,91663788 MeV eingesetzt. Für k=q=2 werden die
gedruckten Zahlen (0,95891826, 0,79136728, 2,12190443) für N₁ bis N₃
und (76,73214581, 0,15580107) für N₅ und N₆ verwendet. Der Vergleich
mit den Koeffizienten des Ports ändert auch N₃. Die Frage, wie Heim
(8c) programmiert hat, bleibt offen.

Die [Zeit- und Grundmassendatei](../04_reconstruction/alpha_audit/resonance_sources.json)
liefert 19 Massen. Die zwei weiteren Massen und die Zahlen aus Anhang B
stehen in der Eingabedatei dieser Etappen. Die [Skala von H013](../04_reconstruction/alpha_audit/eta_prime_inputs.json)
liefert μ, Umrechnung, α und α₊. Wir benutzen α₋=0,00812835. Die
[Lesarten und Ladungen](RESONANCE_SELECTION_SOURCES_2026-12-14.md)
sind dokumentiert. Bei den Resonanzen bleiben die [Zielwerte aus S012](../04_reconstruction/alpha_audit/wessel_inputs.json)
bis auf die dort beschriebenen Änderungen und den folgenden separaten Vergleich erhalten.

## Zwei Nachkommablöcke in vertauschter Reihenfolge

Erst die auffällig großen, gegenläufigen Abweichungen in der Rechnung mit
dem η-Produkt gaben Anlass, die beiden Nachkommablöcke der Δ-Reihe
einzeln nachzulesen. Das ist eine nachträgliche Quellenkontrolle.
Die Zahlen in der Tabelle sind theoretische Massen in MeV.

| Beleg | N=134, K_B=59 | N=137, K_B=38 |
|---|---:|---:|
| [H013 PDF 55, Druck 52, V a](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=55) | 1949,3571 | 1965,2695 |
| [H014 PDF 46, Druck 40c, V a](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=46) | 1949,3571 | 1965,2695 |
| [S006 PDF 7, IGW 2003, V b](https://heim-theory.com/wp-content/uploads/2026/03/G_Ausgewaehlte_Ergebnisse.pdf#page=7) | 1949,2695 | 1965,3571 |
| [S012, g_tables.py, Zeilen 287–288](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L287-L288) | 1949,2695 | 1965,3571 |

Die Ordnungen, Bandbreiten und ganzzahligen Anteile stimmen überein.
Die Vorlage des Ports enthält die Abweichung bereits. Die Typoskripte
können auf derselben Vorlage beruhen. Wer die Blöcke wann vertauschte,
ist damit offen. Für N=302 steht auch in den Typoskripten 2422,5186 MeV.
Die verbleibende Abweichung von +16,68 keV hat hier keine solche Erklärung.
