# Was bleibt von den Treffern, wenn wir die Quantenzahlen vertauschen?

Etappen 83–88 · 14.12.2026 · [Prüfplan](../00_admin/WESSEL_TESTPLAN.md) ·
[Quellen, Formeln und Programme](../03_notes/WESSEL_TESTS_2026-12-14.md) ·
[Michael Wessels Projekt im Stand 887848b](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L118-L183)

**Die Grundmassen zeigen eine sehr enge Beziehung untereinander.**
Den gemeinsamen Maßstab dafür bestimmen wir aus der Tabelle selbst.
**Bei der Suche nach weiteren Teilchen wählen die Quantenzahlen die
richtigen Massen kaum aus.** In Wessels erster Gruppe schneidet jede
Vertauschung der zwölf Massen mindestens so gut ab wie die ursprüngliche
Zuordnung. Und eine gute Trefferzahl kann verdecken, dass sich bei einer
Korrektur fast alle ausgewählten Zustände ändern.

![Zwölf Quantenzahlensätze gegen zwölf Massen. Elf Zeilen haben dasselbe Treffermuster.](../07_outputs/figures/wessel_zuordnung.svg)

## 83 · Welche Genauigkeit folgt aus den Konstanten?

Die eigene Rechnung liefert alle 21 Python-Referenzmassen auf die acht
veröffentlichten Nachkommastellen in MeV. Die folgende Gegenprobe
verwendet Heims theoretische Tabelle II aus H013. e₀ bleibt enthalten.
Für die vier o-Zustände verwenden wir wie S012 die Bezeichnung Δ.

| Variante | Innerhalb von ±2 eV in H013 |
|---|---:|
| Konstanten 2006, Ladungsterm innen oder außen | jeweils 0/21 |
| `heim_1989`, Ladungsterm innen oder außen | jeweils 0/21 |
| Separater Ladungsterm, Skala allein aus dem Proton | 17/21 einschließlich Proton |
| Separater Ladungsterm, mittlerer Quotient aus 17 Zeilen ohne Δ | **19/21** |
| Jeweils geprüfte Zeile aus der Skalenbestimmung weglassen | **19/21** |

Die Masse enthält einen Term 4|q|μα₋. Steht er zusätzlich im
Faktor α₊, fehlen beim Elektron rund 4,04 keV.
[J0060, Druck 704 und 709](../03_notes/WESSEL_SOURCES_2026-12-14.md)
stützt die separate Addition. Damit ergibt das feste Profil
`heim_1989` beim Elektron noch −2,248 eV und beim Proton −4.124 eV.

