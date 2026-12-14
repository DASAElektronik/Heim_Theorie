# Wie weit trägt die aus elf Δ-Zeilen bestimmte Energieskala?

14.12.2026 · Etappen 77–78 · [Prüfplan](../00_admin/RESONANCE_SCALE_PLAN.md) ·
[Ergebnisse je Zeile](../05_analysis/resonance_scale.json) ·
[Rechner](../scripts/audit_resonance_scale.py) · [Tests](../tests/test_resonance_scale.py)

> **Nachtrag zu den 22 Zeilen.** Bei zusätzlicher Prüfung von (9a–d)
> bleiben 14 der 21 rekonstruierten und fünf der sechs vorwärts
> berechneten Treffer. [Alle Zeilen und Annahmen](PRUEFUNG_16_BIS_80_2026-12-14.md)

**Die Skala überträgt sich besser als die Auswahl der Zustände.** Mit
den zuvor aus den Tabellen rekonstruierten Besetzungen treffen 21 von
22 weiteren Mesonen Masse und Bandbreite. Bei gleicher Skala und
vorgegebener Ordnung N trifft die Rechnung aus den Formeln 6 von 22.
Die ersten zwei von vier Besetzungszahlen stimmen in allen 22 Fällen
überein. Damit lässt sich gezielt nach den historischen Zwischenwerten
für die beiden letzten Zonen suchen.

Hier vergleichen wir die **theoretischen** Massen in Heims Tabellen.
Die Δ- und η-Ergebnisse waren aus einer Vorprobe bekannt. Die Auswahl der
22 weiteren Zeilen und die beiden Rechenwege stehen im Prüfplan, Commit
`b4843ab`. Auch diese Tabellen sind bereits in früheren Etappen ausgewertet.
Die Trefferquoten messen interne Übereinstimmung. Sie erlauben keine
Aussage zur Genauigkeit gegenüber heutigen Messdaten.

## Welche Werte gehen ein?

- In [J0033, H013](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=53)
  und [J0032, H014](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=44)
  stehen die Konstanten jeweils auf PDF 3, die Grundmassen auf PDF 51
  bzw. 42 und Tabelle IV auf PDF 53 bzw. 44. Die vier Nachkommastellen
  der Mesonen wurden an beiden Scans geprüft. Für die Δ-Reihe gilt
  Tabelle V a auf PDF 55 bzw. 46 einschließlich der Stellen bei
  [N=134 und 137](../03_notes/ORDER_LIMIT_SOURCES_2026-12-14.md).
- [Etappe 65](../03_notes/ETA_PRIME_SOURCES_2026-12-14.md) liefert die
  [Zahlen zu η](../04_reconstruction/alpha_audit/eta_prime_inputs.json)
  und [zehn ganzzahlige Vielfache](../05_analysis/eta_prime_results.json).
  Die [Koeffizienten](../04_reconstruction/alpha_audit/order_limit_inputs.json),
  [Intervalle für b](../05_analysis/slope_intervals.json) und
  [Δ-Besetzungen](../05_analysis/eta_product_results.json) stammen aus
  den Etappen 73–75. Die Δ-Auswahl verwendet `manuscripts`. Das
  [η-Produkt in D120](DELTA_COEFFICIENTS_2026-12-14.md) erklärt weiterhin
  weder den Wert von b noch die Verletzungen der Schranken (9).
- Mit μ in Einheiten von 10⁻³¹ kg und der Umrechnung U in MeV je
  10⁻³¹ kg gilt `M = μ U (α₊ E + 4 |q| α₋)`. Die hier verglichene
  Stufe ist `S = 4000 μ U α₊` in keV. Sie entspricht einem zusätzlichen
  Schritt der letzten Zone. Für die vier verschobenen Besetzungen gilt

```text
E = N₁ [u(u+1)]² + N₂ v(v+1)(2v+1) + N₃ w(w+1) + 4d + Φ
Φ = 18 N₅ + 12 N₆            für Δ⁺⁺
Φ = (−1)^P P² N₅              für die Mesonen mit Q=0
K_B = N₃ w/2 − d
```

Für neutrale Mesonen gilt N₂=2/3 exakt und N₃=2. Für geladene Zustände
verwenden wir die gedruckten Nᵢ. Die η-Grundmasse enthält zusätzlich
das jeweilige φ der Fassung. Der Rechner vergleicht vor der Rundung.
±50 eV sind eine halbe letzte Druckstelle, ±100 eV eine ganze.
Wo K_B aus Besetzungen berechnet wird, gilt zusätzlich ±0,5.
Der Vergleich der zehn η-Vielfachen betrifft nur die Masse.

