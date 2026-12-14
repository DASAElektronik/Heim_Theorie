# Ein Feldwert verbindet die 25 Grundmassen

14.12.2026 · Etappe 58 · Ausgang 2788bd2 · [Prüfplan und Nachträge](../00_admin/FIELD_COEFFICIENT_PLAN.md)

**Alle 25 Grundmassen auf Seite 372 passen bei normaler Druckrundung
zusammen, wenn wir den Feldwert ν(e₀) von Seite 376 als Eingabe verwenden.**
Dadurch lässt sich der gemeinsame Koeffizient Aᵥ aus der Rechnung
entfernen. In [Etappe 57](BOOK_MASS_SCALE_2026-12-14.md) war mit dem
gedruckten Ausdruck für Aᵥ kein gemeinsamer Maßstab möglich. Die neue
Rechnung nutzt eine zusätzliche Tabellenangabe. Sie grenzt die Ursache
ein, ohne die historische Berechnung von Aᵥ zu bestätigen.

Die Übereinstimmung hat Grenzen. Nur die beiden Elektronenzeilen sind
für diesen kleinen Unterschied besonders empfindlich. Bei den neutralen
Resonanzen liefern bereits zwei unmarkierte η-Einträge widersprüchliche
Anforderungen an die Skala. **Bei η ist Aᵥ wirkungslos.** Eine Änderung
dieses Koeffizienten allein kann somit beide Tabellenprobleme nicht lösen.

## Wo die 0,11 eV herkommen könnten

Wir benutzen Heims Bezeichnungen aus Band II, Druck 342–344 und
352–353. In unserer Rechnung ist S die gemeinsame Energieeinheit in eV,
V die Energie des Feldzustands ν(e₀) und T die von νβ. Das Symbol β
ohne ν bezeichnet die Kopplung aus (105). Das Teilchen η und die
mathematische Hilfsgröße η in den Formeln sind zu unterscheiden.

| Eingabe | Druckwert | Verwendung |
|---|---:|---|
| Grundzustand η, S. 372 | 548,8072 MeV | E(η)=236372 S laut (112) |
| V, S. 376 | 5,375675 keV = 5375,675 eV | Gemeinsamer Anteil der Feldterme |
| T, S. 376 | 4,006 eV | Gegenprobe für den quadratischen Term |

Wie in 57 verwenden wir die Quantenzahlen, Ladungen und Zonentupel
aus dem Buch, Y-Faktoren eins und zunächst je eine halbe letzte
Druckstelle. In der Empfindlichkeitsprüfung verdoppeln wir allein die
Toleranz der Tabellenwerte. Alle Berechnungen dienen der internen
Rekonstruktion. Die Zahlen sind vorab bekannt.

### Kann das Verhältnis der beiden Massenfaktoren allein die Lücke schließen?

Mit r=α₋/α₊ aus (97), δ=1−r, d=η₁₁ und ξ=(1+√5)/2 ergibt sich
aus (111b) und dem e-Term in (118b)

```text
L = 4(3−α) √d [(π/3)² + (η/d)² α/(3ξ)] / (βπ)
J = 2α/ξ²
V − T = S L δ             T = S J δ²
J (V − T)² = S L² T
```

Die letzte Gleichung gilt **für jedes r**. Auch wenn man r vollständig
freigibt, müsste T zugleich im Druckintervall und im Wertebereich von
J(V−T)²/(S L²) liegen. Wir lassen alle Eingaben einschließlich T über
ihre Druckintervalle laufen. Die Abhängigkeit von T auf beiden Seiten
macht die Überlappung zu einer notwendigen Bedingung.

| Toleranz | T laut Tabelle in eV | Erforderlicher Bereich in eV | Ergebnis |
|---|---:|---:|---|
| ±½ Stelle | 4,0055 bis 4,0065 | 4,00663687 bis 4,00664067 | Getrennt |
| ±1 Stelle | 4,005 bis 4,007 | 4,00663502 bis 4,00664252 | Überschneidung |

Der Abstand bei gewöhnlicher Rundung ist mit rationalen Schranken
größer als 0,00013 eV. Die Machin-Reihe begrenzt π, ganzzahlige
Potenzvergleiche begrenzen die Wurzeln. Die Kopplungskehrwerte
auf Druck 302 variieren dabei um je eine halbe letzte Einheit.
Bei breiterer Toleranz entfällt dieser Ausschluss.

### Welche Rolle spielt die Kopplung β?

Jetzt bleibt r gemäß (97) fest. Wir haben die gedruckten direkten Zahlen
und Kehrwerte sowie die tatsächlichen positiven Lösungen der Buchgleichung
(105) getrennt eingesetzt. Die Formeln und die Rolle von (105) sind in
[56](CALIBRATION_1982_2026-12-14.md) hergeleitet.

