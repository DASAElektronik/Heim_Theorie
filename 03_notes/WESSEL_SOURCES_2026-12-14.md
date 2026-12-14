# Belege zum Vergleich mit Michael Wessels Projekt

14.12.2026 · [Prüfplan](../00_admin/RESONANCE_CROSSCHECK_PLAN.md) ·
[Bericht](../06_docs/RESONANCE_CROSSCHECK_2026-12-14.md) ·
[Zahlen](../04_reconstruction/alpha_audit/wessel_inputs.json)

## H021 · Synmetronik der Welt, Band IV

Burkhard Heim, *Syntrometrische Maximentelezentrik, Teil C, Synmetronik
der Welt, Band IV*, Kapitel XII. [Archivnachweis](https://burkhardheim.de/media/w/393bcf48-113b-5fc8-bf8c-c8de2c391060) ·
[Scan J0060](https://burkhardheim.de/media/f/69aed247-b7d3-57f4-872f-f81b5680b035) ·
[Archivbetrachter](https://dialog.burkhardheim.de/viewer.html).

Lokale Datei `01_sources/heim_primary/J0060_Synmetronik_Band_IV.pdf`,
91 Seiten, SHA-256 `af14387173c45747a228b676aad2467559ff8e5b9b2efc6b2275ec582a49a5bc`.
Die unten genannten Seiten wurden im Originalbild des Betrachters und
im lokal gerenderten Scan kontrolliert. Die Textebene diente der Navigation.

| Druck / PDF | Sichtbefund |
|---|---|
| 704 / 5 | In (192) stehen die elementaren Partialmassen μ± = 4μα±. Der letzte Absatz nennt vier additive Beiträge. |
| 705 / 6 | Die erste Zeile gibt die Summe M = M_P + M_S + M_I + M_q an. |
| 709 / 10 | Im ersten Absatz M_q = M₇ = qμ₋. Die folgende ausgeschriebene Summe endet mit +qμ₋ außerhalb des μ₊-Terms. |

Daraus folgt M_q = 4qμα₋. Wenn μα₊ vor die gesamte Klammer gezogen
wird, lautet der Ladungsanteil darin 4qα₋/α₊. Das stützt die
[Lesart des Vergleichsprojekts](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L418-L438).
Der Rechenvergleich verwendet q als Betrag der Ladungszahl.
Die drei Stellen datieren die späteren Typoskripte nicht und entscheiden
die N₃-Frage aus [Etappe 65](ETA_PRIME_SOURCES_2026-12-14.md) nicht.

## S012 · Rechenwege und Bezugsdaten

Michael Wessel (lambdamikel), *Heim’s Mass Formula — Inspected*,
[Git-Stand 887848b](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md). Die Ergebnisse sind eine
eigenständige mathematische Gegenrechnung zum dortigen Python-Port,
der auf Arbeiten von Eli Gildish zurückgeht. Es wurden weder fremde
Skripte noch serialisierte Kandidaten geladen und ausgeführt. Die
Zahlen im Eingabedatensatz sind getrennt von den Gleichungen erfasst.
Sie dienen ausschließlich der Reproduktionsprüfung. Die
[Nutzungsangaben des Vergleichsprojekts](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L2665-L2680)
bleiben maßgeblich für dessen Materialien.

| Beleg im fixierten Stand | Verwendung |
|---|---|
| [g_tables.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L180-L330) | 23 Mesonen- und 76 Baryonenzeilen. Name, P, N, K_B und theoretische Masse stimmen nach Aufteilung der Ladungsspalten in allen 181 Fällen mit den beiden Ergebnislisten überein. |
| [Mesonen](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/meson_z0_classification.txt#L11-L46) und [Baryonen](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/baryon_z0_classification.txt#L10-L154) | Vergleich von Q*, κ*, Betrag von Δf auf vier Nachkommastellen und z-Klasse. Die Werte entscheiden keinen einzigen Suchschritt. |
| [constants.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/constants.py#L41-L49) und [Formeln](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/formulae.py#L119-L439) | Standardprofil `legacy_2006`, kleine Lösung für α, N₁ bis N₆ und W₀. Der Faktor q in N₃ ist eine übernommene Implementierungswahl. |
| [Anregung](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anregung_ab_initio.py#L105-L202) | a und b mit ε=+1. Q wirkt über W₀. Bei κ=0 ist der Grenzwert T=1. |
| [Mesonensuche](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_z0_classify_k1.py#L60-L202) und [Baryonensuche](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_z0_classify.py#L58-L119) | Unterschiedliche Auswahl nach der Zielsuche. Die getrennte 23-Zeilen-Suche aus der README folgt einer anderen Logik. |
| [Gemeinsamer Suchkern](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_wscan_baryons.py#L40-L185) und [Rückrechnung](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/resonance_consistency_baryons.py#L62-L77) | Zonen, Zählbeginn, Bewertungsmaß und geometrische Mitte des Restintervalls. |
| [Familien](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/pdg_j_lookup.py#L13-L28) und [Grundzustände](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L138-L160) | Ansatz für die eigene Rechnung bei festem N. Für Zweierspalten verwenden wir wie die Suche 0 und +1, für Dreierspalten −1, 0, +1. Auch bei Ξ wird der zweite Eintrag in dieser Suche als +1 geführt. Das ist eine Port-Konvention. |
| [particle.py](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/particle.py#L100-L120) und [Kontrolle von W₀](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anhang_b_verification.txt#L70-L92) | 21 Sätze von Grundquantenzahlen und Port-Referenzen. Die Reihenfolge für Ξ und e unterscheidet sich. Bei der Gegenprobe wird über die Zuordnung zum Teilchen verglichen. |
| [Grundzustand](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/formulae.py#L446-L577), [Ladung](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/formulae.py#L673-L689), [Lebensdauern](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/lifetime.py#L42-L423) | Übernommene Rundungs-, Vorzeichen- und Klammerkonventionen. Die Zusatzprobe ändert c/ω an den beiden Stellen in b₂ gemäß [Methodennotiz](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/MANUSCRIPT_FINDINGS.md#L230-L268). |

Die 18 positiven Zeitwerte sind feste Eingaben des Vergleichsprojekts.
Für die vier Δ-Einträge ist derselbe Referenzwert hinterlegt.
Wir erheben hier keine neuen experimentellen Daten. Die 181 Zeilen
prüfen die implementierte Transkription. Eine erneute Sichtung jeder
Ladungsspalte an den Originaltabellen ist ein eigener Arbeitsschritt.
