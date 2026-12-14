# Welche Skala steckt in Heims Massentabelle?

14.12.2026 · Etappe 57 · [Prüfplan und nachträgliche Ergänzungen](../00_admin/BOOK_MASS_SCALE_PLAN.md) · [Grafik vergrößern](../07_outputs/figures/buchskala_25.svg)

**Der DESY-Wert der Gravitationskonstante γ erklärt den größten Teil
der Skalenabweichung aus [Etappe 56](CALIBRATION_1982_2026-12-14.md).**
Tauscht man in der Buchrechnung allein γ aus, treffen 22 von 25 Werten
auf Seite 372 die übliche Druckrundung. Bei einer doppelt so breiten
Toleranz liegen alle 25 darin. Der alleinige Wechsel zum DESY-Faktor für
die Umrechnung von kg in MeV trifft in beiden Prüfungen keine Zeile.

**Ein zweiter Unterschied bleibt.** Das neutrale e₀ und das η-Teilchen
verlangen bei üblicher Rundung verschiedene Skalen. Die Feldwerte auf
Seite 376 grenzen die Suche weiter ein. In ihrem gemeinsamen Beitrag
fehlen gegenüber der Tabelle rund 0,11 eV. Dieser Abstand hält auch
der breiteren Toleranz stand. Welche Eingaben oder Formelvarianten Heim
tatsächlich verwendet hat, ist damit weiterhin offen.

## Vier festgelegte Vergleiche

Wir vergleichen Heims gedruckte theoretische Massen mit einer Rechnung aus
seinen Formeln. Zonen und Quantenzahlen sind vorgegeben. Die 26 Komponenten
ergeben 25 separate Einträge, da für π⁺ und π⁻ dieselbe Zahl gedruckt ist.
Heim beschreibt auf S. 342 die empirische Bestimmung von F_S anhand von
17 Komponenten und auf S. 349 die Rolle der Elektronenmasse. Die Treffer
sagen daher etwas über die Rekonstruktion aus. Eine unabhängige Prüfung
an Messdaten steht aus.

| Feste Eingaben | Skala S in eV | Innerhalb ±½ Stelle | Innerhalb ±1 Stelle¹ |
|---|---:|---:|---:|
| Buch und Umrechnung mit gedruckter Ladung | 2321,856600657 | 0/25 | 0/25 |
| Nur γ aus GINIT | 2321,794605652 | **22/25** | **25/25** |
| Nur kg-MeV-Faktor U aus GINIT | 2321,855024023 | 0/25 | 0/25 |
| Ganzes Skalenprodukt aus GINIT | 2321,793970434 | 11/25 | 18/25 |

¹ Nachträgliche Empfindlichkeitsprüfung mit einer vollen letzten Einheit
in beide Richtungen. Alle vier Rechnungen behalten ihre festen
Zentralwerte. Diese Toleranz ist keine Aussage über das damalige
Runden oder Abschneiden. Die letzten drei Zeilen sind unsere Diagnosen.
Auch die letzte verwendet die dimensionslosen Buchfaktoren.

![Die drei Abweichungen für e₀, e⁻ und p und alle übrigen Druckintervalle](../07_outputs/figures/buchskala_25.svg)

Beim festen γ-Vergleich liegen e₀ um 0,09942 eV und e⁻ um 0,08726 eV
zu tief, bei jeweils ±0,05 eV Druckrundung. Beim Proton beträgt der
Abstand −55,58 eV bei ±50 eV. Lässt man h und |e| in ihren Druckgrenzen
variieren, überschneidet sich das mögliche Skalenintervall mit jeder der
25 Zeilen einzeln. Für die Gleichzeitigkeit müsste **dieselbe** senkrechte
Linie alle Balken schneiden.

## Warum eine andere Umrechnung allein nicht reicht

Wir schreiben Heims Gleichung (112) als E = S W. Der dimensionslose
Faktor W = K + F + H + Φ hängt vom Zustand ab. Die gemeinsame Skala
in MeV ist S = μ α₊ U mit U in MeV/kg. Bei festem h, c, s₀ und α₊
gilt nach (97) für jedes positive λ

```text
μ⁶ = π^(7/2) ℏ⁵ / (3 γ c³ s₀⁴)
S ∝ U γ^(−1/6)
(γ, U) → (λ⁶ γ, λ U) lässt alle 25 Energien unverändert.
```

Daraus folgt eine wichtige Grenze. Selbst beliebig viele solcher
Masseneinträge können γ und U nicht getrennt bestimmen. Man kann jedoch
konkrete historische Zahlen bei festgehaltenen übrigen Eingaben prüfen.

Das η-Teilchen bietet dafür die einfachste Rechnung. Mit P=Q=q=0
verschwindet Φ. Die Zonen (18,22,17,16) ergeben mit den festen
Verschiebungen (3,3,2,1) die Besetzung (21,25,19,17). Damit gilt exakt

