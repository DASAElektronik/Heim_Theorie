# Welchen Teil der Tabelle liefert die Rechnung aus N?

Etappen 66–68 · 14.12.2026 · [Vergleichsansicht](../07_outputs/Resonanzvergleich.html) ·
[Quellen](../03_notes/WESSEL_SOURCES_2026-12-14.md) ·
[Prüfplan](../00_admin/RESONANCE_CROSSCHECK_PLAN.md)

**Nachtrag zu den Ladungen.** Die Namen in diesem Vergleich folgen
dem Port. Der linke Eintrag −85 gehört im Original zu Σ(3000)⁺.
[Abgleich und korrigierte Vorwärtsprobe](RESONANCE_SELECTION_2026-12-14.md)

**Bei η′ schließt die Standardgrenze den passenden Zustand aus.**
Die Gegenrechnung bestätigt alle 181 veröffentlichten Zuordnungen
von Michael Wessels Projekt im Stand [887848b](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md).
Erweitern wir danach die zweite und dritte Zone, wechseln neun
Mesonenzustände die Klasse. Die Baryonen behalten ihre Zuordnung.
Die Aussage gilt für die beiden z-Suchen. Die in der README beschriebenen
23 Mesonentreffer stammen aus einem anderen Programm.

## 66 · Mesonen und Ladungsmasse

Wir vergleichen die 36 Ladungszustände aus Tabelle IV. Die rückwärts
gerichtete Suche kennt Tabellenmasse und K_B. Sie ermittelt für jeden
Wert von Q eine Besetzung und vergleicht dann die daraus abgeleitete
Anregung mit der Funktion aus (14). Als z=0 zählt hier |Δf| < 0,05.
Die Zahl ist eine absolute Schwelle im Programm. Über die wirkliche
Spinänderung eines Teilchens entscheidet dieser Test allein nicht.

| Mesonen | Standard | Zonen 2 und 3 erweitert | Auch Zone 4 frei¹ |
|---|---:|---:|---:|
| Als z=0 eingestuft | 5 | 12 | 11 |
| Davon mit Restintervall und (9b–d) | 3 | 4 | 4 |
| Nach Zielsuche mit höchstens 0,5 Abstand in K_B² | 30 | 36 | 36 |

¹ Die vierte Zone ist eine nachträgliche Diagnose. ² Für diese Zeile
nehmen wir das Minimum des Suchfehlers vor der Bewertung von Δf.
Bei der erweiterten Suche liegen hier alle 36 Massen innerhalb 0,056 MeV
von den theoretischen Tabellenwerten. Diese Nähe ist selbst Teil der Auswahl.

Die Erweiterung ändert 22 Besetzungen. Acht der zehn P=0-Zeilen
gewinnen die Klasse z=0. K*(1420)⁰ verliert sie. Hier sinkt zwar
der absolute Massenfehler von 0,14165 auf 0,04409 MeV, doch |Δf|
steigt von 0,01844 auf 0,13400. Pro Q bleibt nur die nach Masse und
Bandbreite beste Besetzung für die nächste Stufe übrig. Damit kann
die Zahl der z=0-Fälle bei größerem Suchbereich auch sinken.

**η′(958) bei N=144.** K_m läuft bis 32 und die verschobene zweite
Besetzung ist K_m−1. Die benötigte 33 wird erst bei K_m=34 erreicht.
Diese einzelne Änderung genügt. Die Zonen wechseln von (24,31,47,19)
auf (24,33,31,3). K_B bleibt 28. Der absolute Massenfehler sinkt von
13,63505 auf 0,02975 MeV. Die Rechnung mit festem N, Q=κ=0 erreicht
ebenfalls den zweiten Satz. Die 128 eV in [Etappe 65](ETA_PRIME_2026-12-14.md)
beziehen sich auf andere Konstanten.

