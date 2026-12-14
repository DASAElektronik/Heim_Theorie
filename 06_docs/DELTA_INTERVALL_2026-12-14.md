# Welche Rechnung passt zu den zwölf Δ-Zeilen?

**Die zwei größten Abweichungen haben eine überprüfbare Entsprechung
in den Quellen.** Bei N=134 und 137 stehen in beiden Typoskripten die
Nachkommastellen in der jeweils anderen Zeile als in der Ausgabe von 2003.
Der Python-Port folgt seiner Vorlage. Mit den Typoskriptwerten liegen
elf der zwölf Δ-Massen in unserer Rückrechnung weniger als 5 keV daneben.

Das Ergebnis gilt für eine **aus denselben Tabellen entwickelte Hypothese**.
Die Steigung b ist rückgerechnet. Mit dem b der gelesenen Formel trifft
die Hypothese keine der zwölf Zeilen. Nur fünf Besetzungen erfüllen alle
vier Zonengrenzen. Die gedruckte Grenzordnung bleibt unvereinbar.

[Interaktive Δ-Reihe](../07_outputs/Resonanzvergleich.html#delta) ·
[Quellen mit Seiten und beiden Fassungen](../03_notes/ORDER_LIMIT_SOURCES_2026-12-14.md) ·
[Vorwärtsrechnung der Etappe 72](RESONANCE_SELECTION_2026-12-14.md)

14.12.2026 · Etappen 73–75 · [Plan 73](../00_admin/ORDER_LIMIT_PLAN.md) ·
[Plan 74](../00_admin/SLOPE_INTERVAL_PLAN.md) ·
[Nachträgliche Hypothese 75](../00_admin/ETA_PRODUCT_PLAN.md)

## 73 · Grenzordnung aus den Grundzuständen

Der Anhang von [J0033, Druck 57](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=60)
nennt für jeden Grundzustand eine obere Anregungsordnung. Diese Spalte
erlaubt eine Kontrolle ohne Resonanzmassen und ohne Bandbreiten. Wir
zählen die übereinstimmenden K⁰-Grenzen einmal und prüfen 21 Werte.

Es seien u, v, w, d die um ihre jeweiligen Grundindizes verschobenen
Besetzungen und E=μα₊ in MeV. Die Verkettung von (9a–d) liefert
am jeweiligen oberen Rand nacheinander

$$
2EN_1u^3=(P+1)M_0,\quad
N_2v(v+1)(2v+1)=4N_1u^3,\quad
N_3w(w+1)=6N_2v^2,\quad d=N_3w/2.
$$

Wir rechnen die reellen Grenzen durch und runden in einer zweiten
Probe jeden Schritt ab. Mit β=(2k−1)/(3Qσ) folgt aus (15a) bei z=0

$$
Z=N_1u^3+\tfrac32 N_2v^2+\tfrac12 N_3w+\exp(-\beta d),
\qquad D=Z/W_0-1,\qquad
bL^2+(a+b-D)L-D=0.
$$

Für b>0 und D>0 ist genau eine Wurzel positiv. Ein Sonderfall ist
Ξ⁰ mit der Portformel. Dort ist b negativ und D≥a≥0. Für kein L≥0
erreicht aL/(L+1)+bL den geforderten Wert. Diese Zeile zählt als Fehlschlag.

| Anregung, überall mit dem gedruckten α | Abrunden am Ende | Nächste ganze Zahl | Reell innerhalb 1 % |
|---|---:|---:|---:|
| Portformel | 1/21 | 0/21 | 6/21 |
| Nur der korrigierte Faktor in (14a) | 2/21 | 0/21 | 11/21 |
| Alle Lesarten aus Etappe 72 | 2/21 | 0/21 | 16/21 |

Die Spalte mit 1 % ist eine nachträgliche Beschreibung der Nähe.
Die vorab festgelegten ganzzahligen Kriterien stehen links davon.
Mit Abrundung nach jeder Zone gibt es in keiner Variante einen exakten
Treffer. Bei reellen Grenzen und der vollständigen Lesart passen nach
Abrunden Ω⁻ (2062,9666) und Ξ⁰ (2382,8081). Bei Σ⁰ sinkt die
Differenz zur Druckzahl von −1094,9806 auf +1,1993.

Der größte Widerspruch betrifft o⁺⁺, hier als Δ⁺⁺ geführt. Mit
a=0,1116207180 und b=0,0177496044 folgt **3311,8106**, gedruckt
ist **35510**. Setzen wir diese ganze Zahl direkt in (15a) ein,
wäre b=0,0016554012 erforderlich. Das b der Formel ist um den Faktor
10,72 größer. Der Wechsel zu den Nᵢ des Ports ergibt 3311,7935.
Diese Änderung reicht zur Erklärung nicht aus.

## 74 · Welche Steigungen können die Resonanzen erzeugen?

Wir kehren die Frage um. Bei festem a und N>0 gibt jeder erreichbare
Wert T der Zonenzerlegung eine Steigung vor.

$$
T=W_0(1+aN/(N+1)+bN),\qquad
b=(T/W_0-1)/N-a/(N+1).
$$

Für jede der 181 Zeilen gelten |ΔM|≤0,1 MeV und |ΔK_B|≤0,5.
Die Familien und Ladungen folgen der [Quellenprüfung](../03_notes/RESONANCE_SELECTION_SOURCES_2026-12-14.md).
Zusätzlich ordnen wir alle zehn Mesonen mit P=0 der η-Familie zu,
auch die drei ohne festgelegte Grundmasse im früheren Profil.
Wir verwenden die gedruckten W₀, Nᵢ und die Massenskala aus H013.
Die Variante hat damit andere Voraussetzungen als die Vorwärtsrechnung
mit 17 Treffern aus Etappe 72. Die theoretischen Zielmassen folgen
zunächst dem Port und für die Δ-Reihe damit der Ausgabe von 2003.

### Vollständigkeit innerhalb der Annahmen

- Wir durchlaufen u=0 bis 47. Für jede Zeile prüft das Programm, dass
  schon der erste Massenterm bei u=48 samt konstanter Verschiebung das
  obere Ende des Fensters übersteigt. Die weiteren Terme sind nichtnegativ.
- Bei festem u begrenzt der Abstand bis zum nächsten Kubus das v.
  Für w gilt außerdem der Abstand bis zum nächsten Quadrat. Mit
  K_B=N₃w/2−d bleiben je Tripel höchstens zwei ganze d≥0.
- Für S=N₁u³+3N₂v²/2+N₃w/2 liegt der Rest T−S im Intervall
  (exp(−β(d+1)), exp(−βd)]. Er muss strikt kleiner als der verbleibende
  Platz bis zum nächsten Schritt jeder früheren Zone sein. Eine solche
  Kürzung öffnet das obere Ende. Die untere Grenze bleibt offen.
- Damit ergibt jede passende Besetzung ein b-Intervall. Wir schneiden
  die Vereinigungen aller Intervalle je Zeile. Negative K_B bleiben in
  der Suche. Die strengeren Bedingungen (9a–d) für Resonanzen prüfen
  wir am gemeinsamen Δ-Punkt separat.
- Die reelle Grenze aus (15a) soll zwischen der Druckzahl L und L+1
  liegen, mit eingeschlossener Untergrenze. Das zugehörige b-Intervall
  läuft daher von b(Z,L+1) offen bis b(Z,L) geschlossen.

| Kriterium bei unverändertem a | Zeilen |
|---|---:|
| Mindestens ein erlaubtes Intervall | 150/181 |
| Mindestens ein Intervall schneidet die jeweilige Grenzordnung | 22/181 |
| Das b aus der gelesenen Formel liegt in einem Intervall | 20/181 |

Diese Mengen überschneiden sich. Bei η, K⁰, π⁰ und π± gibt es
innerhalb jeder Familie ein gemeinsames b für alle ihre Zeilen.
In keiner der 14 Familien passt eine Steigung zugleich zu allen
Zeilen **und** zur Grenzordnung. Für die ganzzahlig gedruckten
Σ-Massen erweitert eine zweite Probe das Fenster auf ±0,5 MeV.
Dann haben alle 63 Zeilen einzeln ein Intervall. Bei festem a
erreicht keines die zugehörige Grenzordnung.

Beim Zusatz zu (14b₁) ergibt die Umkehr des Vorzeichens für K⁺
eine Grenze von 3258,8267 bei gedruckten 3258. Nur eine von vier
K⁺-Zeilen passt damit. Für μ ergibt Weglassen 2344,7318 und Umkehr
2162,0034 bei gedruckten 2340. Diese Gegenprobe liefert keine
einheitliche Regel für den Zusatz.

## 75 · Was die Δ-Reihe über a und b verrät

Erlaubt man auch a zu variieren, verschieben sich die Enden jedes
b-Intervalls linear um −Δa/(N+1). Bereits Zeilenpaare mit nur einer
Besetzung deuten auf a≈0,179084 hin. Für Δ hat (14a) die Gestalt

$$
a=\frac{9/4+\pi/4-3X}{\eta_{22}^{5/2}}.
$$

Die Rückrechnung ergibt X nahe 0,9729163. In (14a) steht
η₁₁≈0,9875640. Das **eigene** Einsetzen von η₁₁η₁₂≈0,9729162056
aus der benachbarten Gleichung (14b) ergibt a≈0,1790838516048736.
Der numerische Hinweis ist nach Sichtung der Daten entstanden.
Es gibt dafür bislang keinen Programmbeleg.

### Alle Kombinationen und die Gegenprobe mit (15a)

Für jede Kombination der Besetzungen muss jede untere Schranke für b
unter jeder oberen liegen. Paarweise verglichen ergeben sich lineare
Ungleichungen für a. Die Ausgabe von 2003 liefert 84 Kombinationen.
Bei N=134 kommt in den Typoskripten eine zweite zulässige Besetzung
hinzu. Das ergibt 168 Kombinationen. **In beiden Fassungen bleibt
jeweils eine Kombination** und derselbe Bereich. Seine Projektionen
auf die Achsen sind gerundet

- 0,179083475339 < a < 0,179084029406
- 0,001653217898 < b < 0,001653220619.

Die Werte sind gekoppelt. Beliebige Paare aus den beiden Intervallen
müssen daher nicht passen. Unter Einbezug von (15a) bleibt selbst
bei freiem a keine Kombination.

Setzt man a aus der Produkthypothese fest, begrenzt N=572 die
Steigung von unten und N=125 von oben. Mit 50 Dezimalstellen
Arbeitsgenauigkeit bestätigt eine gesonderte Rechnung die
Intervallenden und alle zwölf Besetzungen. Die angegebenen Stellen
beschreiben die Rechnung bei festen Druckwerten.

| Bedingung | b von, offen | b bis, geschlossen |
|---|---:|---:|
| Alle zwölf Resonanzen | 0,001653218208492177 | 0,001653219309313661 |
| Gedruckte Grenzordnung 35510 | 0,001653454874531554 | 0,001653501437612842 |

Am Mittelpunkt des ersten Intervalls folgt L=35516,071743.
Die Differenz von sechs Ordnungen bleibt bestehen. Das ursprüngliche
b aus (14b) beträgt weiterhin 0,0177496044. Seine Herkunft und der
große Abstand zur benötigten Steigung sind die zentrale offene Frage.

### Direkte Zerlegung am Mittelpunkt

Die folgende Tabelle zeigt die Rechnung ab W(N) ohne weitere Wahl
der Zonen. Die Abweichungen sind Rechnung minus theoretischer Wert
der Typoskripte. Ein Strich bedeutet, dass alle Schranken erfüllt sind.

| N | (u,v,w,d) | ΔM in keV | ΔK_B | Verletzte Schranken |
|---:|---|---:|---:|---|
| 44 | 28,36,15,5 | −2,21 | −0,086 | — |
| 48 | 28,37,52,11 | −2,28 | +0,170 | — |
| 71 | 29,6,10,11 | −2,26 | −0,390 | 9c, 9d |
| 124 | 29,37,33,34 | −2,57 | +0,011 | — |
| 125 | 29,37,61,9 | −2,53 | −0,282 | 9c |
| 129 | 29,39,5,32 | −2,63 | +0,305 | 9b, 9d |
| 134 | 29,40,58,3 | −2,60 | −0,465 | 9b |
| 137 | 29,41,53,18 | −2,68 | +0,230 | 9b |
| 211 | 30,38,55,25 | −2,95 | +0,352 | — |
| 302 | 31,39,19,8 | +16,68 | +0,158 | — |
| 419 | 32,45,70,11 | −3,85 | +0,267 | 9b, 9c |
| 572 | 34,25,50,19 | −4,38 | +0,048 | 9c |

In der Ausgabe von 2003 lauten die Abweichungen bei N=134 und 137
+85,00 und −90,28 keV. Der [Vergleich der vier Quellen](../03_notes/ORDER_LIMIT_SOURCES_2026-12-14.md)
belegt den Tausch der Nachkommastellen. Beide Zeilen verletzen in
beiden Fassungen (9b). Auch ohne diese zwei Zeilen bleibt der Schnitt
der übrigen zehn unverändert.

Lassen wir jeweils eine Zeile aus, trifft die Mitte des restlichen
Intervalls diese Zeile in zwölf von zwölf Fällen. In zehn Fällen
passt das ganze restliche Intervall. Diese Probe misst die Stabilität
bei festem a. Die ursprüngliche Wahl von a nutzt bereits dieselben
Daten. Ein unabhängiger physikalischer Vorhersagetest steht aus.

Bei Σ trifft die Produktänderung mit dem unveränderten b keine
der 63 Zeilen, bei ±0,5 MeV genau eine. Auch dann gibt es für
keine der drei Ladungsgruppen einen gemeinsamen Schnitt. Als
nächster Beleg wäre eine historische Ausgabe mit a, b, W₀ und
den vier Besetzungen für o⁺⁺ besonders wertvoll.

## Nachtrag zu Etappe 76

Die [englische Rechennotiz](DELTA_COEFFICIENTS_2026-12-14.md)
belegt das Produkt in D120 der späteren Excel-Fassung 0.4.
Die ursprüngliche Implementierung der Tabellen bleibt ungeklärt.
Die zusätzliche Probe mit b+C geteilt durch zehn trifft zwei Zeilen.

## Reproduktion

[Prüfbefehle](../scripts/README.md) · [Eingabe](../04_reconstruction/alpha_audit/order_limit_inputs.json) ·
[Tests einschließlich Dezimalrechnung](../tests/test_order_limits.py)

| Etappe | Programm | Ergebnis |
|---|---|---|
| 73 | [Grenzordnung](../scripts/audit_order_limit.py) | [21 Grundzustände](../05_analysis/order_limit_results.json) |
| 74 | [Rückrechnung](../scripts/audit_slope_intervals.py) | [Intervalle und Zusatzterm](../05_analysis/slope_intervals.json) |
| 75 | [Produkt und Elimination](../scripts/audit_eta_product.py) | [Beide Fassungen und Einzelproben](../05_analysis/eta_product_results.json) |
