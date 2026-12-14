# Quellen zur Kalibrierung der Massenformel

14.12.2026 · Etappe 56 · [Bericht](../06_docs/CALIBRATION_1982_2026-12-14.md)

## Neu geprüfte Archivkopien

Abruf am 14.12.2026 über das [Medienarchiv](https://burkhardheim.de/media).
Lokale Kopien unter `01_sources/heim_primary/calibration54/` bleiben außerhalb
von Git. In der Spalte Sichtung stehen physische PDF-Seiten, jeweils als
ganze Seite betrachtet. Beschädigungen oder Beschnitt des fotografierten
Papiers können dadurch nicht behoben werden. Hashes kennzeichnen Dateien,
nicht Autorschaft, Entstehungstag oder Reihenfolge der Bearbeitungen.

| ID und Katalog | Lokale Kopie und Download | Umfang | Sichtung |
|---|---|---:|---|
| [H018 / J0023](https://burkhardheim.de/media/w/fbab650a-bfe0-55c1-95c4-01e1c003762d) | [J0023.pdf](https://burkhardheim.de/media/f/edcd2fc8-6f47-5347-aebf-34c5d96148be) | 8 | 1–3, 8 |
| [H019 / J0043](https://burkhardheim.de/media/w/13704a30-3a9c-5e4c-b83d-b4bd3f2be3ca) | [J0043.pdf](https://burkhardheim.de/media/f/19926377-7432-5079-9177-d2a5553c36aa) | 8 | 1–3, 5, 8 |
| [H020 / J0031](https://burkhardheim.de/media/w/c6f6c729-ab34-5d7e-90a2-c964e4430542) | [J0031.pdf](https://burkhardheim.de/media/f/002abef9-302c-5d47-80f6-3f428b518ad8) | 38 | 1–2, 28–34, 37–38 |
| [S007 / Klein](https://burkhardheim.de/media/w/96185573-e299-5c32-b4ec-e00961394f6f) | [Klein2012.pdf](https://burkhardheim.de/media/f/6ba56817-3265-5680-be07-3675c7a0f7a2) | 25 | 1, 3–4, 13, 19 |
| [S008 / Northeim](https://burkhardheim.de/media/w/d3c52c4e-245f-5c78-b1cf-2fb25cf18b2a) | [Northeim.pdf](https://burkhardheim.de/media/f/0c116ab4-3936-50f3-b36e-87efa12a2b14) | 64 | 34, 42, 51, 59. Sonst nur Kontaktübersicht |

```text
SHA256
H018 7660ac8bd7264003830968f928e6a5bcd931cc6dbdfff01220f539aa29326478
H019 6c1ad75a92e23cfef26c356adb2ca7a4b4c618e872af24c46ccbb95d406d4d95
H020 723352601445283390e85e738431f6c7b0af8f223d1b21a85d9dfa5641a8b136
S007 2a3582ffcaca78a98b308f2c98fd6cf86f2c940d1e5fffd001597293d4cebd45
S008 70395b0202cbd39f5c0787e561f5b41aa86cd04c9686423b635df687fca4a3ad
```

H018 und H019 führen denselben Titel und Autor. Blatt 2 und 3 sind
zusätzlich vergrößert gelesen. Der zusätzliche Exponent −1/2 vor
`(1+sqrt(eta_1k)) A_k` steht in H019, zusammen mit dem anderen Zahlenpaar.
Die Markierungen in H019 bei GINIT, GBASE und GMASS auf Blatt 3 und bei
den Strukturpotenzen auf 4a belegen keine Identität des Bearbeiters.
Beide Blätter 3 zeigen bei alpha3 die Klammer (1+sqrt(eta_qk)) außerhalb
der Potenz 2k+1. Ihre explizite phi-Form unterscheidet sich von H004
(111b). Die Rechnung verwendet für den Buchtest durchgehend H004.
Beide Schlussblätter nennen unter anderem das DESY im Verteiler.
Ein Empfängervermerk für die konkret versandte Fassung fehlt im geprüften Ausschnitt.

H020 Druck 30 / PDF 32 beschreibt (109) bis (110d) als heuristisch
und (111) als empirisch begründete Funktion. Die Passage gibt keine
Messwertliste. Das Manuskript hat 38 **PDF-Seiten**, die letzte trägt
die **Blattnummer 36**. Sein Titel entspricht Kleins separatem 36-Seiten-
Eintrag. Das in S007 auf Druck 137 ausdrücklich mit 38 Seiten verzeichnete
Massenmanuskript ist ein anderes Suchziel.

## Datierung der Rechnungen

H017-Fotos 1, 2, 13, 24, 47, 48, 55, 58, 60, 63, 77, 81 und 83 in
vollständiger Ansicht geprüft. Die 13 SHA256 stimmen mit dem
[Inventar samt URLs](../05_analysis/desy_collection_sources.json) überein.
Bei 47 und 55 zusätzlich die Ergebniszeilen bzw. das beschädigte
Nummernfeld vergrößert. Die Namenskennung und die auf dem Deckblatt
zweimal gedruckte Nummer sichern die Lesung 1286 zusätzlich ab.

| Foto | Fester Anhaltspunkt |
|---|---|
| [1](https://burkhardheim.de/media/f/c868164c-7913-5591-8f58-72d1b5f4b8d7), [24](https://burkhardheim.de/media/f/fcb37e57-87a0-519b-8fa3-502cce5a9fb8) | F15HDS99, 1286, handschriftlicher Gruß mit 26/7/82. Zwei Ansichten, kein doppelter Zeitbeleg |
| [55](https://burkhardheim.de/media/f/0477c128-5aa7-5a8e-984f-748fec585d5b) | JES3, 1286, F15HDS99, 82.205, Start 15.00.40, GO-FT06F001 mit 12612 Zeilen |
| 48, 81, 2 und 13 | MAIN 15.00.44, GINIT 15.00.51 und GSTRUC 15.00.53 jeweils 82.205 |
| [47](https://burkhardheim.de/media/f/a854c12a-c126-5bfb-bc25-63a73fabb302) | IPRINT=0, GAM, EQ, Matrix und beide E-Zustände im selben Foto. Keine Jobnummer im Bild |
| [58](https://burkhardheim.de/media/f/013c5743-0ca1-5c10-bd8a-3214f8b68cc5), [83](https://burkhardheim.de/media/f/b185a223-8990-563e-97cf-053a526a1f2e) | F15HDS06, 173, 82223.0921 bis 82223.0924, JES3 82.223, Start 09.21.56, GO-FT06F001 mit 14129 Zeilen |
| [60](https://burkhardheim.de/media/f/4df36ddd-0a32-5da8-8031-2ecdee19a774), [63](https://burkhardheim.de/media/f/482dd43c-2d86-52e8-a88d-b649ed60c4ca) | 82.223 MAIN 09.22.03, ISN 0007/0008 mit festem Titeltext, GINIT 09.22.04 |
| 77 und [81](https://burkhardheim.de/media/f/28578487-ffcd-57ea-82cf-c50951383a3f) | Ausdruck mit Titel vom 26/7/82 bzw. GINIT vom Tag 205. Die Konstanten sind getrennt von der Datierung zu lesen |

Das Format Jahr und laufender Tag passt zu den JOB- und STEP-Feldern.
Die [IBM-Beschreibung von YYDDD](https://www.ibm.com/docs/en/zos/3.2.0?topic=descriptions-date-date-range-selection-parameter)
ist eine heutige Formatstütze. Zuordnung zum Jahrhundert aus den Unterlagen,
kein Systemhandbuch der konkreten Anlage von 1982. Die Jobzeiten geben
keine Auskunft über Versand, persönliche Prüfung oder Freigabe.

## Buchstellen und Grenzen der Suche

H004 in der Ausgabe 1996, Druck/PDF vollständig erneut gelesen.
Einführung 1/12, 253/259, 266–267/272–273, 275/281, 277–278/283–284,
302/308, 343–344/349–350, 349/355, 352–353/358–359, 371–372/376–377,
376/381. Zusätzliche Vergrößerung von (111a/b). Der Archivdownload
[RH2](https://burkhardheim.de/media/f/7bb82205-c9b2-5f64-9839-7495633fe808)
ist bytegleich mit H004. SHA256 beider Dateien
`f094f56ec81d22d17c21c93ba248705dd79100828b813c72682f6a6605593849`.
So entsteht keine zweite Ausgabe als unabhängige Bestätigung.

H015 PDF 1 zeigt F15HDS06, 173. PDF 35–38 dienen zur Abgrenzung des
erhaltenen Typoskriptteils. Die eigentliche GINIT- und Elektronenrechnung
übernehmen wir aus [41](HISTORICAL_CONSTANTS_SOURCES_2026-10-18.md) und
[42](H015_ELECTRON_SOURCES_2026-10-18.md). M006 Druck 15, c in SI, aus
[40](CONSTANTS_ANCHOR_SOURCES_2026-10-18.md). Hashes von H015 und M006 erneut
bestätigt. Für H011 gilt die [Prüfung aus 44](ALPHA_LITERAL_ORIGIN_SOURCES_2026-10-18.md).

Gesucht wurde unter anderem nach
[Koeffizientenmatrix](https://burkhardheim.de/media?q=Koeffizientenmatrix),
[Schulz](https://burkhardheim.de/media?q=Schulz),
[F15HDS99](https://burkhardheim.de/media?q=F15HDS99),
[672131](https://burkhardheim.de/media?q=672131),
[Korrekturfahnen](https://burkhardheim.de/media?q=Korrekturfahnen),
SE-90D und dem Titel des 38-Seiten-Manuskripts. Die Trefferlisten sind
begrenzt und können OCR-Fehler enthalten. Weitere Navigationshilfen waren
[die Bestandsnotiz von 2012](https://burkhardheim.de/media/f/c21b13a1-8d1f-597a-a3dd-44aafaf07fa0)
und [das DESY-Sammel-PDF](https://burkhardheim.de/media/w/8654338d-6f7b-5755-be00-a22d478e2a64).
Daraus leiten wir keine zusätzlichen Belege ab. Kein Fernzugriff auf
unveröffentlichte Bestände, keine Kontaktaufnahme und keine Ausführung von Fremdcode.
