# Abschlussbericht zum Audit von Burkhard Heims Massenformel

30. November 2026

Die vier im Tabellenanhang angegebenen W- und Z-Massen stimmen mit den heutigen Messungen nicht überein. Die beiden W-Resonanzen aus unserer Nachrechnung verletzen zudem unter den dokumentierten Buchannahmen eine interne Strukturbedingung. Der Audit endet mit diesen konkreten Befunden. Die physikalische Zuordnung der Resonanzen und die Tragfähigkeit der übrigen Theorie bleiben offen.

## Was die Prüfung zeigt

**Die Zahlen im Anhang verfehlen die Messwerte.** Die beiden W-Angaben von 80 810,27 und 80 815,37 MeV/c² liegen 450,07 und 455,17 MeV/c² über der CMS-Messung von 80 360,2 ± 9,9 MeV/c². Die Z-Angaben liegen 1 714,35 und 1 713,78 MeV/c² über der LEP-Referenz von 91 187,5 ± 2,1 MeV/c². Das sind Differenzen von Zentralwerten. [Heims Tabelle, S. 376](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=381) · [CMS](https://doi.org/10.1038/s41586-026-10168-5) · [LEP](https://arxiv.org/abs/hep-ex/0509008)

**Der Rechenweg lässt sich weitgehend nachvollziehen.** Liest man die Klammerzahlen als Resonanzordnungen der passenden K- und π-Grundmuster, ergeben die Buchkonstanten und die gedruckten Kopplungen Werte, die 2,11 bis 2,47 MeV über Heims Tabelle liegen. Eine separat belegte historische Massenskala reduziert die Differenzen zur Tabelle auf 8 bis 36 keV im Betrag. Auch damit liegen die Ergebnisse außerhalb der angenommenen Druckrundung. Die Größenordnung der Abstände zu CMS und LEP bleibt bestehen. [Buchnachrechnung](WZ_BUCHRECHNUNG_2026-11-30.md)

**Der interne W-Konflikt ist nachrechenbar.** Die beiden Besetzungstupel aus dem Lauf mit den gedruckten Kopplungen ergeben für Zone 3 nach (98e) und (107a) die Bandbreiten $77^2-138\cdot139/2=-3662$ und $77^2-142\cdot143/2=-4224$. In diesem Zweig verlangt (107a) mindestens 1. Beide Bandbreiten bleiben auch bei der geprüften Auswertung mit den Wurzeln von (105) negativ. Der Nachweis gilt für diese Rechenausgänge und die dokumentierte Anwendung der Strukturregel. [Heim, (107a)](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=334) · [Buchnachrechnung](WZ_BUCHRECHNUNG_2026-11-30.md)

## Was sich daraus folgern lässt

Für die Tabellenwerte ist die Aussage eindeutig. Als Massen von W und Z stimmen sie mit den Messungen nicht überein. Ob die vier Kandidaten aus Heims Ansatz physikalisch genau diesen Bosonen entsprechen, bleibt offen. Die Nachrechnung verwendet skalare Grundmuster. Die Funktion, die ihren Spin auf den beobachteten Spin 1 anheben müsste, lässt Heim in (114) ausdrücklich offen. Der Anhang setzt zudem die Entdeckung der Bosonen voraus und nutzt ihre bekannte Massenregion bei der Auswahl. Für die vier Resonanzordnungen fehlt eine belegte Auswahlregel, die ohne diese Messinformation auskommt. [Heim, (114)](https://heim-theory.com/wp-content/uploads/2025/10/RH2-Elementarstrukuren_Materie_2.pdf#page=353) · [Buchnachrechnung](WZ_BUCHRECHNUNG_2026-11-30.md)

Die früheren Ergebnisse zeigen, was reproduzierbar ist. Die algebraische Umformung von (98d/e) zu (112) geht auf. Ein fotografierter FORTRAN-Ausdruck liefert für den Elektronen-Grundzustand eine reproduzierbare historische Rechnung. In der korrigierten Buchfassung dienen die gemessene Elektronenmasse und Ladung ausdrücklich als Kalibrierungsanker. Auch die skalenfreie Neutrinorelation aus (111) reproduziert einen dritten Tabellenwert aus zwei gegebenen Tabellenwerten. [Massenformelkette](MASS_CHAIN_2026-09-07.md) · [Elektronenrechnung](H015_ELECTRON_2026-10-18.md) · [Konstantenkorrektur](CONSTANTS_ANCHOR_2026-10-18.md) · [Neutrinotabelle](NEUTRINO_TABLE_2026-10-18.md)

Bei den Neutrinos lässt sich eine konkrete Annahme prüfen. Stünde Heims 4,006-eV-Wert für die effektive Majorana-Masse beim üblichen leichten Neutrinoaustausch, läge er rund 33-mal über der schwächsten von KamLAND-Zen angegebenen Obergrenze. Für die Zuordnung seiner Feldmasse zu dieser Messgröße fehlt im geprüften Material eine Gleichung. [Messvergleich](CERN_MESSVERGLEICH_2026-11-30.md) · [KamLAND-Zen](https://doi.org/10.1103/jkf6-48j8)

Damit bleibt die Leitfrage nach einer unabhängig vorhersagenden, parameterarmen Berechnung von Teilcheneigenschaften im untersuchten Material unbeantwortet. Die vorhandenen Ergebnisse reichen für konkrete Urteile über Buchwerte und Rechenregeln. Eine Beurteilung der Gesamttheorie geht über diesen Prüfbereich hinaus.

## Nachprüfen und wiederaufnehmen

Die Rechner und Eingaben bleiben im Repository verfügbar.

```bash
python3 -B -m unittest discover -s tests
python3 -B scripts/audit_book_wz.py
python3 -B scripts/audit_neutrino_table.py --check
```

Für eine Wiederaufnahme wären ein belegter ursprünglicher W-/Z-Rechensatz, eine Regel für den Spin angeregter Zustände oder eine Neutrino-Gleichung für eine konkrete Messgröße jeweils eigenständige Anknüpfungspunkte. [Wiedereinstieg](../00_admin/RESUME.md) · [Forschungszweige](../00_admin/RESEARCH_BRANCHES.md)