Die festen Eingaben von [constants.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/constants.py#L59-L75)
ändern die Skala gegenüber 2006 um +25,361 ppm. Bei gleichem c folgt
das aus h hoch 5/6, G hoch −1/6 und der Umrechnung von kg in MeV.
Die Rechnung nach [full_reproduction.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/full_reproduction.py#L126-L155)
benutzt dagegen das Mittel von Tabelle / Rechnung über 17 Grundmassen.
Es ergibt +29,756 ppm. Beim Auslassen kommen jeweils 16 andere Zeilen
zum Einsatz, für die vier Δ alle 17. Diese Kontrolle prüft die
Verhältnisse innerhalb einer bereits bekannten Tabelle.

**Zwei Tabellenfassungen erklären verschiedene Trefferzahlen.**
Mit dem angepassten Faktor treffen Δ⁺ und Δ⁻ in H013, während Δ⁺⁺
und Δ⁰ um +1,562 und −1,886 MeV abweichen. Bei diesen zwei Zuständen
weichen auch die berechneten Tupel von Tabelle I ab. Mit den vier
anderen Δ-Massen aus [g_tables.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L97-L106)
treffen insgesamt 17 von 21. Außerdem entspricht die achte
Nachkommastelle in MeV **0,01 eV**. Ein gemeinsamer Faktor, der alle
17 Werte auf eine halbe letzte Stelle bringt, existiert im Portprofil
nicht. Bei ±2 eV haben die 17 Intervalle einen gemeinsamen Bereich.

### Wie empfindlich ist dieses Ergebnis?

Der Test aus [sensitivity.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/sensitivity.py#L45-L73)
vergleicht mit 20 älteren empirischen Bezugswerten. Änderungen an ⁴√2,
(π/e)² und 4π/⁴√2 beeinflussen jeweils 15, 8 und 1 dieser Massen.
Die Minima aller drei Einzelraster und aller drei Paarraster liegen
am Rand. Die größte Abnahme der Summe quadrierter relativer Fehler
beträgt im Einzelraster rund 0,20 %. Diese Probe bestimmt die drei
Zahlen aus den Massen nur schwach. Sie benutzt andere Ziele als der
Vergleich mit Tabelle II.

### Wann ist ein Tupel eindeutig?

In [Wessels Dichtelauf](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/lattice_density_check.py#L145-L159)
ist das Ziel die berechnete Grundmasse. Bei den Kandidaten fehlt die
Selbstkopplung φ des Grundzustands. Zudem beginnt die Suche bei
n, m, p, σ ≥ 0. Zehn vorgesehene Tupel haben mindestens einen
negativen Eintrag. Wir ändern beide Annahmen auch einzeln.

| Gleiche 18 Zustände, jeweils ±2 eV | Vorgesehenes Tupel im Suchraum | Davon Treffer | Davon allein im Fenster |
|---|---:|---:|---:|
| Veröffentlichter Lauf | 8 | 1 | 1 |
| Nur φ ergänzen | 8 | 8 | 8 |
| Nur negative Einträge zulassen | 18 | 2 | 2 |
| Beides zusammen | 18 | 18 | 18 |
| Beides, Ziel H013 und feste Konstanten `heim_1989` | 18 | 0 | 0 |
| Beides, Ziel H013 und Skala aus 17 Zeilen | 18 | 18 | 18 |
| Zusätzlich (9b–d) und mögliches Restintervall | 14 | 14 | 14 |

Alle 18 veröffentlichten Gesamtzahlen, beide Rangabstände je Zeile
und die 126 Fensterzahlen stimmen zur Ausgabe. Bei 2 eV findet der
Lauf nur für e⁻ einen Treffer. Der Median null zählt **alle** Tupel.
Er beweist keine eindeutige Auswahl. In der ergänzten Rechnung bleiben
die verschobenen Zahlen u, v, w, d nichtnegativ. Für alternative Tupel
halten wir W₀ in φ fest. Das ist eine Diagnose. Aus einem bestimmten
W₀ folgt durch Zerlegung nur ein Tupel. Die zusätzliche lokale
Prüfung schließt μ⁻, K⁺, π± und Ξ⁻ aus. Außerhalb dieser 18 Zeilen
hat e₀ im erweiterten, angepassten Lauf fünf weitere Treffer.

[Alle Abstände, Raster, Anhang B und Dichtezahlen](../05_analysis/wessel_ground_results.json)

## 84 · Wie viele Treffer liefert schon der Suchraum?

Wessels erste Gruppe umfasst nach seiner Einordnung bereits vor 1989
bekannte Teilchen. Die zweite Gruppe ist explorativ. Dort verwendet
sein Programm beim Top-Quark |q|=1. Wir übernehmen die Zuordnungen für
die Reproduktion. Eine physikalische Begründung dafür steht aus.

Die Suche trifft alle 22 veröffentlichten nächstgelegenen Massen auf
0,01 MeV. Bei 21 der 22 Ziele wählen beide Programme auch dasselbe
Tupel. Bei D⁰ wählen wir (26,29,13,18), im Protokoll
steht (26,28,45,34). Das neutrale Energiepolynom liefert für beide
exakt dieselbe Zahl. Die 50 Zufallsziele ergeben dieselben Summen wie
[Wessels Ausgabe](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/post_1989_test_results.txt).

| Grenzen Kₙ, Kₘ, Kₚ, Kσ | Gruppe 1 von 12 | Gruppe 2 von 10 | Zufall von 50 |
|---|---:|---:|---:|
| Tatsächlich übergeben, 60, 40, 70, 40 | **8 / 9 / 10** | **5 / 7 / 8** | **28 / 38 / 38** |
| Funktionsvorgabe, 60, 70, 70, 40 | 10 / 10 / 10 | 8 / 8 / 8 | 38 / 38 / 38 |
| Erste Zone bis 100 | 11 / 12 / 12 | 9 / 10 / 10 | 42 / 48 / 48 |
| Zusätzlich (9b–d) und mögliches Restintervall | 10 / 12 / 12 | 9 / 10 / 10 | 41 / 48 / 48 |

Die drei Zahlen je Feld zählen kumulativ bei 1, 3 und 10 %.
Die [Übergabe des letzten Limits an die zweite Zone](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/post_1989_test.py#L156-L177)
senkt die Trefferzahl für beide Gruppen und den Hintergrund. Bei
3 % stehen ursprünglich 75 % gegen 76 %, mit der Funktionsvorgabe
83,3 % gegen 76 %. Das Vorzeichen kippt, der im Plan geforderte
Faktor zwei wird in beiden Fällen verfehlt. Bei der ersten Grenze
60 endet die Suche für W, Z, Top und Higgs spätestens bei 29,31 GeV.
Ein Treffer ist schon deshalb unmöglich. Bei 100 liegt die erste
ausgelassene Stufe selbst ohne die übrigen positiven Beiträge
über 220 GeV für alle geprüften Sektoren.

### Die Vertauschungsprobe lässt Massen und Quantenzahlen im Datensatz

Wir berechnen für jedes Paar aus Massenwert und (|q|, P, Q) die
kleinste Abweichung. Dann vergeben wir jede Masse genau einmal.
Eine Rekursion zählt für jede Teilmenge die möglichen Trefferzahlen.
Identische Quantenzahlensätze besitzen eigene Zeilen. Alle Anordnungen
erhalten gleiches Gewicht. Gleichstände zählen mit.

| 1 %, ursprünglicher Lauf | Beobachtet | Mittel bei Vertauschung | Mindestens gleich gut |
|---|---:|---:|---:|
| Gruppe 1 | 8 | 8,75 | 479.001.600 von 479.001.600 |
| Gruppe 2 | 5 | 5,20 | 3.024.000 von 3.628.800 |

Die Grafik erklärt das Ergebnis ohne Statistikprogramm. Elf Zeilen
treffen dieselben neun Massen. Die Zeile Λ_c⁺ verfehlt zusätzlich
τ, ψ(2S) und Λ_c⁺. Nur wenn eine dieser drei Massen in der letzten
Zeile landet, sinkt die Summe von neun auf acht. Genau das passiert
bei der ursprünglichen Zuordnung. Mit Kₘ bis 70 liefern **alle**
Vertauschungen zehn bzw. acht Treffer.

Eine zweite Kontrolle zieht für jeden unveränderten Quantenzahlensatz
unabhängig eine logarithmisch gleichverteilte Masse von 100 MeV bis
200 GeV. Die Vereinigung aller Trefferintervalle liefert je Zeile
die Wahrscheinlichkeit. Aus deren Faltung folgen für mindestens acht
bzw. fünf Treffer 34,95 % bzw. 39,65 %. Diese Zahlen hängen von der
gewählten Massenverteilung ab. Keine der Kontrollen modelliert die
physikalischen Beziehungen zwischen verwandten Teilchen. Sie messen,
wie gut die gewählte Trefferregel unterscheiden kann.

### Was bleibt bei N bis 25?

Der [Suchplan](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/POST_1989_PREREGISTRATION.md) nennt eine
Ordnungsgrenze. Im Programm wird kein N berechnet. Unsere engere
Zusatzprobe erzeugt zuerst für die 21 vorhandenen Grundzustände
je 25 Anregungen und vergleicht erst danach die Massen. Nur fünf
von zwölf und sieben von zehn Zielen haben überhaupt einen passenden
Grundzustand unter (|q|, P, Q). In Gruppe 1 bleibt nach (9a–d)
mit der Portfassung von (14) ein Treffer bei 1 %. Er verbindet τ
mit Ξ⁻ bei N=10. Das veranschaulicht, wie wenig diese drei Zahlen
über die physikalische Teilchenfamilie sagen. Mit unserer
[Lesart von (14)](RESONANCE_SELECTION_2026-12-14.md) bleibt keiner.
In Gruppe 2 trifft keine der beiden Fassungen bei 1 %.
Wir beschränken diese Probe auf die 21 gegebenen Startzustände und
ε=+1. Über weitere Sektoren entscheidet sie nicht.

[Alle Suchergebnisse und Kreuztabellen](../05_analysis/wessel_slots_results.json) ·
[Ordnungen und Übertragung](../05_analysis/wessel_transfer_results.json)

## 85 · Trägt eine gemeinsame Skala die Tabellen?

**23 von 23 neutralen Mesonen lassen sich mit der gesonderten Suche
aus [resonance_wscan.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_wscan.py#L106-L154)
treffen.** Wir verwenden dieselben vorgegebenen Spinzuordnungen und
minimieren zuerst den Abstand zu K_B, dann zur Masse. Alle Bandbreiten
stimmen exakt, der größte Massenfehler beträgt 0,16437 MeV oder weniger.
Sieben beste Besetzungen erfüllen außerdem (9b–d) und die Bedingung
für ein Restintervall. Prüfen wir alle Kandidaten mit genau diesem K_B
und weniger als 0,2 MeV Abstand, sind zehn Zeilen möglich. Andere
Grenzen und Skalen in [Etappe 81](PRUEFUNG_16_BIS_80_2026-12-14.md)
führen zu einem anderen Vergleich.

Der [Kurvenvergleich](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_consistency.py#L129-L146)
bestimmt zwei Parameter aus denselben ausgewählten Zuständen.
Sieben der zehn Gruppen enthalten nur ein oder zwei Punkte.
In diesen Gruppen können die Residuen κ nicht auswählen. Bei den drei
übrigen Gruppen liefert κ=1 für (P,Q)=(0,0), (0,2) und (2,2)
maximale Abstände in f von 0,00006549, 0,03832 und 0,34012.
Die sehr gute erste Gruppe hat einen verbleibenden Freiheitsgrad.
Lassen wir jeweils eine Zeile bei der Kurvenanpassung weg und halten
κ=1 fest, steigen die größten Abstände der ausgelassenen Punkte auf
0,00050, 0,07878 und 0,76656. Die Tupel sind dabei weiterhin aus
den Zielmassen gewählt. Diese Probe betrifft allein die Kurvenanpassung.

### Vergleich mit den elf Δ-Resonanzen

Wir vergleichen die Energiestufe S einer Einheit der letzten Zone.
Für die Grundzustände halten wir die aus W₀ rekonstruierten
Besetzungen fest. Für die Resonanzen gelten die Zahlen aus
[Etappe 77](RESONANCE_SCALE_2026-12-14.md) ohne N=302. Innerhalb
jeder Spalte der folgenden Gegenprobe bleibt die jeweilige Wahl der
Koeffizienten gleich. Das Profil H013 nimmt Nᵢ und W₀ aus dem Druck,
für neutrale Mesonen N₂=2/3 exakt und für φ die Grundfunktion mit
den betreffenden Werten. Die Resonanzen enthalten kein φ.

| Erlaubte Stufe S in keV | Portkoeffizienten | H013-Koeffizienten |
|---|---:|---:|
| 17 Grundmassen ohne Δ, ±2 eV | 9,2871716853 bis 9,2871716978 | 9,2871716654 bis 9,2871716876 |
| 11 Δ-Resonanzen, ±50 eV | kein gemeinsamer Wert | 9,2871836228 bis 9,2871837212 |

**Die Bereiche sind getrennt.** Mit den H013-Koeffizienten weichen
die 17 Grundmassen am Median ihrer eigenen Quotienten um höchstens
0,259 eV ab. Am Median der Resonanzen liegt das Proton um 1.215 eV
zu hoch. Das Ergebnis gilt für diese Eingaben und Tupel.

### Ein Test ohne jede Wahl eines Resonanzzustands

Für den neutralen η-Zweig mit P=Q=κ=q=0 und z=0 ist der
Energieausdruck bei N>0 durch vier teilbar. Der erste Summand
ist das Quadrat einer geraden Zahl. Der zweite ist das Vierfache
einer Summe von Quadraten. Auch 2w(w+1) und 4d sind Vielfache von
vier. Damit muss jede Masse j·S mit ganzzahligem j sein. Für den
Grundzustand gilt S = 4M₀/(E₀+φ₀), hier in MeV.

Wir lassen bei M₀ ±2 eV zu. Aus den beiden Endpunkten folgen S_min
und S_max. Für eine gedruckte Masse M mit Toleranz t liegen alle
möglichen j zwischen (M−t)/S_max und (M+t)/S_min. Fehlt darin eine
ganze Zahl, hilft auch ein größerer Suchraum für die Besetzungen
nicht. Die Bedingung ist notwendig. Ein zulässiges j beweist keine
mögliche Besetzung.

| Fassung und eigene η-Grundmasse | Mögliche Zeilen bei ±50 eV | Bei ±100 eV |
|---|---:|---:|
| H013 · 548,80002432 MeV | **0/10** | 0/10 |
| H014 · 548,78123764 MeV | 5/10 | 9/10 |

Bei N=49 liegt das nächste Vielfache 74.480 in H013 um 853,15 eV
unter 691,7094 MeV. Selbst für diesen günstigsten Fall müsste die
Grundmasse bei festem Grundterm um mindestens 637 eV steigen,
um das ±50-eV-Fenster zu erreichen. In H014 fehlen nur 1,31 eV
an der Zielmasse. Die zehn Resonanzmassen sind in beiden Fassungen
gleich gedruckt. Die [Primärstellen](../03_notes/ETA_PRIME_SOURCES_2026-12-14.md)
zeigen unterschiedliche Grundterme. Ein Teil der Tabellen könnte aus
einem anderen Rechenstand stammen. Welcher Stand tatsächlich verwendet
wurde, bleibt offen.

## 86 · Wie pflanzt sich eine Abweichung fort?

Im [Baryonenprogramm](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_wscan_baryons.py#L134-L155)
erhalten einspaltige Zeilen q=0. Die
[z-Klassifikation](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_z0_classify.py#L54-L69)
übernimmt diese Expansion. Die zwölf Δ-Zeilen sind einspaltig.
Die [Begleittexte in H013 und H014](../03_notes/RESONANCE_SELECTION_SOURCES_2026-12-14.md)
geben dafür q=2 an. Damit ändern sich bereits die verwendeten
Koeffizienten. Insbesondere geht N₃(2,2) im ursprünglichen Lauf
gar nicht in diese zwölf Zeilen ein.

Wir wiederholen die kombinierte Suche aus [Etappe 67](RESONANCE_CROSSCHECK_2026-12-14.md)
nach jeder einzelnen Änderung. Die Auswahl gewichtet Masse, Bandbreite
und Abstand zur Anregungskurve. Ein gemeinsamer Treffer verlangt hier
weniger als 2 MeV und höchstens 0,5 Abstand in K_B.

| Schritt, jeweils auf dem vorigen aufgebaut | Treffer | Median des absoluten Massenfehlers | Kleine Abweichung in f |
|---|---:|---:|---:|
| S012 mit q=0 | 11/12 | 0,15857 MeV | 1/12 |
| Nur q auf 2 setzen | 12/12 | 0,16033 MeV | 0/12 |
| Dazu H013 für N=134 und 137 | 12/12 | 0,12505 MeV | 0/12 |
| Dazu allein N₃(2,2) aus Anhang B | 12/12 | 0,04090 MeV | 0/12 |

Die beiden vertauschten Dezimalblöcke stehen auch in der späteren
[IGW-Fassung](../03_notes/ORDER_LIMIT_SOURCES_2026-12-14.md).
Ihre Herkunft lässt sich damit nicht Wessel zuschreiben.
Beim letzten Schritt ersetzen wir 2,016775711 durch 2,12190443.
Der [Kommentar im Programm](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/formulae.py#L166-L176)
schätzt den Einfluss auf weniger als 0,05 MeV. Für ein festes Tupel
folgen direkt ΔM = μα₊·ΔN₃·w(w+1) in Energieeinheiten und
ΔK_B = ΔN₃·w/2. Die Schätzung wird bei neun der zwölf vorher
ausgewählten Tupel und bei zehn der zwölf Tupel aus Etappe 77
überschritten.

Bei N=419 ergibt die alte Besetzung mit w=98 **+2,368 MeV** und
**+5,151 in K_B**. Die neue Suche wechselt von (32,44,98,36)
auf (32,45,69,10). Damit liegen die Massenfehler vor und nach
der erneuten Suche bei −0,164 und +0,284 MeV. Beide Lösungen
verletzen (9b,c). Insgesamt ändern sich zehn von zwölf Besetzungen,
obwohl die Trefferzahl gleich bleibt. Die Probe lokalisiert die
Empfindlichkeit. Sie entscheidet nicht, welche Fassung von N₃
historisch eingesetzt wurde.

[Alle zwölf Änderungsfolgen](../05_analysis/wessel_propagation_results.json) ·
[Quellbelege und Abhängigkeiten](../03_notes/WESSEL_TESTS_2026-12-14.md)

## 87 · Warum sechs richtige Nachkommastellen nicht genügen

Für den Λ-Zweig stimmen **beide Steigungen auf sechs Nachkommastellen**
überein. Wir konnten alle zwölf publizierten Besetzungen dieses Zweigs
mit der Zielsuche nachrechnen. Die übrigen vier Λ-Zeilen bleiben in
der [Ergebnisdatei](../05_analysis/wessel_transfer_results.json)
sichtbar. Sie gehören nicht zur ausgewählten Kurve.

| Rechnung für f(N) = a·N/(N+1) + b·N | a | b |
|---|---:|---:|
| Portformel mit P=q=0, Q=1, κ=0 | 0 | 0,0070009521 |
| Beide Koeffizienten an die zwölf Punkte angepasst | −0,0001359112 | 0,0070005769 |
| Nur b angepasst, a wie in der Formel fest | 0 | 0,0069988577 |

Die ersten beiden Werte von b runden auf 0,007001. Der größte
Abstand der angepassten Kurve zu den Punkten beträgt 0,00136138
wie im [Protokoll](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/baryon_iter_consistency.txt#L50).
Beim Vorwärtsrechnen aus N ergibt die Portformel aber nur bei
**Λ(1670), N=54** genau das ausgewählte Tupel. Schon eine kleine
Verschiebung von f kann die letzte ganzzahlige Besetzung ändern.

### Kann eine andere Kurve alle zwölf Tupel erzeugen?

Wir nehmen den ganzen zulässigen Restbereich je Tupel anstelle
seines geometrischen Mittels. Aus W(N) = W₀·(1+f(N)) erhalten wir
für jede Ordnung N einen schmalen Bereich für a/(N+1)+b.
Bei N=22 reicht er von 0,0070007579 bis 0,0070009321.
Bei N=55 beginnt er erst bei 0,0070036186.

Bei festem a=0 liegen höchstens fünf Bereiche übereinander.
Für freies a und b prüfen wir die Teilmengen der zwölf Zeilen.
Für jedes Paar muss die Untergrenze der einen Zeile nach Abzug
von a/(N+1) unter der entsprechend verschobenen Obergrenze der
anderen liegen. Jede solche Ungleichung begrenzt a von einer Seite.
Überlappen diese Grenzen, existiert auch ein gemeinsames b.
Die Endpunkte werden aus dem Port numerisch ermittelt. Die anschließende
Elimination erfolgt mit rationalen Zahlen.

**Auch mit zwei frei gewählten Parametern sind höchstens fünf der
zwölf Tupel gemeinsam möglich.** Für N=22, 37, 54, 58 und 73 liefert
der Rechner ein konkretes Beispiel und zerlegt W(N) noch einmal
vorwärts. Wenn wir jedes Intervall auf beiden Seiten um 10⁻¹⁰
verbreitern, bleibt die Obergrenze fünf. Zusätzliche Einschränkungen
aus (9) können diese Zahl nur senken.

Die Aussage gilt für die zwölf ausgewählten Tupel bei festem W₀,
dem Restintervall des Ports und z=0. Andere Besetzungen mit ähnlicher
Masse und Bandbreite sind eine eigene Frage. Der [Quellenvergleich](../03_notes/WESSEL_TESTS_2026-12-14.md)
trennt die beiden Suchprogramme.

## 88 · Retten andere Besetzungen den Λ-Zweig?

Wir lassen die zuvor ausgewählten Tupel ganz fallen. Jede ganzzahlige
Besetzung mit weniger als 2 MeV Massenabstand und höchstens 0,5
Abstand in K_B ist als Alternative zugelassen, sofern ein Rest nach
(16) existiert. Diese Fenster und der feste Wert a=0 stehen im
[Nachtrag zum Prüfplan](../00_admin/WESSEL_TESTPLAN.md) in `b309e28`.
Gerechnet wird mit dem Portprofil bei Q=1 und κ=q=P=z=0.

| Auswahl | Tupel im Fenster | Zeilen mit mindestens einem Tupel | Formelwert von b | Bestmögliches gemeinsames b |
|---|---:|---:|---:|---:|
| Zwölf markierte Λ-Zeilen | 361 | 12 | 2 | 8 |
| Dieselben mit (9a–d) | 116 | 7 | 2 | **4** |
| Alle 16 Λ-Zeilen | 441 | 16 | 2 | 9 |
| Alle 16 mit (9a–d) | 132 | 10 | 2 | **4** |

Bei u=33 übersteigt schon der erste Massenterm mit dem konstanten
Zusatz sämtliche Zielmassen samt Toleranz. Die Restkapazitäten der
ersten und zweiten Zone begrenzen v und w. Aus |N₃w/2−d−K_B| ≤ 0,5
folgen je Tripel höchstens zwei Kandidaten für d. Eine frei gewählte
Obergrenze für die letzte Zone ist damit entbehrlich.

Für jedes Tupel folgt aus dem Restintervall ein Bereich für b.
Wir prüfen zwischen allen aufeinanderfolgenden Intervallgrenzen,
wie viele **verschiedene Zeilen** gleichzeitig erreichbar sind.
Wegen der offenen Untergrenzen kann an einer Grenze selbst kein
höheres Maximum entstehen. Eine zweite Zählung mit sortierten
Eintritts- und Austrittswerten bestätigt das Ergebnis. Die
angegebenen Beispiele werden durch Zerlegung von W(N) geprüft.

Mit b aus dem Port treffen N=54 und 94. Bei N=94 trifft ein
anderes Tupel als das zuvor ausgewählte. Mit den zusätzlichen
Schranken und b≈0,007000925443343 treffen N=37, 54, 71 und 94.
Diese Steigung ist **nachträglich gewählt**. Bei N=22, 55, 58, 70
und 73 bleibt in den zwölf markierten Zeilen unter (9) gar kein
Tupel im Fenster. Bei Λ(1405) verletzen alle drei
Möglichkeiten (9b) und (9c). Bei Λ(1690) verletzen beide Möglichkeiten
(9c). Selbst ein Weglassen von (9d) würde diesen beiden Zeilen
also nicht helfen. Die strenge Anwendung von (9) auf alle Anregungen bleibt eine
eigene Annahme. Der Vergleich ohne diese Annahme steht daneben.

[Alle 441 Kandidaten, Intervalle und Beispiele](../05_analysis/wessel_transfer_results.json)
stehen unter `lambda_alternatives`. Die letzte Spalte variiert nur b.
Die Zahl fünf aus Etappe 87 galt für andere Bedingungen, nämlich
feste Tupel bei zwei freien Parametern.

## Abgleich mit den elf Punkten in Wessels Überblick

| Punkt | Was wir eigenständig prüfen konnten | Grenze |
|---|---|---|
| 1–3 · Implementierung, Reproduktion, Formelzuordnung | 21 Python-Referenzmassen und dokumentierte Formelstellen | Kein bitweiser C-Vergleich und keine lückenlose Zeilenprüfung des Fremdcodes |
| 4 · Empfindlichkeit | Drei Einzelraster und drei Paarraster | Weitere Strukturvarianten und die vollständige historische Kalibrierung offen |
| 5 · Korrekturen | Ladungsbeitrag in J0060, [Zeitvergleich](RESONANCE_CROSSCHECK_2026-12-14.md), N₃-Probe | Herkunft aller früheren Programmfehler offen |
| 6 · Mesonen | 23 neutrale Zieltreffer samt Kurvenprüfung | Nur drei Gruppen mit mehr als zwei Punkten |
| 7 · Baryonen | [145 Klassifikationen und Massensuche](RESONANCE_CROSSCHECK_2026-12-14.md), getrennte Δ-Probe | Λ-Steigung bestätigt, höchstens fünf der zwölf Tupel auf einer gemeinsamen Kurve. Die vollständige iterative Gruppierung der 18 Sektoren bleibt offen |
| 8 · Anhang B | 24/24 Grundzahlen im Programmfenster, bei W₀ 20/21 im gemischten und 16/21 im rein absoluten Fenster | Die Schleife über sechs Nᵢ in fünf Sektoren ergibt 30 Prüfungen. 24 bestehen, vier liegen im weiteren Fenster, zwei außerhalb. Die Kurzangabe 26/29 ist damit nicht reproduziert. |
| 9–10 · Teilchensuche | Beide Gruppen und Zufallssummen reproduziert, exakte Vertauschung und N-Kontrolle ergänzt | Retrospektiv, kein unabhängiger Prognosetest |
| 11 · Dichte | 18 Ausgaben und alternative Suchräume getrennt geprüft | Erst nach Wiederaufnahme des vorgesehenen Tupels lässt sich dessen Eindeutigkeit prüfen |

Eine günstige nächste Gegenprobe ist die historische Herkunft der
identischen η-Anregungsspalten in H013 und H014. Schon ein
Ausdruck mit Grundterm, Energieeinheit und N=49 würde mehrere
Erklärungen trennen. Bis dahin behandeln wir die Fassungen getrennt.
