# Auf welchen Grundlagen beruhen die ersten 15 Etappen?

14. Dezember 2026 · Etappe 80 · Ausgang `68ec4e1` · [Ansicht für den Browser](../07_outputs/Grundlagen.html) · [Zahlengrenzen](../05_analysis/early_foundations.json)

**Zwei Ergebnisse sind für die weitere Forschung besonders wichtig.**
Die Reihenfolge der Rundung kann mehrere scheinbare Abweichungen im
Typoskript erklären. Bei der Auswahl der Konfigurationen bleibt dagegen
ein Unterschied, der weit über Rundung hinausgeht. Er entscheidet unter
anderem darüber, ob das Paar (2, 2) die geprüfte Bedingung erfüllt.

Unsere eigene α-Routine hatte einen Fehler am Rand ihres Definitionsbereichs.
Die Korrektur lässt die bisher gespeicherten Werte unverändert.
Die acht älteren α-Profile wurden mit einem [neuen Rechner](../scripts/audit_early_foundations.py)
ohne Importe aus den früheren Rechenmodulen gegengeprüft.

## 1 · Wie kommen die letzten Stellen in J0033 zustande?

Im [Typoskript J0033, Gleichungen (7a,b)](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=15)
steht mit unserer Indexreihenfolge (q,k)

$$
\eta_{qk}=\left(1+(4+k)(q/\pi)^4\right)^{-1/4},\qquad
\vartheta_{qk}=5\eta_{qk}+2\sqrt{\eta_{qk}}+1.
$$

Der Fall (1,0) wird als η und ϑ ohne Indizes geschrieben.
In [Anhang B](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=57)
stehen beide Spalten mit acht Nachkommastellen. Bei voller Präzision
passen alle vier η-Werte, aber keiner der vier ϑ-Werte zur üblichen
Rundung. Wir haben daraufhin zwei Varianten ausprobiert. Jeder
Rundungsschritt behält acht Nachkommastellen und rundet bei genau
halber letzter Stelle auf. π wird in allen drei Fällen mit derselben
hohen Genauigkeit verwendet.

| Größe | Im Druck | Nur am Ende | Zuerst η | Erst η, dann √η |
|---|---:|---:|---:|---:|
| ϑ | 7,93991266 | 7,93991267 | 7,93991266 | 7,93991266 |
| ϑ₁₁ | 7,92534503 | 7,92534502 | 7,92534503 | 7,92534503 |
| ϑ₁₂ | 7,91095114 | 7,91095117 | 7,91095115 | 7,91095114 |
| ϑ₂₂ | 7,04779227 | 7,04779224 | 7,04779226 | 7,04779227 |
| 1/α′ aus (3) | 137,03803013 | 137,03803001 | 137,03803010 | 137,03803013 |
| α₊ aus (4a) | 0,01832211 | 0,01832212 | 0,01832213 | 0,01832213 |
| α₋ aus (4a) | 0,00812835 | 0,00812835 | 0,00812835 | 0,00812835 |

**Beispiel für die vierte Zeile.** Die Rundung von η₂₂ ergibt
0,84242385. Die Wurzel aus diesem Wert ergibt gerundet 0,91783651.
Damit ist `5 × 0,84242385 + 2 × 0,91783651 + 1 = 7,04779227`.
Entscheidend ist, dass bereits die Wurzel mit dem gerundeten η rechnet.

Die Stellen lassen sich auch außerhalb dieser vier Zeilen vergleichen.

- [Gleichung (3), PDF 12](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=12)
  gibt `1/α′ = (2π)⁵/(9ϑ)`. Das Ergebnis mit ϑ aus der letzten
  Spalte stimmt bis zur letzten Stelle. Die früher in Band I (29a)
  bestätigte Näherung 137,038 bleibt bei allen Varianten gleich.
- Die sechs geladenen Einträge N₁ und N₂ aus
  [(8a,b)](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=16)
  und [Anhang B, PDF 58](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=58)
  passen bei derselben Zwischenrundung. Fünf passen bereits ohne sie.
  Für (q,k) = (2,2) wechselt N₁ von 0,95891825 auf 0,95891826.
  Bei (1,2) ergibt sich für N₁ genau 0,996278085. Hier entscheidet Aufrunden
  bei einer abschließenden Fünf zugunsten des Druckwerts 0,99627809.
  Die N-Tabelle beschriftet die Spalten in der Reihenfolge **(k,q)**.