```text
Wη = (21·22)² + 4·(1²+…+25²) + 2·19·20 + 4·17 = 236372
Sη = (548,8072 ± 0,00005) MeV / 236372
```

| Rückrechnung nur aus η | Erforderlich bei festem c | Literal in GINIT | Enthalten? |
|---|---:|---:|---|
| γ in 10⁻¹¹ m³ kg⁻¹ s⁻² bei U aus Buchladung | 6,67318386 bis 6,67322118 | 6,6732 | Ja |
| U in 10²⁹ MeV/kg bei Buch-γ | 5,60939774 bis 5,60939961 | 5,609545 | Nein |

Die Bereiche berücksichtigen die Rundung der jeweils verbleibenden
Buchkonstanten. Mit c aus ε₀ und μ₀ werden sie etwas breiter. Beide
Entscheidungen bleiben gleich. Bei freiem U wären andere Werte möglich.
Ob die historische Rechnung überhaupt so umrechnete, ist unbekannt.

## Eine kleine, exakt nachweisbare Lücke

Der Vergleich η gegen e₀ benötigt weder eine Annahme zu den Feldwerten
auf S. 376 noch eine kg-MeV-Umrechnung. Aus (111) folgt W₀ = 216 + Φ₀.
Für die beiden Kopplungen erlauben wir je eine halbe letzte Einheit der
gedruckten Kehrwerte. Mit den Bezeichnungen von [56](CALIBRATION_1982_2026-12-14.md)
ergibt die rationale Rechnung

```text
Φ₀ = 4 Aᵥ (3−α) √η₁₁ + 2 Bᵥ < 2,31526328
E₀ ≤ Sη,max W₀ < 548807250 eV · (216 + 2,31526328) / 236372
                 < 506883,215 eV
E₀ laut Tabelle ≥ 506883,250 eV
```

Der Abstand ist **größer als 0,035 eV**. Der Rechner begrenzt π durch
die alternierende Reihe der Machin-Formel und die Wurzeln durch
ganzzahlige Potenzvergleiche. Er setzt für 1−α₋/α₊ die äquivalente
Form T(1−η)/(T−η²) ein. Hier ist η die Hilfsgröße aus (97), T der
gemeinsame Zähler nach Division durch die Kubikwurzel von η wie in 56.
Alle Schranken bis zum Vergleich sind Brüche. Die behauptete Trennung
bei ±½ Stelle verschwindet bei der breiteren Toleranz.

Für alle k=2-Einträge allein bleibt bei mittleren Kopplungen ein
gemeinsamer Bereich von 2321,794619465 bis 2321,794729206 eV.
Proton und Ξ⁻ setzen die Grenzen. Bei k=1 verhindern bereits e₀ und η
den Schnitt. Diese Aussage zu Ξ⁻ setzt das gedruckte Zonentupel ein.
Sie lässt die offene Frage der Programmauswahl aus Etappe 48 unberührt.

## Was verraten die Feldwerte von Seite 376?

Nach dem ersten Vergleich haben wir den Anteil Φ gesondert geprüft.
Ordnet man wie in [53](NEUTRINO_TABLE_2026-10-18.md) die beiden
Feldenergien nach (111) zu, folgt für die drei neutralen Zeilen

| Kombination | Ganzzahliger Faktor | Bereich für S in eV |
|---|---:|---:|
| E(η) | 236372 | 2321,79424805 bis 2321,79467111 |
| E(e₀) − E(ν(e₀)) | 216 | 2321,79432639 bis 2321,79479398 |
| E(π⁰) − E(νπ) | 58128 | 2321,79342497 bis 2321,79514533 |

Die drei Intervalle überschneiden sich nach dem Abziehen der gedruckten
Feldwerte. Berechnet man die Feldwerte stattdessen mit der aus η
abgeleiteten Skala, ergibt sich folgendes Bild. Alle Werte sind in eV.

| Feldgröße | Druckmitte | Aus η und Buchformeln, gerundet | Überschneidung bei ±½ Stelle |
|---|---:|---:|---|
| νR | 2,003 | 2,003237 | Ja |
| νP | 2,03 | 2,003237 | Nein |
| νβ | 4,006 | 4,006474 bis 4,006475 | Ja |
| ν(e₀) | 5375,675 | 5375,564905 bis 5375,565939 | Nein |
| νμ | 11287,81 | 11287,577970 bis 11287,580140 | Nein |
| νπ nach (111) | 1441,793 | 1441,763620 bis 1441,763897 | Nein |
| νπ nach (118b) | 1441,793 | 722,885047 bis 722,885186 | Nein |

Die gesonderte Abweichung νP gegen νR bleibt sichtbar. Für den
gemeinsamen Teil der letzten drei Feldzustände schreiben wir mit S in eV

