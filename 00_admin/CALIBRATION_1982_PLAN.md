# Prüfplan für die Kalibrierung und die beiden Formelblätter

14.12.2026 · Etappe 56 · Ausgang 5b8fd12 mit lokaler Projektpflege vom 20.10.

Ziel ist, die Eingaben des Buchanhangs von denen der DESY-Rechnung zu trennen.
Die Originalarbeitstabelle der 17 Komponenten und der Zustand des SE-90D
bleiben eigenständige Suchziele. Keine Extraktion aus späteren Zieldaten.

## Quellen vor der Rechnung

- In H017 gezielt die Jobs und die Konstantenblöcke vergleichen. Datumsfelder
  als Jahr und laufenden Tag lesen, Kennzeichen, Startzeiten, Quelltext und
  gedruckten Programmtitel trennen. Kein Job gilt allein durch die Ablagefolge
  als einem bestimmten Ausdruck zugeordnet.
- Die Archivsuche nach der Koeffizientenmatrix hat J0023 und J0043 ergeben.
  Beide tragen auf Blatt 7 den 25.2.1982 und nennen DESY im Verteiler.
  Blatt 2 unterscheidet sich bei A_k und beiden inversen Kopplungen.
  Blatt 3 enthält eine ausgeschriebene Massenformel. Die Zuordnung von
  Gleichung und Zahlen zu H011/H015 bzw. H004 ist vor einer Datierung zu prüfen.
  J0031 und der Nachlassbericht von Klein liefern Kontext und Suchhinweise.
- Alle verglichenen Druckwerte sind bei Planung bekannt. Der neue Beleg einer
  Fassungsänderung erlaubt nach RESEARCH_BRANCHES.md den folgenden begrenzten
  Vergleich. Er liefert keine ungerundeten Messwerte.

## Vorab festgelegte Rechnung

1. Beide A_k-Lesarten von Blatt 2 mit derselben dort angegebenen eta-Familie
   und mathematischem pi vorwärts auswerten. Kehrwerte beider positiver
   Lösungen und die notwendige Summenidentität mit Druckrundung prüfen.
   Die Druckwerte als Eingaben von berechneten Lösungen trennen.
2. H004 als eigenes Druckprofil verwenden. (97), (98), (98b/c), (105),
   (111), (112) und Anhang 371–372. Alle Y=1 laut Einführung, xi=(1+sqrt(5))/2,
   alpha und beta aus den beiden gedruckten Kehrwerten auf 302. Für e− und
   e0 sind k=P=Q=1, kappa=0 und n=(0,0,0,0) vorgegeben, q=1 bzw. 0.
   Keine neue Zustandsauswahl. D_e und D_0 aus den Formeln bilden,
   beide mit demselben Maßstab. Prüfe D_0/D_e gegen die Druckintervalle
   0,5068833 und 0,5110034 MeV. Die Skala darf nicht angepasst werden.
3. Separat die Vereinbarkeit der gedruckten h, gamma, e auf 371 mit
   dem Elektronenwert auf 372 prüfen. hbar=h/(2*pi), s0=1 m,
   c=299792458 m/s (M006, wie Etappe 40), Umrechnung c²/(10^6 |e|).
   Zusätzlich c aus epsilon0,mu0 bei Druckrundung als Sensitivitätsgrenze.
   Inversion nach gamma nur als notwendiger Wertebereich unter diesen
   Annahmen. Kein Austausch von H004-Werten durch DESY-Literale.
4. Rundung auf die nächste letzte Stelle mit geschlossenen halben Einheiten
   für die Buchzahlen, einschließlich der inversen Kopplungen. Rechenstabilität
   bei 60/90 Dezimalstellen und gesonderte Kontrolle der Reduktion.
   H017 Blatt 47 mit dem bisherigen H015-Stand als separate Kontrolle.
   Keine freie Suche nach Faktoren, Y, Präzision oder Konstanten.
5. Das Ergebnis beschreibt die interne Verträglichkeit gedruckter Angaben.
   Die ursprüngliche Gewinnung von F_S und die empirische Gültigkeit
   der Theorie sind daraus nicht abzuleiten. Alte Profile erhalten.

## Nachtrag nach dem ersten Ergebnis, vor der Gegenprobe

Der erste Durchlauf zeigt eine mit den Druckintervallen verträgliche
Relation und eine Abweichung der absoluten Energie um rund 13,56 eV.
Das Intervall für gamma enthält den bekannten GINIT-Wert. Das ist eine
nachträgliche Beobachtung. Sie wird als reine Intervallzugehörigkeit
ausgewiesen, ohne Konstantensätze zu mischen.

Um den Einfluss der strittigen Kopplungen und der F_S-Funktion zu entfernen,
prüfen wir zusätzlich eine zweite notwendige Bedingung für die Skala.
Bei derselben Zuordnung von nu(e0) wie in Etappe 53 lässt sich nach
(111), (112) und (118a/b) der identische Feldterm von der neutralen Masse
abziehen. Der Rest muss 216 mu alpha_+ sein. Verglichen werden die Differenz
aus 0,5068833 MeV und 5,375675 keV sowie der Wert aus (97) einschließlich
derselben zwei c-Annahmen. Kein Fit, kein neuer Neutrinofaktor, keine
Annahme über ein experimentelles Neutrino. Diese zweite Rechnung teilt
Quellen mit der ersten und ist kein unabhängiger empirischer Test.
