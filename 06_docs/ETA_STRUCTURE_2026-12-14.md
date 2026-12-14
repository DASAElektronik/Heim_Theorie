# η(21) und η(62) · Wo die Zonen keine Lösung zulassen

Etappe 60 vom 14. Dezember 2026 · FIND-067 und FIND-068 ·
[Prüfplan](../00_admin/ETA_STRUCTURE_PLAN.md) ·
[Interaktive Darstellung](../07_outputs/Heims_Theorie.html#structure) ·
[Rechenwerte](../05_analysis/eta_structure_results.json)

**Bei 14 von 34 verschiedenen gedruckten η-Ordnungen kann keine
ganzzahlige Zonenbesetzung die hier geprüften Strukturbedingungen und
Gleichung (108) zugleich erfüllen.** Das gilt auch bei großzügigeren
Grenzen für die vierte Zone. Bei η(62) genügt sogar die gedruckte
Energie zusammen mit dem Grundzustand, um einen Widerspruch zu zeigen.

Der Befund setzt Heims neutralen Zweig mit unverändertem Spin und
unveränderter Ladung voraus. Er betrifft die Vereinbarkeit gedruckter
Gleichungen. Die historische Rechenpraxis und die physikalische
Zuordnung sind eigene Fragen.

![Die beiden getrennten Lücken bei η(62)](../07_outputs/figures/eta_62_grenzen.png)

## 1. η(21) trifft die Druckrundung und verfehlt die Struktur

Im Hauptprofil aus [Etappe 59](ETA_RESONANCE_2026-12-14.md) ist
W₁(21) zwischen 17271,287708593 und 17271,287708594 eingeschlossen.
Die schrittweise Auswahl liefert x = (25,40,46,3). Mit der an η(0)
kalibrierten Skala ergibt sich 1196,643577290 MeV. Auf drei
Nachkommastellen gedruckt sind das die 1196,644 MeV auf S. 373.

Für die erste Zone beträgt der letzte Zuwachs 25³ = 15625. Die
zweite Zone beansprucht 1² + … + 40² = 22140. Ihre Bandbreite
β₂ ist daher −6515. Schon diese Rechnung wirft eine Frage auf.
Könnte eine andere Aufteilung bei gleichem W₁ das Problem lösen?

### Zwei Fälle reichen für den Ausschluss

Schreibe x = (a,b,c,d) für die vier verschobenen Besetzungen.
Alle sind nichtnegative ganze Zahlen. Jeder Zustand mit den in (107)
und (107a) verlangten positiven Bandbreiten erfüllt auch die folgenden
schwächeren Bedingungen.

~~~text
G₂(b) = b(b+1)(2b+1)/6 ≤ a³
G₃(c) = c(c+1)/2       ≤ b²
G₄(d) = d              ≤ c
W₁    = a³ + b² + c + exp(−d/3)
~~~

- **a ≤ 25.** Dann ist b höchstens 35, denn G₂(35) = 14910
  und G₂(36) = 16206. Somit ist c höchstens 49, da G₃(49) = 1225
  und G₃(50) = 1275. Der Exponentialterm beträgt höchstens 1.
  Insgesamt ist W₁ ≤ 15625 + 1225 + 49 + 1 = **16900**.
- **a ≥ 26.** Alle Beiträge sind nichtnegativ. Schon a³ beträgt
  mindestens **17576**.

Der Zielwert liegt im offenen Zwischenraum. Dieser Beweis erlaubt
die Bandbreite null und ignoriert zusätzliche Beschränkungen. Er
verwendet keine Rundungsvorschrift für die vierte Zone. Selbst eine
Änderung von W₁ um 300 in beliebiger Richtung würde hier nicht reichen.

Die Energiesumme m = 128849 allein wäre mit den Bandbreiten vereinbar.
Die vollständige Zählung ergibt eine Möglichkeit, unter zusätzlicher
Forderung des W₁-Bereichs keine. Der Rechner übernimmt keine andere
Besetzung als Lösung.

## 2. η(62) scheitert bereits an der Energiesumme

Dieser Eintrag fiel bei der vorab festgelegten Zählung aller m auf.
Die folgende kurze Herleitung und der Vergleich bei ganzer letzter
Stelle sind nachträgliche Kontrollen.

Heim druckt 548,8072 MeV bei η(0) und 1518,788 MeV bei η(62).
Mit m₀ = 59093 aus dem gedruckten Grundzustand und Φ = 0 muss
m = m₀ E(62) / E(0) ganzzahlig sein. Nimmt man beide Druckintervalle
jeweils einschließlich ihrer Ränder, bleibt allein **m = 163536**.
Diese Zahl ergibt auch die direkte Auswahl (27,39,14,7), deren
β₂ = −857 ist.

Hier genügt die Struktur zusammen mit (98e) und (112). Es gilt
m = G₁(a) + G₂(b) + G₃(c) + d mit G₁(a) = [a(a+1)/2]².

- Bei **a ≤ 27** ist G₂(b) ≤ 19683. Aus G₂(38) = 19019 und
  G₂(39) = 20540 folgt b ≤ 38. Wegen G₃(53) = 1431 und
  G₃(54) = 1485 ist c ≤ 53. Selbst mit d = c ergibt sich
  m ≤ 142884 + 19019 + 1431 + 53 = **163387**.
- Bei **a ≥ 28** gilt bereits G₁(a) ≥ **164836**.

Die ausgeschlossenen ganzen Zahlen reichen also von 163388 bis
164835. Die beiden Werte 163387 und 164836 sind unter den gelockerten
Bedingungen erreichbar. Die [neue Gegenprobe](PRUEFUNG_16_BIS_80_2026-12-14.md)
zählt die möglichen Beiträge bis zu diesen Rändern durch.
Die notwendige 163536 liegt in dieser verbotenen Lücke. Die folgende
Tabelle gibt abgerundete Untergrenzen für den Abstand der Energien an.
Für jede Seite wird das günstigste Ende des erlaubten Grundmassenbereichs
verwendet. Alle Einheiten beziehen sich auf die letzte Ziffer des
jeweiligen Druckwerts.

| Druckbreite je Richtung | Abstand nach unten in MeV | Abstand nach oben in MeV |
|---|---:|---:|
| Halbe Einheit | 1,383236 | 12,072606 |
| Ganze Einheit | 1,382598 | 12,071967 |

Beispielsweise beträgt der erste Abstand mindestens
1518,7875 − 548,80725 × 163387 / 59093 MeV. Die Skala kürzt sich
im Verhältnis heraus. Die Argumentation benötigt weder die Wahl von
α und β in (105) noch die Anregungsfunktion aus (108–110). Eine
Änderung des neutralen Zweigs oder der Strukturregeln würde eine
neue Prüfung verlangen.

## 3. Was die Rechnung für alle η-Zeilen ergibt

Die Grundlage bilden [35 Einträge](../04_reconstruction/alpha_audit/neutral_resonances.json)
auf S. 373. N = 6 kommt zweimal vor. Alle acht Sternchen bleiben im Test.
Die Zählung unten verwendet **34 verschiedene Ordnungen**. Die
Grundmasse ist eine gesonderte Eingabe. W₁ ist dimensionslos.

| N | W₁ im Hauptprofil, gerundet | Untere Lückengrenze | Obere Lückengrenze |
|---:|---:|---:|---:|
| 21 | 17271,288 | 16900 | 17576 |
| 57 | 20762,359 | 20752 | 20772 |
| 62 | 21218,086 | 21181 | 21952 |
| 70 | 21942,530 | 21181 | 21952 |
| 71 | 22032,755 | 22027 | 22033 |
| 108 | 25341,080 | 25331 | 25350 |
| 235 | 36561,650 | 36547 | 36562 |
| 266 | 39291,880 | 38212 | 39304 |
| 285 | 40964,605 | 40961 | 40985 |
| 287 | 41140,657 | 41127 | 41153 |
| 813 | 87391,896 | 87365 | 87393 |
| 814 | 87479,793 | 87459 | 87488 |
| 838 | 89589,290 | 89116 | 91125 |
| 845 | 90204,556 | 89116 | 91125 |

Alle drei Kopplungsprofile aus Etappe 59 schließen dieselben 14
Ordnungen aus. Der Ausschluss über W₁ ist unabhängig davon, ob die
Energie einen passenden ganzzahligen Index hat. Für η(813)* gab es
bereits bei halber Stelle keinen solchen Index. Für η(62) existiert
er, lässt sich jedoch unter den Strukturbedingungen nicht bilden.

Für die anderen 20 Ordnungen gelingt der Ausschluss über W₁ auf diese
Weise nicht. Bei den Lösungen von (105) scheitert η(317) zusätzlich
an der gemeinsamen Forderung nach W₁ und gedrucktem m. Die übrigen
19 sind dadurch nicht als Lösungen bewiesen. Gleiches gilt für die 20
im Hauptprofil. Insbesondere bleibt offen, wie die fünf Fälle mit
Bandbreite null zu behandeln sind.

### Rechenverfahren und unabhängige Kontrolle

Für jedes a bis zum ersten a³ oberhalb des eingeschlossenen W₁ und
jedes b mit G₂(b) ≤ a³ wird das größte c mit G₃(c) ≤ b² ermittelt.
Ersetzt man exp(−d/3) unabhängig von d durch das ganze Intervall
[0,1], erhält man für dieses Paar lückenlos den Bereich von a³+b²
bis a³+b²+c_max+1. Die Vereinigung enthält sämtliche gesuchten
Lösungen. Die offenen Lücken sind daher sichere Ausschlussbereiche.

Beim getrennten Test für m genügt G₁(a) ≤ m. Für jedes a,b mit
Rest r = m − G₁(a) − G₂(b) ≥ 0 bestimmt G₃(c) ≤ r < G₃(c+1)
genau ein c. Denn mit 0 ≤ d ≤ c deckt jedes c das Intervall
G₃(c) bis G₃(c)+c ab. Es bleiben d = r − G₃(c), die Prüfung der
Bandbreiten und gegebenenfalls der W₁-Schranke.

Die [Tests](../tests/test_eta_structure.py) bilden zum Vergleich
die Potenzsummen direkt und zählen auch c und d ausdrücklich auf.
Die Obergrenze a = 45 genügt, weil 46³ und G₁(46) die größten
geprüften Zielwerte übersteigen. Für die Konstanten verwendet der
[Rechner](../scripts/audit_eta_structure.py) die nach außen gerundeten
rationalen Intervalle aus dem [Existenztest](../scripts/audit_coupled_existence.py).
Die Eingabewerte der Kopplungsprofile bleiben fest. Die Hüllen
beschreiben Rechengenauigkeit, keine experimentellen Unsicherheiten.

## 4. Historische Verfahren und Reichweite

**Nachtrag vom 14. Dezember.** [Etappe 82](K0_TRANSFER_2026-12-14.md)
prüft die 16 vollständigen Zeilen auf PDF 38 von H015. Die neutrale
Rechnung liefert für N = 25 bis 40 die dort gedruckten Besetzungen
und Massen. N = 21 ist in diesem Ausschnitt nicht enthalten.

[Quellen und Stellenvergleich](../03_notes/ETA_STRUCTURE_SOURCES_2026-12-14.md).
Im untersuchten FORTRAN-Listing sowie in den Pascal- und C-Fassungen
führt der gewöhnliche Zweig von der Auswahl zur Massenrechnung ohne
erkennbaren Test von β₂. Der Sonderzweig für W₄ > 1 wird bei η(21)
in keiner der beiden rekonstruierten Archivfassungen erreicht.

| Fassung für η(21) | W₁ gerundet | x unter der jeweiligen Annahme | β₂ |
|---|---:|---|---:|
| Buch, inverse Druckkopplungen | 17271,287709 | 25, 40, 46, 3 | −6515 |
| H015, IQINT als Abschneiden angenommen | 17271,369624 | 25, 40, 46, 2 | −6515 |
| H010, Pascal und C in reeller Arithmetik | 17271,369910 | 25, 40, 46, 2 | −6515 |

Die Zeilen H015 und H010 sind eigene Rechnungen unter der Voraussetzung,
dass der jeweilige η-Zweig mit N = 21 aufgerufen wird. Die erhaltenen
Ausdrucke belegen hier keinen historischen neutralen η(21)-Lauf. Ein
ähnlicher Programmablauf kann erklären, wie ein Wert trotz negativer
Bandbreite ausgegeben werden kann. Die konkrete Entstehung der
Buchtabelle bleibt offen.

**Nächste Quellenfrage.** Ist bei η(62) eine von (107a) abweichende
Strukturregel oder ein anderer Ladungs- bzw. Spinansatz in einem
datierten Rechenblatt dokumentiert? Nur eine Änderung von (110) oder
der letzten Nachkommastelle würde den zweiten Widerspruch nicht lösen.
Als unabhängiger Vergleich bietet sich die neutrale π-Reihe mit ihrem
eigenen Feldterm an.
