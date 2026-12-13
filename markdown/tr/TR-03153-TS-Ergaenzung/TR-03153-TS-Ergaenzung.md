---
source: "tr/TR-03153-TS-Ergaenzung.pdf"
doc: "TR-03153-TS-Ergaenzung"
pages: 11
sha256: "f257db21f28a70368b948839614a688e5c8f6ab3fed24f0db95021d6daed0727"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Ergänzung der Technischen Richtlinie TR-03153](#erg-nzung-der-technischen-richtlinie-tr-03153)
- [1.1 Terminologie](#1-1-terminologie)
- [Kapitel 4.1, Seite 17:](#kapitel-4-1-seite-17)
- [Kapitel 4.1, Seite 19:](#kapitel-4-1-seite-19)
- [Kapitel 5.2.2, Seite 26:](#kapitel-5-2-2-seite-26)
- [Kapitel 5.2.5, Seite 29:](#kapitel-5-2-5-seite-29)
- [Kapitel 5.2.7, Seite 30:](#kapitel-5-2-7-seite-30)
- [Herstellererklärung](#herstellererkl-rung)

<!-- page: 0 -->

![Figure](images/image_000000_5c768a94bf8e08b2.png)

Bundesamt
für Sicherheit in der
Informationstechnik

## Ergänzung der Technischen Richtlinie TR-03153

Testspezifikation (TS)

02.12.2019

![Figure](images/image_000001_ec13ad4e1e06bddc.png)

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: registrierkassen@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2019

<!-- page: 2 -->

# Inhaltsverzeichnis

1 Einleitung....5

1.1 Terminologie....5

2 Klarstellungen....6

Implementation Conformance Statement......8

Literaturverzeichnis....12

<!-- page: 3 -->

# 1 Einleitung

Die Technische Richtlinie BSI TR-03153 [TR-03153] spezifiziert verbindliche Vorgaben an die Technische Sicherheitseinrichtung, mit denen die digitalen Grundaufzeichnungen eines elektronischen Aufzeichnungssystems gemäß § 146a (1) der Abgabenordnung geschützt werden müssen.

Die Technische Richtlinie BSI TR-03153-TS [TR-03153-TS] enthält verbindliche Anforderungen an die Prüfung von Technischen Sicherheitseinrichtungen (TSE) für Aufzeichnungssysteme gemäß der Technischen Richtlinie BSI TR-03153 [TR-03153].

Dieses Dokument enthält Klarstellungen zur Version 1.0.1 der Technischen Richtlinie BSI TR-03153-TS [TR-03153-TS] und eine korrigierte Version des Implementation Conformance Statements.

## 1.1 Terminologie

Um die Erkennbarkeit von Änderungen in diesem Dokument zu verbessern, werden an einigen Stellen farbliche Markierungen genutzt. Um die Lesbarkeit des Dokumentes beizubehalten, wird dies nur an Stellen genutzt, an denen dies für die Erkennung der Klarstellungen förderlich ist.

In diesem Dokument wird gelb markierter Text verwendet um anzuzeigen, dass die markierten Wörter oder Zeichen neu sind. Rot markierte Wörter oder Zeichen zeigen an, dass das markierte Wort oder Zeichen falsch ist. Grün markierte Wörter oder Zeichen zeigen an, dass das markierte Wort oder Zeichen richtig ist.

<!-- page: 4 -->

# 2 Klarstellungen

Dieses Kapitel enthält Klarstellungen zur aktuellen Version BSI TR-03153-TS [TR-03153-TS].

Nachfolgend wird aufgezählt, welche Satzteile, Aufzählungen oder andere Inhalte ersetzt oder ergänzt werden.

## Kapitel 4.1, Seite 17:

Der Hersteller MUSS mindestens 1 Zeitformat unterstützen und seine unterstützen Zeitformate deklarieren. Das ICS wurde überarbeitet und liegt als gesonderte Datei vor.

Konkret wird zwischen Tabelle 8 und Tabelle 9 die folgende Tabelle ergänzt:

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Welche Zeitformate werden von der TSE unterstützt (mindestens 1)?</td><td>□ UTC Time□ Generalized Time□ Unix Time</td></tr></table>

Zusätzliche Angaben zum verwendeten Zeitformat

## Kapitel 4.1, Seite 19:

Das ICS wird um die folgende Erklärung des Herstellers ergänzt:

Der Antragsteller versichert zusätzlich, dass die TSE

- keine Funktionalität bereitstellt um zukünftige, aktuelle oder abgeschlossene Aufzeichnungen zu manipulieren, zu löschen oder eine ordnungsgemäße Verarbeitung zu verhindern,

- und dass das eingereichte Testobjekt funktionell dem finalen Stand einspricht und höchstens ein anderer Formfaktor gewählt wurde.

## Kapitel 5.2.2, Seite 26:

Änderung des (zugehörigen) XML-Testfalls SM_TME_10:

Authentisierung des Benutzers als Testschritt hinzugefügt.

## Kapitel 5.2.5, Seite 29:

Die Prüfung mit der ID „SM_KRY_03“ wird als nicht durchzuführen angesehen. Der zugehörigen XML-Testfall kann ausgelassen werden.

## Kapitel 5.2.7, Seite 30:

Änderung des (zugehörigen) XML-Testfalls SM_REM_01:

Ersetze

„<Title>Test case STO_REM_01</Title>“

mit

<!-- page: 5 -->

„<Title>Test case SM_REM_01</Title>“.

# Kapitel 5.2.2, Seite 26:

Die Prüfungen mit der IDs „SM_TME_10“ und „SM_TME_11“ werden als nicht verpflichtend durchzuführen angesehen. Die zugehörigen XML-Testfälle können ausgelassen werden.

<!-- page: 6 -->

# Implementation Conformance Statement

Das Implementation Conformance Statement (ICS) enthält die für die Durchführung der Konformitätsprüfung benötigten Informationen zur Technischen Sicherheitseinrichtung.

In diesem ICS gibt der Antragsteller an, zu welchen Teilen der Testspezifikation der Technischen Richtlinie die betreffende Technische Sicherheitseinrichtung konform sein soll. Darunter fällt auch die Angabe der unterstützen Kryptographie und die Auswahl von den von Kapitel 3 definierten Profilen.

## Herstellererklärung

In der folgenden Auflistung gibt der Antragsteller für die Zertifizierung an, welche Eigenschaften die zu prüfende Technische Sicherheitseinrichtung hat.

<table><tr><td></td><td>Die TSE ...</td><td>Daraus folgende Profile</td></tr><tr><td>☑</td><td>verfügt über ein Speichermedium.</td><td>STORAGE_BASIC</td></tr><tr><td>☐</td><td>hat ein fernverbundenes Speichermedium.</td><td>STORAGE_REMOTE</td></tr><tr><td>☑</td><td>verfügt über ein Sicherheitsmodul.</td><td>SM_BASIC</td></tr><tr><td>☐</td><td>hat ein fernverbundenes Sicherheitsmodul.</td><td>SM_REMOTE</td></tr><tr><td>☐</td><td>signiert Aktualisierungen (Updates) direkt und aggregiert diese nicht.UND/ODER</td><td>SM_NOAGG</td></tr><tr><td>☐</td><td>aggregiert Aktualisierungen (Updates) und sichert diese zusammengefasst ab (signiert).</td><td>SM_AGG</td></tr><tr><td>☐</td><td>kann mehrere Transaktionen parallel verwalten Anzahl der maximal parallel offenen Transaktionen:</td><td>SM_MULTI</td></tr><tr><td>☐</td><td>besitzt eine herstellerspezifische Einbindungsschnittstelle und setzt den Export-Teil der Einheitlichen Digitalen Schnittstelle um.ODER</td><td>CUSTOM_INTEGRATI ON_INTERFACE</td></tr><tr><td>☐</td><td>implementiert alle verpflichtenden Funktionen der Einheitlichen Digitalen Schnittstelle gemäß der Technischen Richtlinie BSI TR-03153.</td><td>SDI</td></tr><tr><td>☐</td><td>implementiert die optionale Funktion restoreFromBackup der Einheitlichen Digitalen Schnittstelle gemäß der Technischen Richtlinie BSI TR-03153..</td><td>SDI_RESTORE</td></tr></table>

<!-- page: 7 -->

# Die TSE ...

# Daraus folgende Profile

implementiert die empfohlene Funktion deleteStoredData der Einheitlichen Digitalen Schnittstelle gemäß der Technischen Richtlinie BSI TR-03153.

SDI_DELETE

□ verfügt über einen Mechanismus, zum eigenständigen Stellen der Zeit des Sicherheitsmoduls.

TIME_SYNC

ODER

□ verfügt über keinen Mechanismus, zum eigenständigen Stellen der Zeit des Sicherheitsmoduls.

NO_TIME_SYNC

□ kann von mehreren Clients gleichzeitig für die Protokollierung von Transaktionen verwendet werden.

MULTI_CLIENT

ODER

□ kann zu einem Zeitpunkt nur von einem Client für die Protokollierung von Transaktionen verwendet werden.

NO_MULTI_CLIENT

Tabelle 1: ICS - Profile der Technischen Sicherheitseinrichtung

<!-- page: 8 -->

In Tabelle 2 macht der Antragssteller Angaben zum Signaturalgorithmus, der vom Sicherheitsmodul der Technischen Sicherheitseinrichtung bei Absicherungsschritten verwendet wird.

<table><tr><td>Verwendete Kryptofunktionen</td><td>Angaben des Antragstellers</td></tr><tr><td>Signaturalgorithmus</td><td></td></tr><tr><td>Parameter zum Signaturalgorithmus (inkl. Hashfunktion und Schlüssellängen)</td><td></td></tr></table>

Tabelle 2: Angaben zur verwendeten Kryptographie

<!-- page: 9 -->

Zusätzliche Angaben:

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Größe des internen Speichers des Sicherheitsmoduls</td><td></td></tr></table>

Tabelle 3: Zusätzliche Angaben zu den Komponenten der Technischen Sicherheitseinrichtung

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Zeitlicher Abstand in dem das Sicherheitsmodul die intern verwaltete Zeit in seinem nichtflüchtigen Speicher sichert.</td><td></td></tr></table>

Tabelle 4: Zusätzliche Angaben zum Zeitabstand, in dem das Sicherheitsmodul die intern verwaltete Zeit sichert

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Welche Zeitformate werden von der TSE unterstützt (mindestens 1) ?</td><td>□ UTC Time□ Generalized Time□ Unix Time</td></tr></table>

Tabelle 5: Zusätzliche Angaben zum verwendeten Zeitformat

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Maximale Anzahl von Clients, die die TSE gleichzeitig zur Absicherung von Transaktionen nutzen können.</td><td></td></tr></table>

Tabelle 6: Zusätzliche Angaben zu der Anzahl von gleichzeitigen Clients der TSE

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Maximale Anzahl der parallel geöffneten Transaktionen, die das Sicherheitsmodul verwalten kann.</td><td></td></tr></table>

Tabelle 7: Zusätzliche Angaben zu der maximalen Anzahl von parallel geöffneten Transaktionen

Der Antragsteller versichert zusätzlich, dass die TSE

- keine Funktionalität bereitstellt um zukünftige, aktuelle oder abgeschlossene Aufzeichnungen zu manipulieren, zu löschen oder eine ordnungsgemäße Verarbeitung zu verhindern,

- und dass das eingereichte Testobjekt funktionell dem finalen Stand einspricht und höchstens ein anderer Formfaktor gewählt wurde.

<!-- page: 10 -->

# Literaturverzeichnis

[TR-03153] BSI: Technische Richtlinie BSI TR-03153 "Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme", Version 1.0.1, 20.12.2018

[TR-03153-TS] BSI: TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme Testspezifikation (TS), Version 1.0.1, 05.02.2019