## Elf Δ-Zeilen begrenzen die Skala

Ausgangspunkt ist die mit H013-Druckwerten berechnete Masse Mᵢ.
Für jede Zeile wird einmal nur ihre Masse aus der Schätzung weggelassen.
Aus den übrigen elf Quotienten `Tabelle / Mᵢ` bilden wir den Median.
Zugleich schneiden wir die elf Intervalle
`(Tabelle ± 0,00005 MeV) / Mᵢ`. Die früher ermittelten Tupel bleiben
fest. Das Auslassen trennt daher nur die Skalenrechnung von der
jeweiligen Zielmasse.

**Allein beim Auslassen von N=302 bleibt ein gemeinsamer Bereich.**
Der Faktor liegt zwischen 1,00000134703201 und 1,00000135762936.
Sein Median 1,00000135538450 skaliert auch den Ladungsanteil.
Die Stufe steigt von 9,287171112689 auf **9,287183700376 keV**.
Der gemeinsame Bereich reicht von 9,287183622805 bis 9,287183721225 keV.

| Δ bei N=302, Tupel (31,39,19,8) | Masse in MeV |
|---|---:|
| Druck in beiden Typoskripten | 2422,5186 |
| H013 mit Druckwerten | 2422,535281388 |
| Median der elf übrigen Zeilen | 2422,538564855 |
| Spannweite über den gemeinsamen Bereich | 2422,538544621 bis 2422,538570293 |

Die Abweichung **wächst** von +16,681 auf +19,965 keV. Bei vier
Nachkommastellen kommen rechnerisch 2422,5385 und 2422,5386 in Frage.
Nur der zweite Wert unterscheidet sich um eine Ziffer vom Druck.
Das begründet eine Suche nach einem Ausdruck. Es belegt keinen
Schreibfehler. Beide Quelldaten bleiben unverändert.

Mit dieser Skala treffen neun von zehn η-Vielfachen das engere Fenster.
Bei N=342 liegt die Rechnung 65,15 eV über der gedruckten Masse.
[Der Konflikt zwischen 323 und 342](ETA_PRIME_2026-12-14.md) bleibt
bestehen. Die erste Zeile verlangt mindestens 9,287183668225 keV,
die zweite höchstens 9,287183615835 keV. In umgekehrter Richtung
liefern die zehn η-Quotienten im Median 9,287183571486 keV und neun
von zwölf Δ-Treffern. N=129, 211 und 302 fehlen bei ±50 eV.

## Was erklären die beiden Konstantensätze?

D steht für Druckwert, F für Formel. Die erste Stelle betrifft μ,
die zweite α₊. U bleibt bei der jeweiligen Fassung. Bei gedrucktem α₊
gilt α₋=0,00812835, sonst α₋=η(1+α₊)−1. Für die Zeilen „Grund“
teilen wir die theoretische η-Grundmasse durch E+φ bei (21,25,19,15)
und behalten das gedruckte Verhältnis α₋/α₊. Hier geht ein weiterer
Tabellenwert ein. Die Zahlenpaare geben die **Anzahl der Treffer bei
±50 eV und ±100 eV** an. Die letzten drei Spalten verwenden fest
rekonstruierte Besetzungen.

| Grundlage | Stufe in keV | Δ  / 12 | η  / 10 | K⁰  / 4 | π⁰  / 9 | π±  / 9 |
|---|---:|---:|---:|---:|---:|---:|
| H013 DD | 9,287171112689 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H013 DF | 9,287178193733 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H013 FD | 9,287173308925 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H013 FF | 9,287180389971 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H013 Grund | 9,287171681613 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H014 DD | 9,287182822510 | 0/0 | 1/6 | 0/1 | 0/3 | 0/3 |
| H014 DF | 9,287189903563 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H014 FD | 9,287182897361 | 0/0 | 1/7 | 1/1 | 0/6 | 0/3 |
| H014 FF | 9,287189978414 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| H014 Grund | 9,287183118806 | 0/4 | 3/9 | 1/3 | 1/7 | 1/5 |
| Δ-Median | 9,287183700376 | 11/11 | 9/10 | 3/3 | 9/9 | 9/9 |

