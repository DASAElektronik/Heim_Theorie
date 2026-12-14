# Wie aus der Resonanzordnung vier Zonen werden

Etappe 59 vom 14. Dezember 2026 · FIND-066 ·
[Interaktive Darstellung](../07_outputs/Heims_Theorie.html) ·
[Rechenwerte](../05_analysis/eta_resonance_results.json) ·
[Prüfplan](../00_admin/ETA_RESONANCE_PLAN.md)

**Die Zonenauswahl erklärt die Ganzzahlen für η(6) und η(373).** Die beiden
gedruckten Energien bleiben bei halber letzter Druckeinheit unvereinbar
mit einer gemeinsamen Skala. Die Lücke beträgt rund 34,02 µeV in der
Skala S. Sie ist keine Energiedifferenz zwischen zwei Teilchen.

![Die vier Summen für η bei N gleich 6](../07_outputs/figures/eta_zonen.png)

Die HTML-Datei lässt sich lokal im Browser öffnen. Unter **Raumidee**
kann man die Projektion eines Würfels mit drei bis sechs Dimensionen
drehen. Sie veranschaulicht, wie zusätzliche Richtungen hinzukommen.
Sie bildet weder die Metrik noch den imaginären Charakter der beiden
Zusatzkoordinaten ab. **Grundmuster** zeigt die 25 gedruckten Zeilen
einschließlich des zusammengefassten π±-Paars. **η-Resonanzen** berechnet
den Verlauf für das neutrale η-Meson. Die geometrischen Symbole stehen
für Potenzen. Eine räumliche Teilchenform wird damit nicht postuliert.

## Zwei Resonanzen Schritt für Schritt

Die vier verschobenen Besetzungen heißen hier xⱼ. Heim schreibt N₍ⱼ₎.
Für η gilt x = n + (3,3,2,1). Das einzelne N ist die Ordnung. Der Buchstabe
m steht hier für die dimensionslose Summe der vier Beiträge.

| Ordnung N | W₁ gerundet | x | n | G₁ + G₂ + G₃ + G₄ | m |
|---:|---:|---|---|---|---:|
| 0 | 9.905,002481 | 21, 25, 19, 17 | 18, 22, 17, 16 | 53.361 + 5.525 + 190 + 17 | 59.093 |
| 6 | 14.944,490902 | 24, 33, 31, 2 | 21, 30, 29, 1 | 90.000 + 12.529 + 496 + 2 | 103.027 |
| 373 | 48.707,931881 | 36, 45, 26, 0 | 33, 42, 24, −1 | 443.556 + 31.395 + 351 + 0 | 475.302 |

Für N = 6 bleiben nach Abzug von 24³, 33² und 31 rund 0,490902 übrig.
Der negative dreifache Logarithmus dieses Rests beträgt 2,134535.
Abschneiden ergibt 2. Bei N = 373 führt ein Rest von 0,931881 zu
0,211649 und damit zu 0. Der negative vierte Parameter n₄ = −1
entspricht also einer leeren vierten Zone.

| N | Druck in MeV | Rechnung mit Buchkonstanten in MeV | An η(0) kalibriert in MeV | Kalibriert minus Druck in eV | Halbe letzte Stelle in eV |
|---:|---:|---:|---:|---:|---:|
| 0 | 548,8072 | 548,821888410 | 548,807200000 | 0 als Eingabe | 50 |
| 6 | 956,8302 | 956,855679983 | 956,830071149 | −128,85 | 50 |
| 373 | 4414,214 | 4414,332344021 | 4414,214200910 | +200,91 | 500 |

Für eine Rundung zur nächsten gedruckten Stelle fordert η(6) mindestens
2321,794650917 eV für S. η(373) erlaubt höchstens 2321,794616896 eV.
Bei einer ganzen Stelle überschneiden sich die Intervalle. Die
zusätzliche Breite ist eine Sensitivitätsprüfung. Die ursprüngliche
Rundungsregel bleibt unbekannt.

## Modellkarte und Quellen

Quelle ist H004, Burkhard Heim, *Elementarstrukturen der Materie*, Band II,
1996. Visueller Seitenabgleich am 14.12.2026. SHA-256 und Rollen der
Tabellenspalten stehen bei den [Grundmassen](../04_reconstruction/alpha_audit/book_mass_inputs.json).
Die [Resonanzen](../04_reconstruction/alpha_audit/neutral_resonances.json)
bleiben in Druckreihenfolge. Alle Prüfziele waren vorab aus
[Etappe 58](FIELD_COEFFICIENT_2026-12-14.md) bekannt. Der neue
[Prüfplan](../00_admin/ETA_RESONANCE_PLAN.md) wurde in 62242ad festgelegt.