| Zahlenpaar aus Druck 302 | V aus der η-Skala in eV | Mindestabstand zum Druckintervall, gerundet |
|---|---:|---:|
| Kehrwerte 137,03596147 und 1,00001363 | 5375,564905 bis 5375,565939 | 0,10856 eV |
| Direktwerte 0,007297354572 und 0,99998637 | 5375,564906 bis 5375,565940 | 0,10856 eV |
| Beide Lösungen von (105) | 5375,634744 bis 5375,635724 | 0,03878 eV |

Auch mit einer ganzen Stelle Toleranz erreicht kein Paar die Tabelle.
Unter der zusätzlichen Annahme, dass allein 1/β offen ist, würde V
bei festem (97) und gedrucktem 1/α einen Bereich von etwa 1,00003384
bis 1,00003422 erfordern. Das ist eine rückwärts berechnete Bedingung.
Wir verwenden sie an keiner Stelle als neue Eingabe.

## Was aus einem gegebenen Feldwert folgt

In (111) multipliziert Aᵥ den zustandsabhängigen Faktor
Lᵢ=F₁ Fq Fκ/F₂. Für den neutralen e-Feldzustand gilt
L₀=4(3−α)√d und V=S(Aᵥ L₀+2Bᵥ). Durch Einsetzen folgt für jede
Grundmasse mit tᵢ=Lᵢ/L₀ und dem Zonenpolynom Gᵢ=K+F+H

```text
Eᵢ = tᵢ V + S [Gᵢ + Bᵥ(P+Q−2tᵢ) + 4qr].
```

Für e₀ reduziert sich das auf E₀=V+216 S, für η auf E=236372 S.
Alle 25 Klammern sind positiv. Daraus folgen für jede Druckzeile zwei
Grenzen für S. Der Schnitt braucht keine Wahl eines besten Punktes.

| Test bei mittleren Kopplungskehrwerten | Gemeinsamer Bereich für S in eV |
|---|---:|
| Alle 25 Grundmassen, V=5375,675 eV | 2321,794618002 bis 2321,794671112 |
| Dieselbe Skala soll für jedes V in seiner Druckrundung funktionieren | 2321,794618009 bis 2321,794671112 |

Proton und η setzen die Grenzen bei mittlerem V. Beide Enden wurden
in alle 25 ursprünglichen Ausdrücke mit demselben, aus V folgenden
Aᵥ zurückgesetzt. Bei der zweiten Prüfung reichen die Enden des
V-Intervalls, weil jede Bedingung linear ist.

**Wie aussagekräftig sind die 25 Treffer?** Die Änderung gegenüber
dem Buchausdruck für Aᵥ erreicht bei e₀ und e⁻ jeweils etwa 2,19
halbe Druckeinheiten. Bei jeder anderen Zeile bleibt sie unter 0,034
halben Einheiten. Die große Zahl passender Zeilen liefert daher nur
wenig zusätzliche Information über diesen Koeffizienten.

| Weitere Feldzeilen bei mittlerem V | Bereich bzw. Wert in eV, gerundet | Druckrundung |
|---|---:|---|
| νR | 2,0032374 bis 2,0032375 | passt |
| νP | ebenfalls 2,0032374 bis 2,0032375 | verfehlt 2,03 |
| νβ | 4,0064749 bis 4,0064750 | passt |
| νμ | 11287,809235 | passt |
| νπ nach (111) | 1441,793088 | passt |
| νπ nach (118b) | 722,899782 | verfehlt 1441,793 |

Die Felder wurden nach dem Schnitt geprüft. Der Faktorunterschied
zwischen (111) und (118b) ist in [52](NEUTRINO_BOOK_ALGEBRA_2026-10-18.md)
beschrieben. Es wird keine Gleichsetzung mit heutigen Flavourmassen
vorgenommen.

## Gegenprobe an den neutralen Resonanzen

Für k=1 und q=0 sind α₁=α₂=α₃=1. Nach (98e) und (112)
ist Gᵢ das Vierfache einer ganzzahligen Summe von Kuben, Quadraten,
ganzen Zahlen und Einsen. Bleibt Φ für eine Familie gleich, gilt

```text
E(N) − E(0) = 4 m S      mit ganzzahligem m.
Für η gilt sogar E(N) = 4 m S mit einem absoluten Index m.
```

Die gedruckte Resonanzordnung N ist **nicht** der Index m. Die
[Abschrift](../04_reconstruction/alpha_audit/neutral_resonances.json)
enthält 35 η-, 12 K⁰- und 11 π⁰-Positionen von Druck 373–375, darunter
zweimal denselben η-Wert bei N=6. Die 58 Positionen sind keine
unabhängigen Datenpunkte. Die Annahmen zum Grundmusterspin und zu
q bleiben durch die offenen Funktionen in (114) eingeschränkt.

Die erste Prüfung verwendet allein den rationalen Skalenbereich aus
der η-Grundmasse. Für jede Zeile werden sämtliche ganzzahligen m
zwischen den aus der Rundung folgenden Grenzen berücksichtigt.
Bei K⁰ und π⁰ muss derselbe Grundwert für die ganze Familie gelten.
Dazu müssen die Intervalle E(N)−4mS für alle Paare überlappen,
einschließlich der Zeile N=0. Bei Intervallen auf der Zahlengeraden
reicht das für einen gemeinsamen Punkt. Bei mehreren möglichen m
bleiben die Zweige bis zum Schnitt getrennt.