- [Gleichung (4a), PDF 14](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=14)
  liefert einen Gegenfall. Bei α₊ vergrößert sich der Abstand von einer
  auf zwei Einheiten der letzten Stelle. Für ⁶√η und √(2η) wurden keine
  zusätzlichen Rundungsregeln eingeführt. α₊ und α₋ bezeichnen hier
  Massenfaktoren. Die beiden Lösungen der Feinstrukturgleichung in
  Abschnitt 3 sind andere Größen.

Insgesamt passen 10, 12 und 16 der 17 verglichenen Einträge. Darin
stecken vier η-Werte und mehrere davon abhängige Größen. Die Auswahl
der Rundungsfolge erfolgte **nach Kenntnis der Zahlen**. Die vierte
Nachkommastelle von ϑ₁₁ ist im Scan übertippt. Wir lesen sie als 3.
[Die zweite Fassung, PDF 48](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=48)
zeigt an dieser Stelle eine ähnliche Spur. Die beiden Tabellen zählen
als ein Zahlenvergleich. Ein Rechenprotokoll mit den Zwischenwerten
könnte die historische Reihenfolge klären. Die vorhandenen Profile
für Grundmassen und Resonanzen bleiben unverändert.

## 2 · Welche Zustände lässt die Auswahl zu?

[![Ladungszahl q und Konfiguration k für beide Rechenwege](../07_outputs/figures/auswahl_98a.svg)](../07_outputs/Grundlagen.html)

In [Band II, Druck 268–269](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=274)
setzen wir zur Lesbarkeit `a = η_q0`, `e = η₁₀` und `x = 1/η_qk`.
Im Folgenden steht e für diesen Hilfswert. Für die positive Ladungszahl q
und ganzzahliges k ≥ 1 gelten unter der im Buch als spekulativ
bezeichneten Zuordnung `Fᵢ = Vᵢ` und `Gᵢ = Qᵢ`

$$
V_1=ax,\quad V_2=\frac{(1+\sqrt a)^2}{4e},\quad
Q_1=\frac{a^2}{\sqrt e},\quad Q_2=\sqrt e.
$$

Die erste Bedingung verlangt `V₂ − V₁ + Q₂ − Q₁ > 0`. Daher muss
`ax < V₂ + Q₂ − Q₁` gelten. Die nächste gedruckte Zeile kehrt das
Zeichen um. Die darauf folgende detaillierte Schranke verlangt wieder
ein Kleinerzeichen und enthält zusätzlich einen Faktor a vor Q₂.

| Weg | Rechte Seite für ax | Folge bei q = 2 |
|---|---|---|
| Erste Bedingung, unsere Bezeichnung aD | V₂ + Q₂ − Q₁ | k < 8,397876839… |
| Gedruckte Schranke, unsere Bezeichnung aB | V₂ + aQ₂ − Q₁ | k < 1,963489198… |

Die Differenz `(1−a)Q₂` ist für q > 0 positiv. Beide rechten Seiten
sind positiv. Mit `(ax)⁴ = 1 + k/(4 + (π/q)⁴)` wird aus jeder Grenze
`ax < T` die Bedingung `k < (T⁴ − 1)(4 + (π/q)⁴)`.
In der [Ergebnisdatei](../05_analysis/early_foundations.json) stehen
`B` und `D` für diese k-Grenzen, dort jeweils mit Unter- und Obergrenze.
Die ganzzahlige Auswahl erfolgt vor der Ausgabe gerundeter Tabellenwerte.

Die gedruckte Schranke erlaubt genau (1,1), (1,2), (2,1) und (3,1).
Für q = 2 gibt der Text `2 < u₂ < 3` an. Die Rechnung ergibt
hingegen eine Grenze unter 2. Der früher ermittelte Widerspruch
bei (2,2) bleibt bestehen.
[Band II, (100a) und (101a)](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=293)
nennt `|qₓ| = q` und im Quartett 12 eine Komponente +2 bei k = 2.
In [(101b) auf Seite 291](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=297)
heißt diese Komponente Δ⁺⁺.
Die bloße Angabe der Maxima in (98a) würde das Paar zulassen.
Einzelne Maxima entscheiden nicht, ob jede Kombination erlaubt ist.