| Druckseite | PDF-Seite | Verwendung |
|---|---|---|
| viii–ix | 7–8 | Sechsdimensionaler Raum, Quantelung und Ziele im Vorwort. Das abstrakte Gitter V₆ von Zustandszahlen in (101a) und (102) ist davon zu unterscheiden |
| 277–278 | 283–284 | (98b–e), feste Verschiebungen, neutrale Gewichte und Summen |
| 302 | 308 | (105) sowie gedruckte Kopplungen und Kehrwerte |
| 328–330 | 334–336 | (107a), Strukturpotenz und (108) |
| 334–341 | 340–347 | (109–110c), empirischer Bezug zu CERN-Daten von 1974 auf S. 336, Auswahl und TRC |
| 343–348 | 349–354 | (111–114), Energie, Grenzwerte und unbekannte Änderungen der Quantenzahlen |
| 372–374 | 377–379 | Grundmuster, Grenzordnung 2488, Grenzmasse 35354,49 MeV, η-Einträge und Mittelwerthinweis |

### Fester Zweig und Algorithmus

1. B = P = Q = κ = q = 0, k = 1. Alle Yᵢ = 1. Spin und Ladung bleiben
   fest. Diese Annahme begrenzt die Aussage, denn (114) lässt Änderungen
   offen. In (98c) ergeben sich Einheitsgewichte, in (111) gilt Φ = 0.
2. Im Hauptlauf sind 1/α = 137,03596147 und 1/β = 1,00001363 die festen
   Druckeingaben. Die beiden Kontrollläufe verwenden das direkte
   Druckpaar (0,007297354572 und 0,99998637) oder die berechneten
   Lösungen von (105). Wir variieren keine letzte Stelle der Kopplungen.
3. Mit ξ = (1 + √5)/2, der Eulerzahl e und h = π/(π⁴+4)^(1/4) als
   Kurzzeichen für Heims externe η-Konstante reduzieren sich die
   dimensionslosen Größen auf die folgenden Ausdrücke.

~~~text
A₁₁ = (π e ξ²)² (1 − 4πα²) / (2h²)
W   = (38 + exp(−1/3)) (1 + A₁₁)
a   = β [ξ (2 + (ξα)²) − 2β] / (2β − α)
b   = α (β − α) √(3/2)
W₁  = W (1 + f(N))
f   = aN/(N+2) + b√(N(N−2))     für N ≥ 2
~~~

Bei N = 0 ist f = 0. Bei N = 1 hebt der Zusatz in (110) den imaginären
Term für die Hauptwurzel auf, sodass f = a/3 bleibt.

4. Aus W₁ nacheinander die größte passende dritte, zweite und erste
   Potenz einer nichtnegativen ganzen Zahl entfernen. Für den Rest
   R > 0 gilt x₄ = floor(min(x₃, −3 ln R)). Bei R = 0 greift der Deckel
   x₃. Die auf S. 341 erwähnte Ausnahme für Neunerfolgen hat keine hier
   identifizierte numerische Schwelle. Wir schneiden gewöhnlich ab.
   Nach diesem Schritt beträgt der Rest der Gleichung (108) links minus
   rechts bei 6 und 373 rund 0,022516 bzw. 0,068119. Die ganzzahlige
   Auswahl garantiert keine exakte Gleichheit. Siehe auch die
   [Prüfung zu (108)](EQ108_STATUS_2026-09-07.md).
5. Die vier Beiträge sind die Summen von j³, j², j und 1, jeweils
   von j = 1 bis xⱼ der betreffenden Zone. E = 4 S m nach (98e) und
   (112). Die Skala aus [Etappe 57](BOOK_MASS_SCALE_2026-12-14.md)
   beträgt 2321,856600656723 eV. Die alternative Kalibrierung verwendet
   548807200 eV / 236372 aus der gedruckten η-Grundmasse. Für den
   Intervalltest werden die Druckbreiten der Grundmasse und der
   jeweiligen Resonanz als exakte Brüche berücksichtigt. Die Intervalle
   sind Rundungsbereiche, keine statistischen Fehler.

## Alle 35 gedruckten η-Positionen

Die Tabelle enthält 34 verschiedene N. η(6) erscheint zweimal, einmal
mit Stern. Alle acht markierten Positionen bleiben enthalten. S. 374
erwähnt einen Mittelwert, gibt hier aber keine nachrechenbare Vorschrift
für die acht Fälle. Die Zählung bezieht sich auf Tabellenpositionen.

| Kopplungen | m einzeln möglich, halbe Stelle | m einzeln möglich, ganze Stelle | Energie trifft halbe Stelle, feste Buchskala | Energie trifft halbe Stelle, fest an η(0) kalibriert |
|---|---:|---:|---:|---:|
| Gedruckte Kehrwerte | 34 | 35 | 0 | 23 |
| Direktes Druckpaar | 34 | 35 | 0 | 23 |
| Lösungen aus (105) | 9 | 9 | 1 | 7 |