### Zwei η-Zeilen reichen für einen exakten Gegenbeleg

Für S zwischen 548807150/236372 und 548807250/236372 eV lässt jede
der folgenden beiden **unmarkierten** Zeilen nur einen Index zu.

| η-Ordnung | Druckwert in MeV | m | Konsequenz für S in eV |
|---|---:|---:|---|
| 6 | 956,8302 | 103027 | mindestens 956830150 / (4·103027) ≈ 2321,794650917 |
| 373 | 4414,214 | 475302 | höchstens 4414214500 / (4·475302) ≈ 2321,794616896 |

Die Untergrenze der ersten Zeile liegt über der Obergrenze der zweiten.
Die strenge Ungleichung folgt durch Kreuzmultiplikation. Dieser Befund
braucht weder den Feldwert V noch die Kopplungen oder eine historische
kg-MeV-Umrechnung. Er setzt die η-Grundbesetzung und die normale
Druckrundung voraus.

### Vollständiger Vergleich und Grenzen

| Toleranz und Umfang | Freier gemeinsamer Grundwert je Familie im Druckbereich, S aus η | Grundwerte an die Relation mit V und die 25 Massen gebunden |
|---|---|---|
| ±½ Stelle, alle 58 | kein gemeinsames S | kein gemeinsames S |
| ±½ Stelle, 44 ohne Stern | kein gemeinsames S | kein gemeinsames S |
| ±1 Stelle, alle 58 | 2321,794768505 bis 2321,794824252 eV | kein gemeinsames S |
| ±1 Stelle, 44 ohne Stern | 2321,794529589 bis 2321,794879887 eV | 2321,794774449 bis 2321,794876784 eV |

Bei ±½ Stelle scheitern in der gebundenen Prüfung bereits einzeln
η(373), η(813)*, K⁰(2), π⁰(598)* und π⁰(634). Bei ±1 Stelle ist
jede Position einzeln möglich. Für alle gleichzeitig bleibt ein
Widerspruch. Die beiden nachträglich betrachteten Sternzeilen zeigen
ihn sogar mit dem direkt gedruckten π-Feldwert, wenn dessen Zuordnung
nach (111) gilt. Aus η(813)* folgt m=1017797 und damit
S≥9452463000/(4·1017797) eV. Für π⁰(598)* verbleibt nach Abzug
von νπ nur der absolute Index 447653. Schon mit dem kleinsten
π-Feldwert von 1441,792 eV liegt 4·447653·S+1441,792 eV um
**mindestens 15,81 eV** über der Obergrenze 4157435000 eV.

Der Sternchenvergleich und die breitere Toleranz sind nachträgliche
Kontrollen. Auf S. 374 erwähnt Heim Mittelwerte. Aus dem Hinweis
folgt keine eindeutige Rechenregel für die markierten Einträge.
Die 44 unmarkierten Positionen bleiben eine gesonderte Auswertung.
Für die beiden Z-Zeilen von S. 376 ist die Schrittbedingung unter
der Zuordnung aus [55](WZ_BUCHRECHNUNG_2026-11-30.md) jeweils
einzeln erfüllbar. Der Test bestimmt keine Zonentupel und ersetzt
die damalige Rechnung bei festen Ordnungen nicht.

## Quellen und nächste Unterscheidung

[Die Quellennotiz](../03_notes/FIELD_COEFFICIENT_SOURCES_2026-12-14.md)
vergleicht die Buchseiten mit der Einführung von 1998, den Tabellen
von I. von Ludwiger von 2001 und dem erhaltenen Ausdruck. Die
ursprüngliche Aᵥ-Rechnung bleibt offen. Der nächste konkrete Vergleich
betrifft die Eingaben zu (111b) und die ungerundeten Rechenausgaben
für η bei N=6 und N=373. Deren Vergleich kann die Ausgabepräzision
und eine mögliche andere Rechenfassung weiter auseinanderhalten.

[Rechner Feldterme](../scripts/audit_field_coefficient.py) ·
[Feldergebnisse](../05_analysis/field_coefficient_results.json) ·
[Rechner Resonanzen](../scripts/audit_neutral_spacing.py) ·
[Ergebnisse je Position](../05_analysis/neutral_spacing_results.json) ·
[13 Tests](../tests/test_field_coefficient.py)

```powershell
py -3.13 -B scripts/audit_field_coefficient.py --check
py -3.13 -B scripts/audit_neutral_spacing.py --check
py -3.13 -B -m unittest discover -s tests
py -3.13 -B scripts/validate_finding_register.py
```

Bruchrechnungen prüfen die r-Identität, die bedingte β-Schranke,
die ganzzahlige Schrittbedingung mit freien Grundwerten und das
Sternchenpaar. Die übrigen Ergebnisse sind numerische Vergleiche
bei 60 und 90 Dezimalstellen. Anzeigen sind gerundet.
