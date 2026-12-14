# Michael Wessels Vergleichsrechnungen im Quelltext

14.12.2026 · S012 · [Prüfplan](../00_admin/WESSEL_TESTPLAN.md) ·
[Bericht](../06_docs/WESSEL_TESTS_2026-12-14.md) ·
[Eingaben](../04_reconstruction/alpha_audit/wessel_tests.json)

## Abgrenzung und Belege

Michael Wessel, *Heim’s Mass Formula — Inspected*, Git
[887848bf39902f4c40bf82693da422f9faa2e479](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L118-L183).
Alle S012-Verweise unten gelten für diesen Stand. Am 14.12.2026 über
GitHub gelesen. Keine fremden Programme ausgeführt. Die Zahlen in der
Eingabedatei wurden zeilenweise aus den angegebenen Feldern extrahiert.
Die Nachrechnung verwendet eigene Implementierungen. Für die Verwendung
der Referenzdaten gilt der [Rechtehinweis](../THIRD_PARTY_NOTICE.md).

| Quelle bei Wessel | Felder und Prüfung |
|---|---|
| [Teilchen](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/particle.py#L51-L58), [Referenztest](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/test_reference_masses.py#L38-L74) | Die 21 Namen und Massen in `ground` stehen in Zeile 43–63 des Tests. Acht Nachkommastellen in MeV. Die Quantenzahlen und älteren empirischen Referenzen stehen schon in [wessel_inputs.json](../04_reconstruction/alpha_audit/wessel_inputs.json). |
| [Konstanten](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/constants.py#L41-L75), [Masse](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/formulae.py#L652-L689), [vier Varianten](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/modes_table.py#L76-L108) | `legacy_2006` und `heim_1989` mit und ohne ausgeklammerten Ladungsterm. In [full_reproduction.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/full_reproduction.py#L126-L155) wird zusätzlich ein mittlerer Quotient aus den Zielen ermittelt. |
| [Tabelle II](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L74-L106) | Die ersten 17 verschiedenen Grundmassen ohne Δ stimmen mit H013 überein. Die vier abweichenden Δ-Werte aus Z. 103–106 stehen in `secondary_delta_MeV`. Zuordnung o ↔ Δ wie im Port. |
| [Anhang B](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/verify_anhang_b.py#L26-L105), [Bewertung](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/verify_anhang_b.py#L132-L216), [Protokoll](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anhang_b_verification.txt) | `appendix` ergänzt zehn Konstanten, zwei Reihen für Q, B, H, A und fünf N₄. Für die anderen 25 Nᵢ und 21 W₀ verwenden wir die bereits erfassten [Druckzahlen](../04_reconstruction/alpha_audit/order_limit_inputs.json). |
| [Empfindlichkeit](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/sensitivity.py#L45-L73), [Raster](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/sensitivity.py#L236-L265) | Verlust ist die Summe quadrierter relativer Differenzen für 20 positive Bezugsgrößen. Je Faktor 201 Werte von 0,9 bis 1,1. Je Paar 41×41 Werte von 0,95 bis 1,05. |
| [Suchplan](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/POST_1989_PREREGISTRATION.md), [Ziele](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/post_1989_test.py#L24-L55), [Lauf](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/post_1989_test.py#L60-L184), [Zufall](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/post_1989_test.py#L238-L262), [Ausgabe](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/post_1989_test_results.txt) | `targets` enthält die Quellzeile, Masse und Zuordnung im Programm, dann die gefundene Masse und acht Zustandszahlen aus der Ausgabe. Zufallswerte sind nur als Summen veröffentlicht. Die kumulierten Zahlen stehen in `random_cumulative`. |
| [Dichteplan](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/LATTICE_DENSITY_PREREGISTRATION.md), [Kandidaten](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/lattice_density_check.py#L41-L129), [Zielwahl](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/lattice_density_check.py#L145-L160), [Ausgabe](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/lattice_density_results.txt) | `density` enthält Zielmasse, die zwei kleinsten absoluten Abstände in MeV, Gesamtzahl und sieben Anzahlen. Die Reihenfolge der Fenster ist 2 und 100 eV, 1, 10 und 100 keV, 1 und 10 MeV. |
| [Tabelle IV](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L180-L207), [Suche](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_wscan.py#L21-L97), [Zuordnung](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_wscan.py#L106-L154), [Kurven](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_consistency.py#L53-L148) | `meson_Q` enthält das vorgegebene Q je neutraler Zeile. Die erste Komponente je Tabellenzeile kommt aus den früher erfassten Resonanzen. κ ändert bei dieser Suche weder Masse noch K_B. Es geht erst bei W₀ ein. |

Die Quellen liefern hier Vergleichszahlen ohne statistische
Messunsicherheiten. Die angezeigte Genauigkeit dient zur Prüfung der
Ausgabe. Bei Massen mit acht Nachkommastellen in MeV ist die letzte
Einheit 0,01 eV. Bei den Suchergebnissen mit zwei Stellen sind es
10 keV. Für die Resonanzmassen mit vier Stellen sind es 100 eV.
Die angegebenen Suchfenster sind Entscheidungskriterien.

## Modellbeschreibung und Primärbelege

- [J0060, H021, Druck 704 und 709](WESSEL_SOURCES_2026-12-14.md)
  begründet den separaten Ladungsbeitrag. Bei den übrigen Porttermen
  bleiben insbesondere die Lesart von N₃, die Vorzeichen, die
  vierte Wurzel und der Umgang mit negativen Resten eigene Annahmen
  des Vergleichs. Die Rechenprofile sind durch die oben verlinkten
  Programmstellen definiert.
- [J0033, H013, PDF 16–25 und 50–60](ORDER_LIMIT_SOURCES_2026-12-14.md)
  liefert (9), (11), (14), (16), Tabellen und Koeffizienten.
  [Tabelle I und II](RESONANCE_SELECTION_SOURCES_2026-12-14.md)
  stehen auf PDF 50 und 51. Die 19 Tupel stammen aus
  [resonance_sources.json](../04_reconstruction/alpha_audit/resonance_sources.json).
  Für e₀ und e⁻ verwenden wir die zwei zusätzlichen Massen in
  `order_limit_inputs.json`. Das Tupel wird dort nicht separat verglichen.
- [H013 und H014, η-Formeln und Tabellen I, II, IV](ETA_PRIME_SOURCES_2026-12-14.md)
  bestimmen die beiden Fassungen der Selbstkopplung, die Grundmasse
  und die zehn neutralen Ziele. Für die [Δ-Übertragung](../06_docs/RESONANCE_SCALE_2026-12-14.md)
  bleiben die elf Besetzungen aus Etappe 77 einschließlich der
  damaligen Ausschlussentscheidung zu N=302 erhalten.

## Unterschiede zwischen Plan und Programm

1. Im Suchplan sind B⁰ und B± in einer Zeile zusammengefasst. Das
   Programm trennt sie. Bei den neueren Zielen wird Σ_c zweimal
   geführt und die Top-Ladung auf 1 gesetzt. Die Gruppen und
   historischen Einstufungen übernehmen wir für die Reproduktion aus
   S012. Eine unabhängige Datierung aller Entdeckungen oder Aktualisierung
   der Massen fand hier nicht statt.
2. Der Plan nennt N bis 25. Im Lauf wird die Masse direkt über vier
   ganze Besetzungen minimiert. Es fehlt ein Nachweis, dass eine
   Ordnung N zu diesen Zahlen führt. Die zweite Obergrenze ist im
   Funktionskopf 70. Bei der Übergabe an Position acht steht dort
   der Wert 40 der letzten Zone. Die letzte Zone bleibt bei 40.
   Die Zufallswerte P und Q sind unabhängig gleichverteilt von 0 bis 4.
   Die Ladung stammt aus der Liste `0,0,0,1,1,2`. Startwert 20260516.
3. Der Dichteplan nennt 19 Tabellenmassen. Die Schleife übergeht
   zusätzlich e₀ und verwendet für die 18 übrigen Zeilen eine
   berechnete Masse. Sie zählt alle positiven Kandidaten im Fenster.
   Der Wert 10 ist im Plan zugleich Obergrenze der mittleren und
   Untergrenze der hohen Dichte. Im Programm gilt er als mittel.
4. Der Ausgabetest für Anhang B akzeptiert eine kleine absolute
   **oder** relative Differenz. Die Hauptschwelle ist 10⁻⁶ und bei W₀
   10⁻⁴. Das zweite Kennzeichen erlaubt hundertmal die absolute
   Schwelle oder eine relative Abweichung unter 10⁻⁴. Die numerische
   Übereinstimmung mit einem solchen Kennzeichen bestätigt keine
   Lesart des Originals.

Der [frühere Vergleich](WESSEL_SOURCES_2026-12-14.md) deckt die
anderen Suchprogramme und Lebensdauern ab. Die Übersicht im
[Bericht](../06_docs/WESSEL_TESTS_2026-12-14.md) trennt diese Ergebnisse
von den neu gerechneten Tests.

## Abhängigkeiten und Eingriff in N₃

Der Vergleich ist nachträglich hinzugekommen. [g_tables.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L281-L292)
liefert zwölf Δ-Ziele. [expand_to_states](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_wscan_baryons.py#L134-L155)
ordnet einer einzelnen Masse q=0 zu.
[resonance_z0_classify.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_z0_classify.py#L54-L114)
verwendet die Expansion und wählt erst nach der Eingrenzung der Kandidaten
mit einem zweiten Kriterium. Die Zahl der gemeinsamen Treffer hier
bezieht sich auf diese Wahl. Für den reinen Massenvergleich gibt es
die beiden getrennten Felder `mass_only_dM` und `mass_only_dKB`.

Unsere [Suchrechnung](../scripts/audit_resonance_search.py) in den
Etappen 66–68 übernimmt die Zuordnungen für die Reproduktion. Die
[Umschrift](../scripts/audit_resonance_selection.py) ersetzt in Etappe 69
die Ladung durch 2. Die [Quellenprüfung](ORDER_LIMIT_SOURCES_2026-12-14.md)
ersetzt die Massen zu N=134 und 137 im Zweig `manuscripts`.
[Etappe 77](../scripts/audit_resonance_scale.py) hat für Δ bereits
N₃ aus dem Druck und feste Besetzungen. Die Skalenrechnung erbt
also die neutrale Δ-Zuordnung aus S012 nicht.

Für die isolierte Probe verwenden wir [den Portwert](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/formulae.py#L155-L194)
und den Wert für k=q=2 aus H013 PDF 57–60. Der optionale Austausch
in [grid und search](../scripts/audit_resonance_search.py) betrifft
die dritte Zonengrenze, das Energiepolynom, die Bandbreite, den
rekonstruierten Rest und die Bewertung von f. Die Speicherung der
Zwischenergebnisse trennt beide Läufe. W₀, a, b und die übrigen Nᵢ
bleiben beim letzten Eingriff fest. Die [Auswertung](../scripts/audit_wessel_propagation.py)
unterscheidet Einzelwirkung und erneute Auswahl. Die Aussage zur
Massenänderung setzt feste Besetzungen und die 2006er Einheit voraus.
Eine Erklärung des abweichenden Koeffizienten folgt aus der Gegenprobe
allein nicht.

## Λ · Rundung und Inversion

Nachtrag zur Kontrolle der siebten Aussage in der
[Projektübersicht](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L148-L156).
Die zwölf `lambda_Q1_nmps` sind die vier ganzzahligen Einträge
der Zeilen mit Q=1 aus [baryon_iter_consistency.txt](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/baryon_iter_consistency.txt#L73-L90).
P, N, Bandbreite und Masse kommen aus dem bisherigen Datensatz.
Der iterative Lauf gibt vier weiteren Λ-Zeilen Q=5.
Die [separate Klassifikation](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/baryon_z0_classification.txt#L50-L65)
vergibt dort Q=1 und z≠0. Nur die Mitgliedschaft der zwölf
verglichenen Zeilen und ihre Besetzungen werden gleichgesetzt.

[Die Rückrechnung](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_consistency_baryons.py#L62-L85)
verwendet die geometrische Mitte des Restintervalls und passt zwei
Koeffizienten mit kleinsten Quadraten an.
[anregung_ab_initio.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anregung_ab_initio.py#L227-L233)
übernimmt b bereits auf vier Stellen gerundet. Für den Vergleich auf
sechs Stellen bestimmen wir deshalb beide Zahlen aus den Formeln neu.
Als Kontrolle dient der [protokollierte maximale Rest](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/baryon_iter_consistency.txt#L50).
Die [Intervallprobe](../scripts/audit_wessel_transfer.py) nutzt (11),
(14) und (16) bei festem W₀ des Ports, Q=1, κ=0 und z=0. Schranken
zu den Eingaben stehen in den [Anmerkungen zu (9) und (16)](RESONANCE_SELECTION_SOURCES_2026-12-14.md).

Für die Alternativprobe gelten die [vorher festgehaltenen Grenzen](../00_admin/WESSEL_TESTPLAN.md).
Bei (9a) stammt M₀ aus der zugehörigen Λ-Grundrechnung des
2006er Profils, die weiteren Grenzen werden einzeln an den
verschobenen Besetzungen geprüft. Die 441 Kandidaten verwenden
die Intervallgrenzen aus (16) vor der Ausgabe auf 15 Nachkommastellen.
Auch die vier zusätzlichen Zeilen werden hier mit Q=1 untersucht.
Das entspricht der z-Klassifikation, beim iterativen Lauf hatten
sie Q=5.
