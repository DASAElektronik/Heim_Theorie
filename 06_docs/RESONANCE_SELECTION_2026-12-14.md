# Wie Gleichung (14a) die Resonanzmassen verändert

**Ein Fehler bei der Umformung von (14a) verändert beim
ρ(770)⁰ die berechnete Masse um rund 228 MeV.** Der Koeffizient a
beträgt hier genau 3. Im untersuchten Programm steht rechnerisch 4.
Mit derselben Ordnung N=8 und denselben Konstanten sinkt der Abstand
zum Tabellenwert von 227,5422 auf 0,0239 MeV.

[Interaktiver Vergleich](../07_outputs/Resonanzvergleich.html#formula-mesons) ·
[Quellen und Lesarten](../03_notes/RESONANCE_SELECTION_SOURCES_2026-12-14.md) ·
[Plan zu Auswahl und Zeiten](../00_admin/RESONANCE_SELECTION_PLAN.md) ·
[Plan zur Anregung](../00_admin/EXCITATION_READING_PLAN.md)

14.12.2026 · Etappen 69–72 · Vergleich mit Michael Wessels
[Port 887848b](https://github.com/lambdamikel/heim-mass-formula-reconsidered/tree/887848bf39902f4c40bf82693da422f9faa2e479).
Die [Reproduktion der 181 gespeicherten Zuordnungen](RESONANCE_CROSSCHECK_2026-12-14.md)
bleibt erhalten. Im Folgenden vergleichen wir mit Heims theoretischen
Tabellen. Heim hat die Auswahl der Zeilen bereits an Daten orientiert.

## 72 · Festes N ohne Suche nach der Zielmasse

In [J0033, Druck 19](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=20)
und [J0032, Druck 14](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=14)
steht als erster Summand auf der rechten Seite von (14a)

$$
\frac{P^2}{k\omega}\bigl(\omega-k(\omega-c)\bigr)
= P^2\left(\frac1k-1+\frac{c}{\omega}\right)
= P^2\left(\frac1k-\frac14\right).
$$

Die letzte Gleichheit setzt 3ω=4c voraus. Der [Port, Zeilen 134–140](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anregung_ab_initio.py#L134-L140)
geht in einem Zwischenschritt von k zu k−1 über und berechnet
P²·(1−(k−1)/4)/k. Das ergibt **P²/(4k) zu viel** vor der Division
durch T·η(q,k)⁵ᐟ². Diese Differenz verschwindet für P=0. Gerade η und Λ
können daher zur Prüfung dieser Umformung nichts beitragen.

Für das neutrale ρ mit P=2, k=1 und κ=0 ist der Divisor eins.
Die Änderung von a wirkt über W(N)=W₀·(1+aN/(N+1)+bN) auf alle
vier Zonen. Die Besetzung wechselt von (25,17,0,1) auf (23,26,32,2).
K_B wechselt von −1 auf die gedruckte 30. Bei K*(892)⁰, N=23,
sinkt der absolute Massenfehler von 91,634 auf 0,0277 MeV. K_B=29
stimmt ebenfalls. Beide Verbesserungen folgen schon aus (14a) allein.

### Wie weit trägt die Korrektur?

Für alle Rechnungen in diesem Abschnitt gelten die Ladungen aus
Etappe 69 und die vorab festgelegten Familien aus Etappe 67.
Die Referenzwerte werden erst nach der Besetzungswahl gelesen.
Wir prüfen |ΔM| ≤ 0,1 MeV und |ΔK_B| ≤ 0,5. Alle Zahlen sind
Anzahlen von Zuständen aus insgesamt 36 Mesonen und 145 Baryonen.

| Formel und Skala | Masse allein | Beide, Mesonen | Beide, Baryonen | Beide gesamt | Davon auch (9b–d) |
|---|---:|---:|---:|---:|---:|
| Portformel | 15 | 6 | 2 | 8 | 6 |
| Nur (14a) ausmultipliziert | 38 | 10 | 3 | 13 | 10 |
| Zusätzlich ϑ, η, Ladungsvorzeichen und Klammer aus (14a₁, 14b₁) | 55 | 12 | 5 | 17 | 13 |
| Wie zuvor mit dem alternativen Minus vor 5α² | 50 | 9 | 5 | 14 | 11 |
| Hauptlesart mit α und Massenskala aus H013 | 64 | 12 | 6 | 18 | 14 |

**13 der 17 gemeinsamen Treffer** in der dritten Zeile erfüllen auch
(9a) mit den Grundmassen von H013 und (9b–d). E(1420), f′(1514),
K*(1420)⁰ und N(1770)± scheitern an (9b), zwei davon zusätzlich an
(9c). Bei 36 Baryonen bleibt ein Rest größer als eins. Die letzte
Zone ist dann mit nichtnegativem Index nicht definiert. Diese Fälle
bleiben im Nenner. Weder bei Σ noch bei Δ liegt eine Masse innerhalb
des Fensters. Bei Δ(1650)⁺⁺ ist der Fehler noch rund 1.286 MeV.

Die vier zusätzlichen Änderungen sind Lesarten der Scans. Einzeln
angewandt bleibt jede bei acht gemeinsamen Treffern. Der algebraische
Fehler in (14a) lässt sich unabhängig davon belegen. Die letzte
Tabellenzeile ersetzt nur α, μ, α₊ und die Umrechnung und berechnet
α₋ dazu konsistent. Die Nᵢ und W₀ kommen weiterhin aus dem Port.
Sie ist kein vollständiger Nachbau der historischen Zahlenrechnung.

### Wie viel erklärt die letzte Zone?

Wir halten die ersten drei Zonen fest und fragen, welcher ganze Wert
von d den gedruckten K_B am besten trifft. Aus K_B=ρw−d folgt der
nächste ganzzahlige Wert zu ρw−K_B. Für diese **Rückrechnung** ergeben
sich bei der Hauptlesart 26 Mesonen und 37 Baryonen mit erreichbarem
Restintervall und passender Masse. Bei 46 der 63 liegt der berechnete
Wert W(N) außerhalb dieses Intervalls. Andere Zonenregeln sind hier
noch nicht verlangt. Die 63 sind daher keine Vorhersagequote.

Die nachträgliche Probe an N(1670)⁰ zeigt die Grenze. Mit Druckskala
bleibt nach (28,34,2) ein Rest von 1,3412. Der Tabellenwert 8 würde
d=−5 verlangen. Eine rein rechnerische Fortsetzung der Massenformel
käme dem Tabellenwert bis auf 0,0022 MeV nahe. Sie fällt aus (16)
heraus. Negative d und negatives K_B sind verschiedene Sachverhalte.

## 69 · Korrekturen zur Bezeichnung der Baryonen

Die Zeilen werden über ihre Position im [Eingabedatensatz](../04_reconstruction/alpha_audit/wessel_inputs.json)
verbunden. Wir ändern bei 61 Zuständen die Zuordnung, ohne M oder N
auszutauschen. Die Änderungen betreffen 42 geladene Σ, zwölf Δ und
sieben geladene Ξ.

| Zeile | Port | Quellenvariante |
|---|---|---|
| Σ, alle 21 Dreiergruppen | −, 0, + | +, 0, − in H013, H014 und S006 |
| Σ(2620), links | K_B=−27 | K_B=27 in allen drei Fassungen |
| Σ(3000), links | Σ⁻ | **Σ⁺**, unverändert N=136, K_B=−85 und 2994 MeV |
| Δ | neutrale Spalte angenommen | q=2 ausdrücklich im Begleittext beider Typoskripte |
| Ξ, Klammerwert | +1 | −1 bei ε=+1 aus der Grundfamilie erschlossen |

In der letzten Zeile steht im Kopf nur ±. Hier ist die Wahl eine
Annahme. Die zugehörigen Zahlen und die Kontrollserie bleiben
separat verfügbar. Bei Δ verbessert die Ladungsänderung in der
Rückwärtssuche die Zahl der mit beiden Vergleichsfenstern vereinbaren
Zeilen von 5 auf 11. Die Vorwärtsrechnung trifft bei Δ weiterhin
keine der zwölf Zeilen.

## 70 · Was übersieht die Suche?

Wir verwenden hier die Anregungsfunktion des Ports. Pro Q wird die
Besetzung mit kleinstem Suchfehler bestimmt. Erst danach wird der
Abstand zur Anregungsfunktion bewertet. Als klein gilt |Δf|<0,05.
Die folgende Tabelle zählt Zeilen, die zugleich beide Zahlenfenster,
das Restintervall und (9b–d) erfüllen.

| Verfahren | Mesonen | Baryonen |
|---|---:|---:|
| Grenzen erst am gewählten Punkt prüfen, dazu kleiner Abstand | 4 | 5 |
| Grenzen vor der Auswahl je Q prüfen, dazu kleiner Abstand | 6 | 11 |
| Alle zulässigen Punkte im Fenster, mindestens ein kleiner Abstand | 6 | 11 |
| Alle zulässigen Punkte im Fenster, W(N) selbst im Intervall | 4 | 2 |

Die bloße Restprüfung vor der Auswahl ändert keinen Sieger. Mit den
zusätzlichen Schranken gewinnen f(1270), L(1770)±, fünf Λ und
Ξ(1820)⁻. Bei f(1270) hat (26,33,54,28) zwar nur 0,0162 MeV
Massenfehler. Es scheitert an (9c). Die zulässige Besetzung
(26,34,26,0) liegt um 0,0395 MeV daneben und folgt auch direkt
aus N. Ein kleinerer Massenfehler allein kann also täuschen.

Die vollständige Suche über die erreichbaren Punkte ergibt dasselbe
Bild für die kleine Δf-Klasse. Nur vier Mesonen und zwei Baryonen
bestehen den strengeren Test mit W(N). Die direkten Vorwärtsläufe
über alle geprüften Q und κ liefern exakt dieselben Tupel wie der
Intervalltest. Die Zahl 17 in der zweiten Zeile ist zufällig auch
die Zahl der Treffer der neuen Vorwärtsrechnung in Abschnitt 72.
Die Rechenwege und Teilmengen unterscheiden sich.

### Kontrolle der Vollständigkeit

Wir testen dieselben fünf Q-Werte pro Gruppe und κ=0,1 bei
0<W₀≤10⁸ wie zuvor. Statt d pauschal zu begrenzen, bestimmen wir
aus dem verbleibenden Platz R den kleinsten ganzzahligen Wert mit
exp(−β(d+1))<R. Die Obergrenze unter (9d) ist der ganzzahlige Anteil
von ρw. Für die Rangfolge genügen die begrenzten Nachbarn von ρw−K_B
wie in [Etappe 67](RESONANCE_CROSSCHECK_2026-12-14.md).
Der erste ausgelassene u-Wert 48 bzw. 50 wird bei jedem Q über
eine Untergrenze der Masse geprüft. Für die vollständige Fenstersuche
werden alle ganzzahligen d im geschlossenen K_B-Fenster aufgezählt,
einschließlich beider Nachbarn bei einem halben Schritt.
Die Aussage gilt nur innerhalb dieser Definitionen.

## 71 · Lebensdauern und Zehnerpotenzen

Die frühere Ladungsformel, die heutige Ladungsformel, die direkte
12-Prozent-Grenze und die Grenze 0,05 für den dekadischen Logarithmus
ergeben jeweils **13** Treffer. Auch nach Rundung des Logarithmus
auf zwei Stellen bleibt es dabei. Die 15er-Liste aus der
[README](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L1638-L1651)
enthält Ω⁻ und Δ⁻. Wir erhalten +60,50 % und +13,69 %. Für 1 %
bleibt es bei 7 gegenüber 8. Eine andere interne Auswertung lässt
sich ohne den damaligen Einzelnachweis nicht ausschließen.

Bei den vier o-Zeilen von Tabelle II steht der Faktor 10⁻¹⁶ in der
Zelle und 10⁻⁸ s im Spaltenkopf. Für o⁺⁺ folgt 5,99071759·10⁻²⁴ s.
In `g_tables.py` steht ein um 10⁸ größerer Wert. Dieses Feld geht
in den geprüften Zeitlauf nicht ein. Auch Σ⁰ steht in drei Fassungen
mit verschiedenen Exponenten.

| Quelle | Σ⁰ in Sekunden |
|---|---:|
| H013, Druck 48 | 4,290802646·10⁻¹⁵ |
| S006, S. 3 | 4,2908026·10⁻¹⁹ |
| S012, `g_tables.py` | 4,2958026·10⁻¹¹ |
| Eigene Nachrechnung des Ports | 4,29089751·10⁻¹⁵ |
| Zeitreferenz in `particle.py` | 7,4·10⁻²⁰ |

Die 14 Rechnungen außerhalb der Δ-Gruppe weichen jeweils um weniger
als 0,006 % von H013 ab, auch Σ⁰. Bei o⁺⁺ und o⁰ weichen bereits
die Besetzungen der Grundzustände ab. Eine gute Reproduktion einer
gedruckten Theoriezeit kann also gleichzeitig weit vom Bezugswert liegen.

[Auswahl und Einzelwerte](../05_analysis/resonance_selection.json) ·
[Vorwärtsläufe](../05_analysis/excitation_reading.json) ·
[Zeitvergleich](../05_analysis/lifetime_sources.json) ·
[Rechenbefehle](../scripts/README.md) ·
[Tests](../tests/test_resonance_selection.py)

Die [Etappen 73–75](DELTA_INTERVALL_2026-12-14.md) prüfen die in
Anhang B gedruckte Grenzordnung mit (15a). Dort ist auch der
Unterschied der Δ-Massen bei N=134 und 137 zwischen den Typoskripten
und der Ausgabe von 2003 belegt. Hier bleiben die Zielmassen des Ports erhalten.