```text
C = 4 Aᵥ (3−α) √η₁₁                Eβ = 2 S Bᵥ
Eν(e₀) − Eβ = S C
Eνμ    − Eβ = S C · (1 + 2 ξ / (3 η²))
Eνπ    − Eβ = S C · 2 / (1 + 4 ξ)       nach (111)
```

Mit ν(e₀) und νβ als Eingaben trifft diese Relation für νμ den Bereich
11287,80816 bis 11287,81136 eV und für νπ den Bereich 1441,79224 bis
1441,79324 eV. Beide passen zur Rundung. Das in (118b) gedruckte
π-Glied mit halbem Vorfaktor bleibt getrennt.

Aus den drei Zeilen folgt als notwendiger Bereich für S C **5371,668
bis 5371,670 eV**. Mit S aus η und (111b) erhält man **5371,55843
bis 5371,55946 eV**. Selbst bei ±1 letzter Einheit verlangen ν(e₀)
und νβ mindestens 5371,667 eV, während die Obergrenze aus η unter
5371,560 eV liegt. Damit ist der nächste konkrete Quellenvergleich
der gemeinsame Faktor in (111b) einschließlich der tatsächlich
eingesetzten Kopplungen und α₋/α₊. Aus dieser Eingrenzung folgt keine
eindeutige Korrektur von Aᵥ oder β.

## Quellen, Modell und Nachrechnung

Grundlage ist B. Heim, *Elementarstrukturen der Materie*, Band II,
Ausgabe 1996, H004. SHA256 der geprüften Kopie und die visuelle Abschrift
stehen bei den [Eingaben](../04_reconstruction/alpha_audit/book_mass_inputs.json).
Die Seitenzählung wechselt im Anhang. Die Zahlen von S. 372 und 376
wurden am 14.12.2026 zusätzlich vergrößert kontrolliert.

| Druck / PDF | Rolle |
|---|---|
| Einführung 1 / 12 und 253 / 259 | Y-Faktoren auf eins, μ, α₊, α₋, s₀=1 m |
| 266–267 / 272–273, 275 / 281, 277–278 / 283–284 | η-Familie, ξ, (98b–e) |
| 287–291 / 293–297, 302 / 308 | q als Betrag, k=B+1, 1/α=137,03596147 und 1/β=1,00001363 |
| 342–344 / 348–350, 352–353 / 358–359 | F_S, (111–112), (118a/b) und Feldzuordnung wie in [52](NEUTRINO_BOOK_ALGEBRA_2026-10-18.md) |
| 371–372 / 376–377 und 376 / 381 | Konstanten, Grundmuster, Zonentupel und Energien in MeV, keV und eV |

Wie in 56 gelten ℏ=h/(2π), h=6,626173·10⁻³⁴ J s, γ=6,672131·10⁻¹¹ SI,
|e|=1,602188·10⁻¹⁹ C, U=c²/(10⁶ |e|), c=299792458 m/s nach M006 S. 15.
Der Zusatztest verwendet ε₀ und μ₀ wie in 56. Die beiden DESY-Literale
und das Produkt AMU·ALFP·FAKMEV stammen aus [H015 PDF 5](../04_reconstruction/alpha_audit/historical_constants_inputs.json),
vgl. [H017 Fotos 63 und 81](../03_notes/CALIBRATION_1982_SOURCES_2026-12-14.md).
Der Austausch einzelner Größen ist unsere Vergleichsrechnung. Die
historischen Programme wurden nicht ausgeführt.

Mit xⱼ=nⱼ+Qⱼ und Qⱼ=(3,3,2,1) bzw. (24,31,34,15) lässt sich (112a)
unabhängig von der getrennten Auswertung von K, F und H prüfen.

```text
K+F+H = α₁ x₁²(1+x₁)² + (2α₂/3) x₂(2x₂²+3x₂+1) + 2α₃ x₃(1+x₃) + 4x₄
```

Der Rechner prüft beide Darstellungen für jede Zeile. Die numerischen
Hüllen für W trennen das positive Produkt Aᵥ Fq vom vorzeichenbehafteten
Faktor F₁ Fκ/F₂. Die angezeigten 16 signifikanten Stellen stimmen bei
60 und 90 Dezimalstellen überein. Die neutralen Differenzen und die
Feldvergleiche verwenden zusätzlich exakte Bruchrechnung. Abhängigkeiten
gemeinsamer Eingaben können die äußeren Hüllen verbreitern. Die
Rundungsbereiche sind keine statistischen Konfidenzintervalle.

[Rechner](../scripts/audit_book_mass_scale.py) ·
[Ergebnisse je Zeile](../05_analysis/book_mass_scale_results.json) ·
[Tests](../tests/test_book_mass_scale.py) ·
[Grafikskript](../scripts/plot_book_mass_scale.py)

```powershell
py -3.13 -B scripts/audit_book_mass_scale.py --check
py -3.13 -B scripts/plot_book_mass_scale.py --check
py -3.13 -B -m unittest discover -s tests
py -3.13 -B scripts/validate_finding_register.py
```