### Warum ein bloßer Vorzeichenwechsel nicht genügt

Die frühere [Prüfung der Konfigurationen](CONFIGURATION_SELECTION_2026-09-06.md)
hatte die Grenze aus den Potenzialen bereits berechnet. Jetzt lässt
sich für **jedes ganze q ab 5** zeigen, dass die erste Bedingung allein
mindestens k = 1 bis 5 zulässt. Ein endlicher Suchlauf wäre dafür
unzureichend.

Aus `3 < π < 22/7` folgt `49/50 < e < 1` und
`0 < a < 9/20` für q ≥ 5. Denn `e⁴ > 81/85` und
`a < π/(q√2) < 22/49`. Wegen `4a³ < e` gilt
`√a/2 > a²/√e`. Ausmultiplizieren liefert damit

$$
aD=\frac{1+2\sqrt a+a}{4e}+\sqrt e-\frac{a^2}{\sqrt e}
>\frac14+\frac{49}{50}=\frac{123}{100}.
$$

Für k ≤ 5 gilt `(ax)⁴ < 1 + 5/4 = 9/4 < (123/100)⁴`.
Damit ist `ax < aD` bewiesen. Dagegen ist
`aB = (1+√a)²/(4e) + a√e − a²/√e` höchstens
`(1+84/125)²/(4 × 49/50) + 9/20 − (9/20)² = 470723/490000 < 1`.
Hier ist `a − a²` bis 9/20 wachsend. Für positives k ist ax größer als 1.

Die erste Bedingung begrenzt q allein also nicht nach oben. Der
Schluss setzt keine zusätzliche Einschränkung an q aus anderen Teilen
der Theorie voraus. Er liefert weder eine neue Teilchenliste noch eine
historisch autorisierte Korrektur des Buchs.

## 3 · Wie sicher sind unsere eigenen α-Rechnungen?

Setzt man `t = α²`, so wird `α√(1−α²) = R` zu
`t(1−t) = R²`. Die beiden Lösungen für t ergänzen sich zu 1.
Damit lässt sich jedes gedruckte Wertepaar prüfen, ohne dass wir die
rechte Seite R oder den gemeinsamen Faktor Y₃ kennen müssen.

Wir geben jeder Zahl den Spielraum einer halben letzten Druckstelle in
beide Richtungen. Bei Kehrwerten werden anschließend die Intervallgrenzen
invertiert und ihre Reihenfolge vertauscht. Hier steht, um wie viele
Millionstel die Quadratsumme selbst dann über 1 liegt. Die Grenzen
in der Tabelle sind nach außen gerundet.