**J0060 klärt den Ladungsterm.** In [Band IV, S. 704–705 und 709](https://burkhardheim.de/media/f/69aed247-b7d3-57f4-872f-f81b5680b035#page=5)
steht in (192) μ₋=4μα₋ und weiter M_q=qμ₋. Die Ladungsmasse wird
zu den drei übrigen Beiträgen addiert. Das stützt Wessels Lesart.
Pro Einheit q entspricht der Beitrag im verwendeten Profil rund
0,004120 MeV. Würde α₊ nochmals mitmultipliziert, blieben rund
0,0000755 MeV. Für η′ ist q=0. Das offene Problem in (8c) bei N₃
ist von diesem Befund unabhängig.

## 67 · Baryonen und der Wert −85

| Baryonen | Standard | Zonen 2 und 3 erweitert | Auch Zone 4 frei |
|---|---:|---:|---:|
| Als z=0 eingestuft | 26 | 26 | 26 |
| Davon mit Restintervall und (9b–d) | 6 | 6 | 5 |
| Nach Zielsuche mit höchstens 0,5 Abstand in K_B | 144 | 144 | 145 |
| Nach Zielsuche mit weniger als 2 MeV Massenfehler | 143 | 143 | 144 |

Die ersten beiden Suchen wählen dieselben 145 Besetzungen. Im dritten
Lauf ändern sich 17. Λ(1670) verliert die Klasse z=0, Ξ(2030)± gewinnt
sie. Der absolute Massenfehler für N(2100)⁰ bleibt bei 2,843 MeV.

Für Σ(3000)⁻ ist K_B=−85 eingetragen. Mit d≤49 und ρw≥0 folgt
K_B=ρw−d≥−49. **Die Differenz von mindestens 36 ist unvermeidlich.**
Ohne die feste Obergrenze für d liefert die Zielsuche (33,29,9,97)
und K_B≈−85,305. Die Masse weicht um rund −0,028 MeV ab. Die negative
Bandbreite verletzt weiterhin (9d). Damit ist die Tabellenzahl
rechnerisch eingegrenzt, ihre physikalische Interpretation bleibt offen.

## Die Gegenprobe mit festem N

Die Funktion `forward` sieht nur k, P, Ladung, N, Q und κ. Die zu
prüfende Masse und K_B gehen erst nach der Auswahl in den Vergleich ein.
Wir übernehmen die Grundfamilien aus der Zuordnung des Ports. Bei den
Mesonen ist Q=0 außer für ω(783), Φ(1019) und ω(1675) mit Q=2.
Für diese drei setzen wir versuchsweise κ=1, ebenso bei den K-Mesonen.
Für die übrigen Mesonen gilt κ=0. Bei Baryonen ist Q=1 außer für Δ
mit Q=3. κ=1 gilt hier nur für Ξ. Diese Festlegungen und die Ladungsspalten
sind Modellannahmen. Die Alternative mit Q=κ=0 für alle zehn P=0-Zeilen
ist separat gespeichert.

| Rechnung | Zustände | Mit vierter Zone | ΔM bis 0,1 MeV und ΔK_B bis 0,5¹ | Davon auch (9b–d) |
|---|---:|---:|---:|---:|
| Mesonen nach Familie | 36 | 36 | 6 | 4 |
| Baryonen nach Familie | 145 | 103 | 2 | 2 |
| Zusätzlich P=0 als η | 10 | 10 | 8 | 4 |

¹ Beträge der Fehler. Die letzte Zeile ist eine Teilmenge mit anderer
Annahme. Die 42 fehlenden vierten Zonen haben jeweils einen Rest über
eins. Dafür existiert kein d≥0 mit dem benötigten Exponentialintervall.
Wir erzwingen keine Umbesetzung. Der historische Rechenweg bleibt offen.

Bei den Mesonen bestehen ε, η′(958), f(1270) und D(1285) die beiden
Zahlentests und (9b–d), bei den Baryonen Λ(1670) und Λ(2100).
Das ist eine andere Auswahl als bei der Rückwärtssuche. Auch die
vier Mesonen nach Filterung in Abschnitt 66 sind eine andere Gruppe.
Die grundmassenabhängige Grenze (9a) ist hier nicht geprüft.

## 68 · Lebensdauern der Grundzustände

Alle 21 berechneten W₀ stimmen auf die angezeigten zehn signifikanten
Stellen mit der [Kontrollausgabe](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anhang_b_verification.txt#L70-L92)
überein. Für die 18 positiven Zeitreferenzen aus [particle.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/particle.py#L100-L120)
berechnen wir die Grundmasse aus den Zonen, die Selbstkopplung und die
Lebensdauer. Die Referenzmasse wird dabei nicht eingesetzt.

| Prüfmaß | c/ω=¾ | c/ω=1 |
|---|---:|---:|
| Verhältnis zwischen ⅓ und 3 | 17 | 16 |
| Relative Abweichung höchstens 12 % | 13 | 13 |
| Relative Abweichung höchstens 1 % | 7 | 7 |

Die [README](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L1638-L1660) nennt für die engeren
Grenzen 15 und 8. Diese beiden Zahlen reproduzieren wir mit den
gespeicherten Referenzen nicht. Außerhalb von 12 % liegen beim
Standardwert η, Ω⁻, Σ⁰, Δ⁺⁺ und Δ⁻. Für Σ⁰ ergibt sich
4,291·10⁻¹⁵ s gegenüber 7,4·10⁻²⁰ s, ein Faktor von rund 58.000.
Für Ω⁻ steigt das Verhältnis bei der Änderung von c/ω von 1,605 auf
9,190. Das erklärt den Wechsel von 17 auf 16.

Wir ändern nur die beiden Vorkommen in b₂. Der Faktor 3 wurde direkt
geprüft. Das Programm des Vergleichsprojekts verwendet als Grenze
eine halbe Zehnerpotenz, also √10. Hier liefern beide Schwellen dieselbe
Zahl. Die vier Δ-Zeiten teilen einen Bezugswert. Auch die Auswahl
der Klammerungen ist aus früheren Vergleichen bekannt. Die Zählung
ist keine unabhängige Bestätigung der Theorie.

## Rechenverfahren und Grenzen

Mit a=N₁, b=3N₂/2 und ρ=N₃/2 als lokalen Zonenkoeffizienten gilt

```text
u = K_n−1,  v = K_m−1,  w = K_p−1,  d = K_σ−1
b v² < a((u+1)³−u³)
ρ w < min(b(2v+1), a((u+1)³−u³)−b v²)
K_B = ρ w − d
```

Der Standardlauf begrenzt die vier K-Indizes auf (32,32,48,32) bzw.
(50,70,100,50). Die zweite Rechnung lässt v und w bis zu den beiden
Ungleichungen laufen. Für die Restprüfung muss zwischen exp(−β(d+1))
und exp(−βd) Platz innerhalb aller drei vorhergehenden Zonen bleiben.
Der Test wird erst nach der Auswahl angewandt, ebenso (9b–d).

Pro Q minimiert die Suche |ΔM| in MeV plus 100·max(0, |ΔK_B|−0,5).
Die ganzzahligen Nachbarn von ρw−K_B der Tabelle genügen nach Begrenzung
auf das zulässige d-Intervall. Ein Schritt weiter kostet mindestens 50
bei höchstens 0,00929 MeV Änderung des Massenfehlers. Der Zusatzlauf
verwendet dieses Minimum ohne feste Obergrenze für d. Er prüft für
jedes berücksichtigte Q, dass bereits der erste ausgelassene Kubusindex
über seinen Massenbeitrag jeden besseren Treffer ausschließt.
Die Vollständigkeit gilt für dieses Bewertungsmaß und den vorgegebenen
Q-Bereich. Andere zulässige Besetzungen können beim Test von Δf
besser abschneiden.

Für Mesonen wird anschließend der kleinste Betrag von Δf unter den
Kandidaten mit höchstens 1 MeV und 0,6 Bandbreitenfehler gewählt.
Fehlen solche Kandidaten, gilt das erste Bewertungsmaß. Für Baryonen
kommen 50·|Δf| zur Bewertung hinzu. In beiden Fällen wird die Mitte
des Restintervalls geometrisch gebildet. Bei festem N entfällt
die gesamte Zielsuche.

[Rechner und Aufrufe](../scripts/README.md) ·
[181 Einzelvergleiche](../05_analysis/resonance_search_results.json) ·
[Zeitwerte](../05_analysis/extended_lifetime_results.json) ·
[Tests](../tests/test_extended_comparison.py)

Als Nächstes lohnt die Frage, ob die Konzentration auf nur eine
Besetzung je Q rechnerisch bessere zulässige Lösungen verdeckt.
Dazu wären die Grenzen vor der Auswahl anzuwenden und sämtliche
erreichbaren Restintervalle mit dem vorgegebenen N zu vergleichen.
