# Arbeitsdokumentation

## Ausgangslage

Wir untersuchen Burkhard Heims Theorie nicht als Gesamtweltbild, sondern mit einem begrenzten Audit. Die erste belastbare Frage lautet, ob die Massenformel formal und numerisch reproduzierbar ist.

## Warum keine LHC-Rohdaten am Anfang?

Ein Teilchenbeschleuniger oder Detektor-Rohdaten sind erst relevant, wenn die Theorie eine neue experimentelle Signatur liefert. Fuer die erste Pruefung reichen PDG/NIST-Referenzwerte und Heims eigene Tabellen.

## Stand nach Etappe 58 vom 14.12.2026

65 Befundgruppen, 423 Tests erfolgreich geprüft.
Der [Feldvergleich](FIELD_COEFFICIENT_2026-12-14.md) ergibt bei
gegebenem ν(e₀) einen gemeinsamen Bereich für alle Grundmassen.
Die beiden η-Resonanzen mit N=6 und N=373 stellen bei halber letzter
Einheit widersprüchliche Bedingungen an die Skala.

Der [Tabellenvergleich](BOOK_MASS_SCALE_2026-12-14.md) umfasst 25
Grundmassen. Mit dem γ-Literal aus GINIT liegen 22 in ihrer Druckrundung
und alle 25 innerhalb einer vollen letzten Einheit. Der gemeinsame
Beitrag der Feldenergien auf S. 376 liegt mit der η-Skala auch bei
breiter Toleranz zu tief. Die historische Ursache bleibt offen.

Die [historische Kalibrierung](CALIBRATION_1982_2026-12-14.md) trennt
die Februar-Fassungen und die DESY-Datumsangaben. Beim Elektron passt
die relative Rechnung. Die absolute Rechnung mit gedruckten Konstanten
liegt bei der geprüften Umrechnung um 13,56 eV über der Tabelle.

Die Rekonstruktion enthält inzwischen lokale Alpha-, Auswahl-, Struktur-
und Massenformelprüfungen sowie historische Programmvergleiche. Die
[H015-Elektronenausgabe](H015_ELECTRON_2026-10-18.md) wurde innerhalb der
Druckrundung reproduziert. Kalibrierung, Eingaberollen und Versionsunterschiede
bleiben von einem unabhängigen Vorhersagetest getrennt.

Der [Neutrinotabellenvergleich](NEUTRINO_TABLE_2026-10-18.md)
stützt die allgemeine Formel (111) und eine lokale Faktor-2-Korrektur in
(118b). Zwei Tabellenwerte dienen als Eingaben. Für eine absolute Rechnung
fehlen passende historische Konstanteneingaben, für einen experimentellen
Vergleich die Messgrößenzuordnung.

Verbindlicher Einstieg: [RESUME](../00_admin/RESUME.md).
[TODO](../00_admin/TODO.md) nennt die nächsten Quellenfragen;
[RESEARCH_BRANCHES](../00_admin/RESEARCH_BRANCHES.md) dokumentiert
abgeschlossene Zweige und Bedingungen für weitere Rechnungen.

## Historischer Stand 2026-09-06: Etappen 1–6

Die folgenden Folgeaufträge und Testzahlen beschreiben den damaligen Stand.

Etappe6: `WAVE_CLOSURE_2026-09-06.md`. Eigenes periodisches Ringproblem
hergeleitet, keine behauptete Schliessung des Heim-H-Modells. N1, Radius,
Dispersion und Zweig bleiben Zusatzentscheidungen; Phase-/Impulsbruecke
und ihre algebraischen Folgen fitfrei durchgerechnet.69 Tests, drei Reviews.
MS-A_k und Buch-A_k sind versionsverschieden; Energieordnungs-Konflikt
schon1981 belegt. Naechster Einstieg: II160/161, zyklischer Fluss/(76),
Bruecke zur H-Welle und unabhaengige C/Y3-Bestimmung. Alte Stufen sind Verlauf.

Etappe5: `AUTHOR_RATIONALE_2026-09-06.md` dokumentiert gefundene eigene
Motivationen Heims und die Grenzen der Ableitung. pc, Forminvarianz und
Skalarinvarianz getrennt; bekannte Alpha-Abweichung und duale Kreiswelle
bereits an EDM2 Druck276/277 belegt. Exakte eigene Diagnosen,56 Tests,
lokalen p21-Matrixdruckkonflikt separat dokumentiert. Naechster Einstieg:
ein explizites Wellen-/Randwertproblem hinter dem H-Grundzustandsansatz.
Neu gefundenes Manuskript1981 belegt den Motivations-/Formelkern bereits
in einer frueher datierten Fassung; erwogenes A=4C/freie Integrationskonstante
und Y bleiben als noch nicht normalisierte Versionsunterschiede kenntlich.
Die nachfolgenden Etappen sind Verlauf, kein jeweils aktueller Auftrag.

Die vierte Etappe ist in `ENERGY_KINEMATICS_2026-09-06.md` erklaert.
44 Tests bestehen. Quellenanker fuer pc, Transversalmasse, deBroglie,
Compton-artige Laenge und photonische/Elektronen-Kreiswelle sind getrennt.
Neue ungefittete Diagnosen bestimmen keine Messwerte und validieren die Physik
nicht. Naechster Einstieg: A_-, invariante Form/Skalar und operative Energie-
bilanz, dann Kreisgeometrie/Wellenzuordnung. Etappen1-3 unten sind Verlauf.

Die dritte Etappe ist in `CHARGE_DERIVATION_2026-09-06.md` erklaert.
33 Tests bestehen; Buch-Indexbruecke geschlossen, vorlaeufige Alpha-Naeherung
reproduziert, Mittelungs-/Korrelationsannahmen getrennt und neuer lokaler
Energieordnungs-Konflikt dokumentiert. Naechster aktueller Einstieg sind
die Energie-/Masse-/Wellenlaengenbegriffe vor(105). Die folgenden Angaben
zu Etappe1/2 bleiben als Verlauf erhalten.

Der erste isolierte Alpha-Audit ist implementiert, mit 13 Tests geprueft und
unabhaengig reviewt. Ergebnis: `ALPHA_AUDIT_2026-09-06.md`.
Die zweite Etappe ist in `BOOK_TRACE_2026-09-06.md` dokumentiert: Buchstellen,
offene Annahmen, ex-post Y3-Diagnose und Quellenprovenienz. 23 Tests insgesamt,
Mathematikreview samt behobenem Praezisionsrandfall abgeschlossen.
Naechster Einstieg: eta-Konfigurationen, Ladungsmittelung und Korrelationsschluss;
Details und Rechenbefehle stehen in `../00_admin/RESUME.md`.

## Urspruenglicher Arbeitsschritt (historische Planung)

Die Dateien zur Massenformel aus dem Heim-Archiv identifizieren, lokal erfassen und eine erste Quellentabelle erstellen:

- `Massenformel_nach_B_Heim_1982.pdf`
- `Erweiterte_Massenformel_Nach_Heim_1989.pdf`
- `Heim_1989_Massenformel_0.4.xlsm`
- `massformula89.zip`
- relevante Abschnitte aus `Elementarstrukturen der Materie`

Danach: Werte extrahieren und gegen PDG/NIST stellen.