| Zahlenpaar | Untergrenze | Obergrenze |
|---|---:|---:|
| [1982, PDF 4](https://burkhardheim.de/assets/Massenformel_nach_B_Heim_1982.pdf#page=4), aus Kehrwerten | 25,98194 | 26,00195 |
| [1989, B62](https://burkhardheim.de/assets/Erweiterte_Massenformel_Nach_Heim_1989.pdf#page=9), direkt | 25,03195 | 25,03196 |
| 1989, aus Kehrwerten | 24,75195 | 24,95196 |

Auch beim paarweisen Multiplizieren der 1989 gedruckten Werte mit ihren
jeweiligen Kehrwerten bleiben **beide Produkte größer als 1**. Diese
fünf Vergleiche nutzen allein die Dezimalzahlen im Druck. Sie entscheiden
weder über die Ursache noch über eine Korrektur des Quelltexts.

**Unabhängiger Rechenweg.** Die vier Varianten für Indexfolge und
Korrekturterm der [ersten Etappe](ALPHA_AUDIT_2026-09-06.md) wurden mit
mathematischem π und mit der gedruckten Zahl 3,1415926535 neu gerechnet.
Der Rechner verwendet exakte Brüche, schließt π durch benachbarte
Partialsummen der Machin-Formel ein und begrenzt Wurzeln durch
ganzzahlige Quadrate oder Intervallhalbierung. Für t halbiert er das
Intervall von 0 bis ½. Das vermeidet den Subtraktionsverlust bei
kleinem R. Bei allen acht Varianten liegen die früheren Ergebnisse
für **beide Kehrwerte** in den auf 35 Nachkommastellen ausgegebenen
Grenzen. Keine trifft das jeweilige Druckintervall von 1/α₊. Die
Eingabezahlen und die Auswahl der Lesarten sind beiden Rechnungen
gemeinsam. Fehler darin könnten beide Verfahren betreffen.

### Zwei Korrekturen am bisherigen Rechner

1. **Doppelwurzel.** Bei R = ½ müssen die beiden Ausgaben exakt
   übereinstimmen. Früher wurde ein Wert über die Wurzel, der andere
   über Division berechnet. Bei 40 und 50 Stellen lag der als kleiner
   bezeichnete Wert um eine letzte Stelle höher. Jetzt gibt die
   Routine denselben gerundeten Wert zweimal zurück. Kurz vor ½
   verwendet sie die faktorisierte Diskriminante. Lassen sich zwei
   verschiedene Lösungen bei gewählter Präzision nicht unterscheiden,
   meldet sie das.
2. **Lange Druckzahlen.** Bei kurzer Arbeitspräzision konnte eine halbe
   letzte Druckstelle verloren gehen. Die Routine berücksichtigt jetzt
   die Länge der Eingabe beim Aufbau des Intervalls.

Die [Regressionstests](../tests/test_alpha_audit.py) decken beide
Fehler ab. Der Vergleich mit den gespeicherten Rechnungen ergibt
keine Änderung der bisherigen α- und Massentabellen.

## 4 · Was bleibt von den einzelnen Etappen?

Die Links führen zu den damaligen Berichten. Die Spalte rechts nennt
jeweils die entscheidende Probe oder die Grenze der Aussage. Die
numerische Neuberechnung betrifft die oben beschriebenen Größen.
Bei den übrigen Etappen prüfen wir einzelne Beispiele, Schlussfolgerungen
und ausgewählte Scanstellen. Eine vollständige Neuedition aller
Quellen und Herleitungen wäre ein eigener Arbeitsschritt.

| Etappe | Ausgangsfrage | Ergebnis der Gegenprobe |
|---:|---|---|
| 1 | [α-Zweige](ALPHA_AUDIT_2026-09-06.md) | Drei Quadratsummen und zwei Kehrwertprodukte verfehlen die Sollwerte auch mit Druckspielraum. |
| 2 | [Gemeinsamer Faktor Y₃](BOOK_TRACE_2026-09-06.md) | Ein anderes Y₃ ändert R. Die Summe der beiden Lösungen für t bleibt 1. |
| 3 | [Ladungsmittelung](CHARGE_DERIVATION_2026-09-06.md) | Das angesetzte Energiemittel ergibt 1/α′ ≈ 137,038. In Band II, S. 299–300, erzwingen `W ≤ X ≤ V`, `Eₖ ≥ 0` und `−Eₖ = V−W` gemeinsam `W = X = V` und `Eₖ = 0`. |
| 4 | [Kinetische Energie](ENERGY_KINEMATICS_2026-09-06.md) | Für v = 0,6 c sind pc und die relativistische kinetische Energie T in Einheiten der Ruheenergie 0,75 und 0,25. Ihr Verhältnis ist 3. |
| 5 | [Gedruckter Matrixblock](AUTHOR_RATIONALE_2026-09-06.md) | Bei derselben Geschwindigkeit sind die Zeilen senkrecht zueinander, ihr Längenquadrat ist 17/8. Die Normierung auf 1 fehlt in dieser Lesart. |
| 6 | [Kreiswelle](WAVE_CLOSURE_2026-09-06.md) | Die erste und zweite Mode schließen sich beide. Für v = 0,6 c und Phasengeschwindigkeit c hat K die Werte 0,48 und 0,96. |
| 7 | [Fluss und Phase](CYCLIC_FLOW_AND_FINDINGS_2026-09-06.md) | Die Rückkehr nach einer Periode legt allein keine räumliche Wellenlänge fest. Die Zuordnung beider Wellen bleibt eine Zusatzannahme. |
| 8 | [Konfigurationen](CONFIGURATION_SELECTION_2026-09-06.md) | Beide früheren Grenzen für q = 1 bis 10 bestätigt. Der Beweis in Abschnitt 2 erfasst auch beliebig große q. |
| 9 | [Stationäre Radien](EXPONENTIAL_CONTEXT_2026-09-06.md) | Im skalaren Vergleich mit λ = 1, a = 10/11 und b = 3/5 verschwindet die Ableitung bei w = 11/5 und 5. Das Profil wächst für große w wie `w^(1/11)`. |
| 10 | [η₂₂](ETA22_CONTEXT_2026-09-06.md) | Die Definition ergibt gerundet 0,84242385. Ein definierter Hilfswert entscheidet noch keine Zustandswahl. |
| 11 | [Δ⁺⁺](DELTA_SELECTION_2026-09-06.md) | Das Paar (2,2) liegt über der gedruckten k-Grenze von 1,963489198… und fällt damit heraus. Die Unstimmigkeit steht bereits innerhalb von Band II. |
| 12 | [Rollen von η₂₂](ETA22_ROLES_2026-09-06.md) | Ändert man allein η₂₂, verschwindet in B55 der Beitrag wegen q(2−q) für q = 0 und 2. Bei q = 1 bleibt er. Für B47 und B59 gelten andere Ausdrücke. |
| 13 | [Selbstkopplung U](PHI_U_BRIDGE_2026-09-06.md) | Die Differenz der Vorzeichenvarianten enthält (k−1)(P−Q)(1−q). Bei k = 1, P = Q oder q = 1 kann ein Zahlenvergleich die Lesart nicht entscheiden. |
| 14 | [Spin und Anregung](GAMMA_QN_2026-09-06.md) | Die Ergänzung auf Blatt 20a unterscheidet stufenweise Anregung und Anregung in einem Vorgang. Die Forderung steigender Masse gilt dort für den ersten Weg. |
| 15 | [Frühe Bilanz](UNDERSTANDING_BALANCE_2026-09-06.md) | Unsere damalige Lesefrage zu v und ν hat [Etappe 16](N0_ELECTRON_2026-09-06.md) geklärt. Der Elektronenfall entscheidet die allgemeine Auswahlregel nicht. |

## 5 · Nachprüfen und weiterforschen

Mit Python 3.13 ab Projektwurzel, ohne lokale Scans. Der erste Aufruf
vergleicht die Rechnung mit der [Ergebnisdatei](../05_analysis/early_foundations.json).
Die Gegenproben vergleichen außerdem ältere Ausgaben und die
Folgen gezielter Änderungen in den Formeln.

```powershell
py -3.13 -B -X utf8 scripts/audit_early_foundations.py --check
py -3.13 -B -X utf8 -m unittest discover -s tests -p test_early_foundations.py
py -3.13 -B -X utf8 scripts/build_foundations.py --check
```

Die [Eingaben für α](../04_reconstruction/alpha_audit/inputs.json)
und [Koeffizienten](../04_reconstruction/alpha_audit/order_limit_inputs.json)
sind mit den Quellenkürzeln im [Register](../01_sources/source_register.md)
verknüpft. Die zusätzlichen Druckwerte der Rundungsprobe stehen in
`intermediate_rounding` im [Rechner](../scripts/audit_early_foundations.py).
Zum Nachlesen in J0033 gehören zur Definition von η auch Druckseite 10
(PDF 11) und zu den Tabellen die PDF-Seiten 57 und 58.

**Was würde die offenen Fragen entscheiden?** Für die Rundung suchen wir
eine historische Aufstellung von η, √η und dem Zwischenwert zu (4a).
Bei der Auswahl wäre ein Rechenschritt für q = 2 besonders aufschlussreich,
der vor der Ausgabe des Δ⁺⁺ die Bedingung für k tatsächlich auswertet.
Ein Eintrag in einer fertigen Massentabelle allein reicht dafür nicht.
Beide Fragen sind als FIND-095 und FIND-096 im
[Befundregister](../04_reconstruction/alpha_audit/FINDING_REGISTER.json) erfasst.