Die ersten beiden Spalten lassen S für jede Tabellenzeile innerhalb des
Grundmassenbereichs variieren. Die letzten beiden halten S fest. Bei
halber Stelle hat η(813)* im Hauptlauf keinen zulässigen ganzzahligen
Index. Bei ganzer Stelle ist sogar ein gemeinsamer Bereich für η(0)
und alle 35 Einträge möglich, rund 2321,794768505 bis 2321,794870537 eV.
Diese Aussage gilt nur für die η-Reihe. Sie verwendet keine Bindung
durch andere Grundmassen oder Feldwerte.

Das Lösen von (105) verändert bei η(6) und η(373) jeweils nur x₄.
Statt 2 und 0 ergibt sich jeweils 1. Die neuen Summen sind 103026 und
475303. Damit ist die Unterscheidung der beiden Kopplungsquellen
unmittelbar an den ganzen Zahlen prüfbar.

### Strukturprüfung

Die direkten Bandbreiten aus (107a) sind x₁³ − G₂, x₂² − G₃ und
x₃ − x₄. Bei η(6) sind sie (1295, 593, 29), bei η(373)
(15261, 1674, 26). In der übrigen Reihe treten zwei Situationen auf.

- Eine negative Bandbreite liegt vor bei N = 21, 57, 62, 70, 71, 108,
  235, 266, 285, 287, 813, 814, 838 und 845. Zum Beispiel ergibt sich
  bei η(21) für die zweite Zone −6515.
- Bei N = 9, 36, 130, 307 und 317 ist das Minimum null. Der Sonderfall
  des Zusammenbruchs einer Zone auf S. 328 bleibt gesondert zu prüfen.

Die Auswahl wird bei keinem dieser Fälle umgeschrieben. Eine positive
Bandbreite allein begründet ebenfalls keine physikalische Zuordnung.

## Grenzmasse und letzte Ordnung

Die Kontrolle der Grenze war geplant. Die konkrete Abrundung der
Zwischenwerte wurde **nach** dem ersten Vergleich mit N = 2488 ergänzt.
Sie ist eine eigene Lesart. Heim unterscheidet auf S. 347 ausdrücklich
die letzte ganzzahlige Anregung M_L und das Maximum M_max.

Mit μ₊ = 4μα₊ und m₀ = 59093 folgt aus (113) für die erste verschobene
Grenzbesetzung x₁³ = 4m₀ vor dem Abrunden. Nacheinander die jeweils
größte ganze Zahl mit x₁³ ≤ 4m₀, G₂ ≤ x₁³ und G₃ ≤ x₂² wählen.
Schließlich x₄ = x₃ setzen. Der Zielwert aus (113b) liegt mit rund
234672 zwischen W₁(2488) ≈ 234597,293 und W₁(2489) ≈ 234685,173.

| Größe | x | m | E mit η(0) in MeV |
|---|---|---:|---:|
| Letzte Ordnung 2488 | 61, 87, 47, 3 | 3.800.312 | 35294,173385 |
| Grenzbesetzung | 61, 87, 122, 122 | 3.806.806 | 35354,484318 |

Die Differenz umfasst 6494 Schritte. Die berechnete Grenzenergie liegt
5,682 keV unter dem Druckwert. Eine halbe letzte Stelle entspricht
5 keV. Der Grenzindex ist mit dem Rundungsbereich der Grundmasse
vereinbar, deren fester Mittelwert verfehlt die Druckrundung knapp.

## Reproduktion und offene Quelle

[Rechner](../scripts/audit_eta_resonance.py) ·
[Grafikerzeugung](../scripts/build_eta_visual.py) ·
[Tests](../tests/test_eta_resonance.py) · [Aufrufe](../scripts/README.md)

Die Auswertung vergleicht 60 und 90 Dezimalstellen. Für alle gedruckten
Ordnungen und drei Kopplungsprofile bestätigt der allgemeinere Rechner
aus Etappe 55 die Zonen, die Bandbreiten und 4m. Als Gegenprobe zur
Auswahl wird in den Tests die Summe der Potenzen direkt gebildet.

Die Suche nach den beiden Zahlenfolgen in den sieben lokalen
Textauszügen unter 07_outputs/extracted_text ergab nur die gedruckten
H004-Stellen. Die Suche schließt unerschlossene oder fehlerhaft erkannte
Scans nicht aus. Gesucht bleiben ungerundete Ausgaben, die tatsächlichen
Eingaben, der Umgang mit negativen Bandbreiten und die genaue
Mittelwertvorschrift. Ein Vergleich mit heutigen Messdaten ist hier
nicht Gegenstand der Prüfung.
