# Gegenproben zu Wessels Massenrechnungen

14.12.2026 · Vor der eigenen Auswertung · [S012 bei Michael Wessel](https://github.com/lambdamikel/heim-mass-formula-reconsidered/tree/887848bf39902f4c40bf82693da422f9faa2e479)

Wir kennen Wessels Ergebnisse und haben seinen Code gelesen. Der Plan
hält die eigenen Kontrollen vor ihrer Berechnung fest. Alle Tests sind
retrospektiv. Eine externe Präregistrierung oder eine unabhängige
Teilchenstichprobe liegt uns hier nicht vor.

1. Grundzustände aus dem Port nachrechnen. Die Skala von 1989 und die
   Ladungskorrektur getrennt variieren. Gegen Tabelle II aus H013
   vergleichen, Abweichungen in eV einschließlich aller Ausreißer.
2. Beide veröffentlichten Gruppen mit 12 und 10 Zielen und die 50
   Zufallsziele aus `post_1989_test.py` nachrechnen. Reihenfolge,
   Rundung und Grenzen gegen das Protokoll prüfen. Schwellen kumulativ
   bei 1, 3 und 10 Prozent. Keine gemeinsame Erfolgsquote bilden.
3. Dichteprüfung aus `lattice_density_check.py` mit allen sieben
   Fenstern wiederholen. Getrennt ermitteln, ob das vorgesehene Tupel
   enthalten ist, ob es selbst trifft und wie viele andere Tupel
   treffen. Danach gegen die gedruckten Werte mit vollständigem
   Grundterm prüfen. Ausgelassene Zeilen kenntlich machen.
4. Eigene Kontrolle je Gruppe. Massen unter den vorhandenen
   (|q|, P, Q) gleichverteilt vertauschen. Alle Permutationen einschließlich
   Identität und Bindungen zählen. Primäre Größe ist der Anteil mit
   mindestens so vielen Treffern bei 1 Prozent wie die Originalzuordnung.
   3 und 10 Prozent sind Zusatzdiagnosen. Die Austauschbarkeit ist eine
   Modellannahme. Verwandte Teilchen sind keine unabhängigen Versuche.
5. Als Sensitivität die tatsächlich übergebene und die deklarierte
   zweite Obergrenze vergleichen. Dann die erste Zone bis zur Abdeckung
   des Zufallsbereichs von 200 GeV erweitern. Zusätzlich die lokalen
   Bedingungen aus (9) und ein mögliches Restintervall fordern. Keine
   dieser Varianten als nachträglich gewählten Sieger präsentieren.

Grenzen, die einen Treffer von vornherein ausschließen, und
Sektoren ohne Lösung separat erfassen. Eine Suche mit vorgelegter
Masse kann den Auswahlmechanismus prüfen, keine neue Masse vorhersagen.
Für den übrigen Vergleich die zugehörigen Primärbelege, bereits
erreichten Teilresultate und offenen Lücken einzeln ausweisen.

## Nachtrag nach den ersten Rechnungen

Nach der Reproduktion der beiden Suchen und der Skalenanpassung
untersuchen wir zusätzlich zwei Fragen. Beide Proben sind explorativ.

- Überschneiden sich bei gleicher Wahl der Energieterme die Intervalle
  der 17 Grundmassen ohne Δ (±2 eV) und der elf Δ-Resonanzen aus
  Etappe 77 (±50 eV)? Die Resonanzbesetzungen bleiben fest. Die
  Rechnungen mit den Koeffizienten von S012 und mit den Druckwerten
  von H013 werden getrennt.
- Welche Ziele erreichen wir bei N = 1 bis 25 aus genau den 21
  vorliegenden Grundzuständen, festem (|q|, P, Q), ohne weitere
  Sektorwahl? Wir vergleichen (14) aus dem Port und unsere Lesart
  sowie die Wirkung von (9). Fehlende Zuordnungen bleiben sichtbar.
  Die Einschränkung auf 21 Grundzustände ist unsere Wahl.

Die zusätzlichen Kontrollmassen sind log-gleichverteilt von 100 bis
200000 MeV bei unveränderten Labels. Für die Wahrscheinlichkeit
eines Treffers verwenden wir die Vereinigung der Massenintervalle.

## Λ · Weitere Besetzungen nach dem Vergleich der zwölf festen Tupel

Nach der Intervallprobe zu FIND-111 bleiben die schon in der
Baryonensuche ausgewiesenen Fenster von weniger als 2 MeV und
höchstens 0,5 in K_B fest. Wir prüfen alle Alternativen bei
Q=1, κ=q=P=z=0, k=2, W₀ und Skala des Ports. Der Formelwert a=0
bleibt fest. Zunächst gilt das berechnete b, dann lassen wir
jedes b zu. Verglichen werden die zwölf markierten und alle 16
Λ-Zeilen, jeweils mit und ohne (9). Das ist eine nachträgliche
Kontrolle der Zustandswahl.