Keiner der zehn Vergleichswerte erreicht die Δ-Stufe. Wie viel Raum
lässt der Druck? Mit je einer halben letzten Stelle Spielraum für
μ, U und α₊ beträgt der Produktbereich bei H013 **9,287167730 bis
9,287174495 keV**, bei H014 **9,287179440 bis 9,287186205 keV**.
Nur der zweite enthält das Δ-Intervall. Die drei Eingaben können
voneinander abhängen. Dies sind rechnerische Grenzen.

Eine zusätzliche Prüfung nach der Auswertung hält μ und beide α
fest. Dann genügt bereits die Umrechnung U für eine schmale Überlappung
bei H014. Die elf Zeilen verlangen U zwischen 0,056095374834 und
0,056095375428. Der Rundungsbereich von 0,05609537 endet bei
0,056095375. Das erklärt die Möglichkeit einer Überlappung, ohne
den ungedruckten Wert zu bestimmen. Keine Trefferzahl benutzt ein
so nachträglich gewähltes U.

## Wählt die Formel dieselben Besetzungen?

Für jede Familie wählen wir zuerst die Tupel am Mittelpunkt des
gemeinsamen b-Intervalls aus Etappe 74. Bei der Ermittlung dieses
Intervalls waren Masse und K_B bekannt, mit Fenstern von ±0,1 MeV
und ±0,5. Bei allen 13 neutralen Zeilen entspricht (E−Φ)/4 dem
nächsten ganzzahligen Vielfachen aus der Tabellenmasse nach Abzug
der Verschiebung. Diese Kontrolle bestimmt kein eindeutiges Tupel.

Im zweiten Lauf gehen allein N, das gedruckte W₀, a und b aus der
Formellesart der Etappe 74 und die Koeffizienten in die Zonenwahl ein.
Aus `T = W₀ (1 + aN/(N+1) + bN)` ziehen wir nacheinander die maximal
passenden Beiträge `N₁ u³`, `3 N₂ v² / 2` und `N₃ w / 2` ab.
Der Rest R liefert `d = floor(−3 ln R)` für 0 < R ≤ 1.
Erst danach vergleichen wir Masse und K_B. Ein gescheiterter Lauf
bliebe im Nenner. K± besitzt kein gemeinsames b-Intervall und ist
wie vorab festgelegt ausgenommen.

| Vorwärtsrechnung | K⁰ von 4 | π⁰ von 9 | π± von 9 |
|---|---:|---:|---:|
| alle fünf H013-Werte, jeweils | 0/0 | 0/0 | 0/0 |
| H014 DD und FD, jeweils | 0/0 | 0/1 | 0/2 |
| H014 DF und FF, jeweils | 0/0 | 0/0 | 0/0 |
| H014 Grund | 0/2 | 0/1 | 0/2 |
| Δ-Median | 3/3 | 1/1 | 2/2 |

Die sechs Treffer entfallen auf K⁰ mit N=23, 83, 98, π⁰ mit N=8 und
π± mit N=5, 48. Bei fünf weiteren Fällen weicht zuerst w ab, bei elf
erst d. Beispiel K⁰ mit N=161, gedruckt 1775,2145 MeV und K_B=65.
Das rekonstruierte Tupel (28,41,70,5) liefert K_B=65 und +114,75 eV.
Die Formel liefert (28,41,70,4), K_B=66 und −9172,43 eV. Eine einzige
Stufe ändert hier zugleich Masse und Bandbreite.

**Zusätzliche Kontrolle der Endpunkte.** Über das ganze Δ-Intervall
bleiben bei fester Besetzung 19 von 22 Zeilen im engen Fenster.
π⁰ mit N=215 und π± mit N=165 fallen am unteren Rand heraus.
K⁰ mit N=161 liegt durchgehend bei +99,92 bis +118,74 eV.
Schon die enge Δ-Spanne beeinflusst also einzelne Entscheidungen.

## Nachrechnen

```powershell
py -3.13 -B scripts/audit_resonance_scale.py --check
py -3.13 -B -m unittest discover -s tests -p test_resonance_scale.py
```

Die JSON-Datei führt Fehler in eV als Rechnung minus Tabelle in
derselben Reihenfolge wie die zugehörigen Zeilen. Die Berechnung
verwendet 55 Dezimalstellen. Bei 75 bleibt die gespeicherte Ausgabe
gleich. Die Grenzintervalle und a, b aus früheren Etappen behalten
ihre ursprüngliche Genauigkeit. Ein Ausdruck mit ungekürztem U,
Zwischensummen und Rest vor der d-Auswahl wäre besonders aufschlussreich.
