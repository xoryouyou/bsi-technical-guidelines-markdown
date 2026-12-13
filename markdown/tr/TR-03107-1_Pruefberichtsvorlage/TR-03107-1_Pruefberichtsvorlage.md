---
source: "tr/TR-03107-1_Pruefberichtsvorlage.pdf"
doc: "TR-03107-1_Pruefberichtsvorlage"
pages: 39
sha256: "5def3205c3b8fc2bc6ec931c45aa828ea88e09c491e1832117e31e4e257eb2d0"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 1
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Ergebnisse der Prüfung gemäß TR-03107-1 in Version 1.1.1](#ergebnisse-der-pr-fung-gem-tr-03107-1-in-version-1-1-1)
- [Inhaltsverzeichnis](#inhaltsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [1 Einleitung](#1-einleitung)
- [2 Beschreibung des Authentisierungsverfahrens](#2-beschreibung-des-authentisierungsverfahrens)
- [2.1 Allgemeine Angaben](#2-1-allgemeine-angaben)
- [2.2 Zertifizierungen](#2-2-zertifizierungen)
- [2.3 URLs bzw. Online-Verfügbarkeit](#2-3-urls-bzw-online-verf-gbarkeit)
- [2.4 Angestrebtes Vertrauensniveau](#2-4-angestrebtes-vertrauensniveau)
- [2.5 Auflistung der eingesetzten Protokolle](#2-5-auflistung-der-eingesetzten-protokolle)
- [2.6 Festlegung des Authentisierungsmittels](#2-6-festlegung-des-authentisierungsmittels)
- [2.7 Anwendbarkeit der Module](#2-7-anwendbarkeit-der-module)
- [3.1 Generische Anforderung G1: Identitätsprüfung nach [TR-03147]](#3-1-generische-anforderung-g1-identit-tspr-fung-nach-tr-03147)
- [3.2 Generische Anforderung G2: Ausgabe nur an berechtigte Inhaber](#3-2-generische-anforderung-g2-ausgabe-nur-an-berechtigte-inhaber)
- [3.3 Generische Anforderung G3: Explizite Aktivierung](#3-3-generische-anforderung-g3-explizite-aktivierung)
- [3.4 Generische Anforderung G4: Geschäftsbedingungen und Verhaltensregeln](#3-4-generische-anforderung-g4-gesch-ftsbedingungen-und-verhaltensregeln)
- [3.5 Generische Anforderung G5: Änderungen der Geschäftsbedingungen](#3-5-generische-anforderung-g5-nderungen-der-gesch-ftsbedingungen)
- [3.6 Generische Anforderung G6: Sicherheit des Authentisierungsprotokolls](#3-6-generische-anforderung-g6-sicherheit-des-authentisierungsprotokolls)
- [3.7 Generische Anforderung G7: Forward Secrecy](#3-7-generische-anforderung-g7-forward-secrecy)
- [3.8 Generische Anforderung G8: Dynamisches Authentisierungsprotokoll](#3-8-generische-anforderung-g8-dynamisches-authentisierungsprotokoll)
- [3.9 Generische Anforderung G9: Sperrung](#3-9-generische-anforderung-g9-sperrung)
- [3.14 Generische Anforderung G14: Speicherung privater Schlüssel](#3-14-generische-anforderung-g14-speicherung-privater-schl-ssel)
- [3.15 Generische Anforderung G15: Speicherung öffentlicher Schlüssel](#3-15-generische-anforderung-g15-speicherung-ffentlicher-schl-ssel)
- [3.16 Generische Anforderung G16: Agilität](#3-16-generische-anforderung-g16-agilit-t)
- [3.17 Generische Anforderung G17: Nutzerumgebung](#3-17-generische-anforderung-g17-nutzerumgebung)
- [3.18 Generische Anforderung G18: Eindeutige Inhaberidentifizierung](#3-18-generische-anforderung-g18-eindeutige-inhaberidentifizierung)
- [3.19 Generische Anforderung G19: Geheimhaltung der Nutzerkennung](#3-19-generische-anforderung-g19-geheimhaltung-der-nutzerkennung)
- [3.20 Generische Anforderung G20: Dienstbindung an den Sitzungskontext](#3-20-generische-anforderung-g20-dienstbindung-an-den-sitzungskontext)
- [3.21 Generische Anforderung G21: Nutzerbindung an den Sitzungskontext](#3-21-generische-anforderung-g21-nutzerbindung-an-den-sitzungskontext)
- [3.22 Generische Anforderung G22: Übermittlung der Identitätsattribute](#3-22-generische-anforderung-g22-bermittlung-der-identit-tsattribute)
- [3.23 Generische Anforderung G23: Identifizierung des Dienstes](#3-23-generische-anforderung-g23-identifizierung-des-dienstes)
- [3.24 Generische Anforderung G24: Multi-Faktor](#3-24-generische-anforderung-g24-multi-faktor)
- [3.25 Generische Anforderung G25: Widerstandsfähigkeit des Authentisierungsmittels](#3-25-generische-anforderung-g25-widerstandsf-higkeit-des-authentisierungsmittels)
- [4.1 Anforderungskatalog zu Stellen](#4-1-anforderungskatalog-zu-stellen)
- [4.2 Anforderungskatalog zum Authentisierungsmittel Besitz](#4-2-anforderungskatalog-zum-authentisierungsmittel-besitz)
- [4.2.3 Spezifische Anforderung B3: Besondere Anforderungen für das Vertrauensniveau „hoch“](#4-2-3-spezifische-anforderung-b3-besondere-anforderungen-f-r-das-vertrauensniveau-hoch)
- [4.3 Anforderungskatalog zum Authentisierungsmittel Wissen](#4-3-anforderungskatalog-zum-authentisierungsmittel-wissen)
- [4.3.1 Spezifische Anforderung W1: Ausgabe des Wissens](#4-3-1-spezifische-anforderung-w1-ausgabe-des-wissens)
- [4.3.2 Spezifische Anforderung W2: Anforderungen an das Wissen](#4-3-2-spezifische-anforderung-w2-anforderungen-an-das-wissen)
- [4.3.3 Spezifische Anforderung W3: Passwortgebrauch](#4-3-3-spezifische-anforderung-w3-passwortgebrauch)
- [4.3.4 Spezifische Anforderung W4: Passwortentropie](#4-3-4-spezifische-anforderung-w4-passwortentropie)
- [4.4.1 Spezifische Anforderung Bio1: Anforderungen an die Biometrie](#4-4-1-spezifische-anforderung-bio1-anforderungen-an-die-biometrie)
- [4.4.2 Spezifische Anforderung Bio2: Sicherheit Biometrie](#4-4-2-spezifische-anforderung-bio2-sicherheit-biometrie)
- [4.5.1 Spezifische Anforderung MF1: Verknüpfung Sicherungsfaktoren](#4-5-1-spezifische-anforderung-mf1-verkn-pfung-sicherungsfaktoren)
- [4.5.2 Spezifische Anforderung MF2: Fehlschlagen eines Faktors](#4-5-2-spezifische-anforderung-mf2-fehlschlagen-eines-faktors)
- [4.5.3 Spezifische Anforderung MF3: Resistenz beider Faktoren](#4-5-3-spezifische-anforderung-mf3-resistenz-beider-faktoren)
- [4.6.1 Spezifische Anforderung eID1: eID-Funktion](#4-6-1-spezifische-anforderung-eid1-eid-funktion)
- [4.7.1 Spezifische Anforderung SW1: Schlüsselspeicherung](#4-7-1-spezifische-anforderung-sw1-schl-sselspeicherung)
- [4.7.2 Spezifische Anforderung SW2: Erzeugung und Löschung der Schlüssel](#4-7-2-spezifische-anforderung-sw2-erzeugung-und-l-schung-der-schl-ssel)
- [4.8.1 Spezifische Anforderung OTP1: TANs](#4-8-1-spezifische-anforderung-otp1-tans)
- [4.8.2 Spezifische Anforderung OTP2: TAN-Generatoren](#4-8-2-spezifische-anforderung-otp2-tan-generatoren)
- [4.9.1 Spezifische Anforderung sms1: Registrierung der SIM](#4-9-1-spezifische-anforderung-sms1-registrierung-der-sim)
- [4.9.2 Spezifische Anforderung sms2: Displaysperre](#4-9-2-spezifische-anforderung-sms2-displaysperre)
- [4.9.3 Spezifische Anforderung sms3: Getrennter Kanal](#4-9-3-spezifische-anforderung-sms3-getrennter-kanal)
- [4.10.1 Spezifische Anforderung R1: Identifizierung](#4-10-1-spezifische-anforderung-r1-identifizierung)
- [4.10.2 Spezifische Anforderung R2: Kompromittierung](#4-10-2-spezifische-anforderung-r2-kompromittierung)
- [5.1 Vertrauensniveau des Prüfobjekts](#5-1-vertrauensniveau-des-pr-fobjekts)
- [5.2 Begründung](#5-2-begr-ndung)
- [1. Prüfer](#1-pr-fer)
- [2. Prüfer](#2-pr-fer)
- [7.1 Fragebogen zur allgemeinen Beschreibung des Authentisierungsverfahrens](#7-1-fragebogen-zur-allgemeinen-beschreibung-des-authentisierungsverfahrens)
- [7.1.3 URLs bzw. Online-Verfügbarkeit](#7-1-3-urls-bzw-online-verf-gbarkeit)
- [7.1.4 Allgemeine Beschreibung des Prüfobjekts](#7-1-4-allgemeine-beschreibung-des-pr-fobjekts)
- [7.1.5 Angestrebtes Vertrauensniveau](#7-1-5-angestrebtes-vertrauensniveau)
- [7.1.6 Auflistung der eingesetzten Protokolle](#7-1-6-auflistung-der-eingesetzten-protokolle)
- [7.1.7 Festlegung des Authentisierungsmittels](#7-1-7-festlegung-des-authentisierungsmittels)
- [7.1.8 Nutzung von externen Stellen](#7-1-8-nutzung-von-externen-stellen)
- [7.1.9 Reaktivierung](#7-1-9-reaktivierung)
- [7.2 Prüfobjektbezogener Fragenkatalog](#7-2-pr-fobjektbezogener-fragenkatalog)
- [7.2.1 Generische Fragen](#7-2-1-generische-fragen)

<!-- page: 0 -->

## Ergebnisse der Prüfung gemäß TR-03107-1 in Version 1.1.1

Produkt XY

Version des Prüfberichtes: 0.15

Gemäß Prüfberichtsschema in Version: 1.05
11.12.2020

![Figure](images/image_000000_be7239934f77ea67.png)

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 22899 9582-0

E-Mail: eid@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2020

<!-- page: 2 -->

## Inhaltsverzeichnis

1 Einleitung....7

2 Beschreibung des Authentisierungsverfahrens......8

2.1 Allgemeine Angaben....8

2.2 Zertifizierungen....8

2.3 URLs bzw. Online-Verfügbarkeit......8

2.4 Angestrebtes Vertrauensniveau....9

2.5 Auflistung der eingesetzten Protokolle....9

2.6 Festlegung des Authentisierungsmittels....9

2.7 Anwendbarkeit der Module....9

2.8 Zeitraum der Prüfung....10

2.9 Annahmen....10

3 Generischer Anforderungskatalog....11

3.1 Generische Anforderung G1: Identitätsprüfung nach [TR-03147]......11

3.2 Generische Anforderung G2: Ausgabe nur an berechtigte Inhaber....11

3.3 Generische Anforderung G3: Explizite Aktivierung....11

3.4 Generische Anforderung G4: Geschäftsbedingungen und Verhaltensregeln....11

3.5 Generische Anforderung G5: Änderungen der Geschäftsbedingungen....11

3.6 Generische Anforderung G6: Sicherheit des Authentisierungsprotokolls....12

3.7 Generische Anforderung G7: Forward Secrecy....12

3.8 Generische Anforderung G8: Dynamisches Authentisierungsprotokoll....12

3.9 Generische Anforderung G9: Sperrung....12

3.10 Generische Anforderung G10: Übermittlung der Sperrmeldung....13

3.11 Generische Anforderung G11: Attributsänderung....13

3.12 Generische Anforderung G12: Absicherung von Kommunikationsbeziehungen....13

3.13 Generische Anforderung G13: Kryptographie....13

3.14 Generische Anforderung G14: Speicherung privater Schlüssel....14

3.15 Generische Anforderung G15: Speicherung öffentlicher Schlüssel....14

3.16 Generische Anforderung G16: Agilität....14

3.17 Generische Anforderung G17: Nutzerumgebung....14

3.18 Generische Anforderung G18: Eindeutige Inhaberidentifizierung....14

3.19 Generische Anforderung G19: Geheimhaltung der Nutzerkennung....15

3.20 Generische Anforderung G20: Dienstbindung an den Sitzungskontext....15

3.21 Generische Anforderung G21: Nutzerbindung an den Sitzungskontext....15

3.22 Generische Anforderung G22: Übermittlung der Identitätsattribute....15

3.23 Generische Anforderung G23: Identifizierung des Dienstes....15

3.24 Generische Anforderung G24: Multi-Faktor....16

3.25 Generische Anforderung G25: Widerstandsfähigkeit des Authentisierungsmittels....16

4 Prüfobjektspezifische Module....17

4.1 Anforderungskatalog zu Stellen....17

4.1.1 Spezifische Anforderung S1: Stellen....17

<!-- page: 3 -->

4.2 Anforderungskatalog zum Authentisierungsmittel Besitz....17

4.2.1 Spezifische Anforderung B1: Ausgabe des Tokens....17

4.2.2 Spezifische Anforderung B2: Anforderungen an den Token....17

4.2.3 Spezifische Anforderung B3: Besondere Anforderungen für das Vertrauensniveau „hoch“......18

4.3 Anforderungskatalog zum Authentisierungsmittel Wissen....18

4.3.1 Spezifische Anforderung W1: Ausgabe des Wissens....18

4.3.2 Spezifische Anforderung W2: Anforderungen an das Wissen....18

4.3.3 Spezifische Anforderung W3: Passwortgebrauch....18

4.3.4 Spezifische Anforderung W4: Passwortentropie....18

4.4 Anforderungskatalog zum Authentisierungsmittel Biometrie....19

4.4.1 Spezifische Anforderung Bio1: Anforderungen an die Biometrie....19

4.4.2 Spezifische Anforderung Bio2: Sicherheit Biometrie....19

4.5 Anforderungskatalog zu Multi-Faktor Authentisierung....19

4.5.1 Spezifische Anforderung MF1: Verknüpfung Sicherungsfaktoren....19

4.5.2 Spezifische Anforderung MF2: Fehlschlagen eines Faktors....19

4.5.3 Spezifische Anforderung MF3: Resistenz beider Faktoren....19

4.5.4 GenerischeSpezifische Anforderung MF4: Ausgabe über getrennte Übermittlungswege......20

4.6 Anforderungskatalog zum Authentisierungsmittel eID....20

4.6.1 Spezifische Anforderung eID1: eID-Funktion....20

4.7 Anforderungskatalog zum Authentisierungsmittel Softwaretoken....20

4.7.1 Spezifische Anforderung SW1: Schlüsselspeicherung....20

4.7.2 Spezifische Anforderung SW2: Erzeugung und Löschung der Schlüssel....20

4.8 Anforderungskatalog zum Authentisierungsmittel OTP....20

4.8.1 Spezifische Anforderung OTP1: TANs....20

4.8.2 Spezifische Anforderung OTP2: TAN-Generatoren....21

4.9 Anforderungskatalog zum Authentisierungsmittel smsTAN....21

4.9.1 Spezifische Anforderung sms1: Registrierung der SIM....21

4.9.2 Spezifische Anforderung sms2: Displaysperre....21

4.9.3 Spezifische Anforderung sms3: Getrennter Kanal....21

4.10 Anforderungskatalog zur Reaktivierung....22

4.10.1 Spezifische Anforderung R1: Identifizierung....22

4.10.2 Spezifische Anforderung R2: Kompromittierung....22

5 Ergebnis der Prüfung....23

5.1 Vertrauensniveau des Prüfobjekts....23

5.2 Begründung....23

6 Informationen zu den Prüfern....24

7 Anhang....25

7.1 Fragebogen zur allgemeinen Beschreibung des Authentisierungsverfahrens......25

7.1.1 Allgemeine Angaben....25

7.1.2 Zertifizierungen....25

7.1.3 URLs bzw. Online-Verfügbarkeit....26

7.1.4 Allgemeine Beschreibung des Prüfobjekts....26

7.1.5 Angestrebtes Vertrauensniveau....26

7.1.6 Auflistung der eingesetzten Protokolle....26

7.1.7 Festlegung des Authentisierungsmittels....27

7.1.8 Nutzung von externen Stellen....27

7.1.9 Reaktivierung....27

7.2 Prüfobjektbezogener Fragenkatalog....27

<!-- page: 4 -->

7.2.1 Generische Fragen.... 27

7.2.2 Fragen zu Stellen.... 32

7.2.3 Fragen zum Authentisierungsmittel Besitz.... 34

7.2.4 Fragen zum Authentisierungsmittel Wissen.... 34

7.2.5 Fragen zum Authentisierungsmittel Biometrie.... 36

7.2.6 Fragen zur Multi-Faktor Authentisierung.... 36

7.2.7 Fragen zum Authentisierungsmittel eID.... 37

7.2.8 Fragen zum Authentisierungsmittel Softwaretoken.... 37

7.2.9 Fragen zum Authentisierungsmittel OTP.... 38

7.2.10 Fragen zum Authentisierungsmittel smsTAN.... 38

7.2.11 Fragen zur Reaktivierung.... 39

Literaturverzeichnis....40

## Tabellenverzeichnis

Tabelle 1: Anwendbarkeit von Modulen....10

Tabelle 2: Generische Fragen....31

Tabelle 3: Fragen zu Stellen....32

Tabelle 4: Fragen zum Authentisierungsmittel Besitz....33

Tabelle 5: Fragen zum Authentisierungsmittel Wissen....35

Tabelle 6: Fragen zum Authentisierungsmittel Biometrie....35

Tabelle 7: Fragen zur Multi-Faktor Authentisierung....36

Tabelle 8: Fragen zum Authentisierungsmittel eID....36

Tabelle 9: Fragen zum Authentisierungsmittel Softwaretoken....37

Tabelle 10: Fragen zum Authentisierungsmittel OTP....38

Tabelle 11: Fragen zum Authentisierungsmittel smsTAN....38

Tabelle 12: Fragen zur Reaktivierung....39

<!-- page: 5 -->

## 1 Einleitung

Die [TR-03107-1] bewertet Verfahren zu elektronischen Identitäten und Vertrauensdiensten für verschiedene Prozesse des E-Governments. Die Kriterien sollen es ermöglichen, diese Verfahren zu definierten Vertrauensniveaus zuzuordnen. Dafür werden unterschiedliche Kriterien betrachtet, die generisch oder spezifisch für einen bestimmten Prozess sind. Im Rahmen des Prüfverfahrens wurden die relevanten Kriterien auf das in diesem Dokument betrachtete Prüfobjekt angewendet und die Ergebnisse ausgewertet. Eine maßgebliche Rolle spielen hierbei die Angaben des Verfahrensbetreibers sowie Zertifizierungen, welche im Rahmen der Prüfung herangezogen wurden und als Grundlage der Bewertung dienen.

Der vorliegende Prüfbericht gliedert sich in mehrere Abschnitte, welche sich jeweils mit den unterschiedlichen zu dem Prüfobjekt gehörenden Komponenten befassen. Er beinhaltet und bewertet nur diejenigen Anforderungen der [TR-03107-1], welche auch tatsächlich für das zu analysierende Prüfobjekt relevant sind. Weiterhin werden nur Authentisierungs- und Identifizierungsprozesse im E-Government betrachtet. Prozesse zum Zweck der Abgabe einer Willenserklärung oder zur Dokumentenübermittlung werden hier nicht berücksichtigt. Dies stellt jedoch keine Einschränkung hinsichtlich der zu betrachtenden „Mechanismen / Funktionen“ oder „Kriterien“ gemäß der [TR-03107-1] dar. Als Identifizierung wird in diesem Dokument sowohl die Identifizierung von Personen, als auch von Diensteanbietern verstanden.

Sämtliche Referenzen in diesem Dokument beziehen sich, soweit nicht anderweitig erwähnt, auf die zu-grunde liegende Version der [TR-03107-1]. Die Bewertungsgrundlage für die hier dokumentierten Ergebnis-se stellt, neben dieser Technischen Richtlinie selbst, insbesondere auch [Bew/TR-03107] in der zugehörigen Version dar.

<!-- page: 6 -->

## 2 Beschreibung des Authentisierungsverfahrens

Dieser Prüfbericht bezieht sich auf eine konkrete Ausprägung des analysierten Verfahrens. Dies bedeutet, dass das Ergebnis einen eindeutigen Bezug zu einem bestimmten Prüfobjekt (Authentisierungsverfahren in einer bestimmten Konfiguration mitsamt dem zugehörigen E-Government-Onlinedienst) eines bestimmten Betreibers hat. Insbesondere sind die Ergebnisse nicht notwendigerweise auf andere Ausprägungen des Authentisierungsverfahrens, z. B. andere Versionsnummern oder Konfigurationen, übertragbar. Die untersuchte Konstellation ist in diesem Kapitel eindeutig festgehalten.

## 2.1 Allgemeine Angaben

Hier werden die allgemeinen Angaben zum Prüfobjekt aufgeführt. Die Prüfung bezieht sich ausschließlich auf folgendes Authentisierungsverfahren:

• Angaben zum Verfahrensbetreiber

- Kontaktdaten des technischen Ansprechpartners auf Seiten des Verfahrensbetreibers

• Name und Versionsnummer des Prüfobjekts

• Auflistung aller Module des Prüfobjekts mit Namen und Version

## 2.2 Zertifizierungen

Falls das Prüfobjekt oder von diesem verwendete Bestandteile bereits zertifiziert wurden (Common Criteria, ISO, IT-Grundschutz, Technische Richtlinien, Pentests etc.), sind diese Zertifizierungen im Folgenden aufgeführt.

• Das Produkt besitzt folgende Zertifizierungen

## 2.3 URLs bzw. Online-Verfügbarkeit

Die Prüfung bezieht sich auf ein Prüfobjekt, welches den Nutzern Zugriff auf Dienste im E-Government-Bereich anbietet und besitzt dementsprechend Onlineschnittstellen, die bei der Prüfung zu berücksichtigen sind. Im Folgenden sind sämtliche URLs angeben, welche dabei benutzt werden.

• Das Produkt steht unter folgenden URLs zur Verfügung

<!-- page: 7 -->

## 2.4 Angestrebtes Vertrauensniveau

Bitte legen Sie fest, für welches Vertrauensniveau Sie eine Prüfung Ihres Verfahrens anvisieren. Ohne Angaben kann das höchstmögliche Vertrauensniveau in der Prüfung ermittelt werden. Dies kann allerdings erheblichen zeitlichen und organisatorischen Zusatzaufwand verursachen.

normal [ ]

substantiell [ ]

hoch [ ]

## 2.5 Auflistung der eingesetzten Protokolle

Bei einem Authentisierungsverfahren kommen meistens mehrere Protokolle zum Einsatz (z. B. TLS, SAML, Kerberos etc.). Um einen Überblick über die relevanten Protokolle zu geben, listen Sie bitte diese auf. Bitte ergänzen Sie nach Möglichkeit entsprechende Zusatzinformationen (z. B. SAML mit WebSSO-Profil).

• Das Produkt verwendet folgende Protokolle

## 2.6 Festlegung des Authentisierungsmittels

Falls Ihr Authentisierungsverfahren mehrere Authentisierungsmittel unterstützt (z. B. Benutzername/Passwort, Softwaretoken und Hardwaretoken), muss hier eine Festlegung getroffen werden, welches Mittel als Grundlage für die Bewertung gelten soll. Eine Feststellung des Sicherheitsniveaus bezieht sich dann genau auf dieses bestimmte Authentisierungsmittel. Sollten mehrere Authentisierungsmittel bewertet werden, so müssen separate Vertrauensniveaubewertungen durchgeführt werden.

• Die Vertrauensniveaubewertung bezieht sich auf folgendes Authentisierungsmittel

## 2.7 Anwendbarkeit der Module

Für die Feststellung des Vertrauensniveaus werden unterschiedliche Aspekte des Authentisierungsverfahrens betrachtet, die in mehrere spezifische Module unterteilt sind. Meistens sind nicht alle diese Aspekte auf ein bestimmtes Authentisierungsverfahren anwendbar. So ist z. B. das Modul zum Authentisierungsmittel Biometrie nur dann relevant, wenn Biometrie tatsächlich für die Authentisierung zum Einsatz kommt. Andernfalls muss dieses Modul ausgeblendet werden.

In diesem Abschnitt soll die Anwendbarkeit von spezifischen Modulen auf das Prüfobjekt beschrieben werden. Dabei soll klar ersichtlich sein, warum ein bestimmtes Modul anwendbar oder nicht anwendbar ist. Die nicht anwendbaren Module bleiben dann bei der Prüfung unberücksichtigt. Zu beachten ist, dass die generischen Anforderungen so definiert sind, dass sie grundsätzlich immer anwendbar sind. Die Entscheidung betrifft daher nur spezifische Module.

<!-- page: 8 -->

<table><tr><td>Modul</td><td>Anwendbarkeit</td><td>Begründung</td></tr><tr><td>Stellen</td><td></td><td></td></tr><tr><td>Authentisierungsmittel Besitz</td><td></td><td></td></tr><tr><td>Authentisierungsmittel Wissen</td><td></td><td></td></tr><tr><td>Authentisierungsmittel Biometrie</td><td></td><td></td></tr><tr><td>Multi-Faktor Authentisierung</td><td></td><td></td></tr><tr><td>Authentisierungsmittel eID</td><td></td><td></td></tr><tr><td>Authentisierungsmittel Softwaretoken</td><td></td><td></td></tr><tr><td>Authentisierungsmittel OTP</td><td></td><td></td></tr><tr><td>Authentisierungsmittel smsTAN</td><td></td><td></td></tr><tr><td>Reaktivierung</td><td></td><td></td></tr></table>

Tabelle 1: Anwendbarkeit von Modulen

# 2.8 Zeitraum der Prüfung

Die Prüfung fand vom TT.MM.JJJJ bis zum TT.MM.JJJJ statt.

# 2.9 Annahmen

Folgende Annahmen gelten für die in diesem Prüfbericht beschriebenen Ergebnisse.

<table><tr><td>ID</td><td>Annahme</td></tr><tr><td>A.1</td><td></td></tr></table>

<!-- page: 9 -->

# 3 Generischer Anforderungskatalog

Dieses Kapitel beinhaltet mechanismenübergreifende Anforderungen, welche für sämtliche Verfahren relevant sind.

## 3.1 Generische Anforderung G1: Identitätsprüfung nach [TR-03147]

Referenz: 3.2.1 Identitätsprüfung

Anforderung: Die Identitätsprüfung wurde gemäß den Anforderungen aus [TR-03147] bewertet.

Bewertung:

Begründung:

## 3.2 Generische Anforderung G2: Ausgabe nur an berechtigte Inhaber

Referenz: 3.2.2 Ausgabe der Authentisierungsmittel

Anforderung: Es muss sichergestellt werden, dass Authentisierungsmittel nur an den berechtigten Inhaber ausgegeben werden.

Bewertung:

Begründung:

## 3.3 Generische Anforderung G3: Explizite Aktivierung

Referenz: 3.2.2 Ausgabe der Authentisierungsmittel

Anforderung: Für das Vertrauensniveau hoch ist eine explizite Aktivierung der Authentisierungsmittel durch den Inhaber notwendig. Die Aktivierung muss so gestaltet sein, dass sie nur durch den berechtigten Inhaber erfolgt bzw. dieser zuverlässig eine unberechtigte Aktivierung erkennen kann.

Bewertung:

Begründung:

## 3.4 Generische Anforderung G4: Geschäftsbedingungen und Verhaltensregeln

Referenz: 3.2.3 Informationen für den Inhaber

Anforderung: Dem Inhaber der Authentisierungsmittel müssen in geeigneter Weise die Geschäftsbedingungen sowie notwendige Verhaltensregeln zum Umgang mit den Authentisierungsmitteln übermittelt werden.

Bewertung:

Begründung:

## 3.5 Generische Anforderung G5: Änderungen der Geschäftsbedingungen

Referenz: 3.2.3 Informationen für den Inhaber

<!-- page: 10 -->

Anforderung: Dem Inhaber der Authentisierungsmittel müssen in geeigneter Weise die Geschäftsbedingungen sowie notwendige Verhaltensregeln zum Umgang mit den Authentisierungsmitteln übermittelt werden. Wenn sich die Geschäftsbedingungen oder notwendigen Verhaltensregeln ändern, müssen alle betroffenen Stellen und insbesondere der Authentisierungsmittelinhaber geeignet über die Änderungen informiert werden.

Bewertung:

Begründung:

## 3.6 Generische Anforderung G6: Sicherheit des Authentisierungsprotokolls

Referenz: 3.3.2 Authentisierungsprotokoll

Anforderung: Das Authentisierungsprotokoll muss gegen Angreifer mit Angriffspotential gemäß Abschnitt 3.1 sicher sein.

Bewertung:

Begründung:

## 3.7 Generische Anforderung G7: Forward Secrecy

Referenz: 3.3.2 Authentisierungsprotokoll

Anforderung: Sofern für einen Mechanismus die Vertraulichkeit ein Sicherheitsziel ist, so sollen kryptographische Verfahren eingesetzt werden, die Vorwärtssicherheit (Forward Secrecy) bieten.

Bewertung:

Begründung:

## 3.8 Generische Anforderung G8: Dynamisches Authentisierungsprotokoll

Referenz: 3.3.2 Authentisierungsprotokoll

Anforderung: Für die Vertrauensniveaus substantiell und hoch muss das Authentisierungsprotokoll dynamisch sein, d.h. das Verfahren muss dazu geeignet sein nachzuweisen, dass sich die Authentisierungsmittel im Augenblick der Authentisierung unter Kontrolle des Inhabers befinden. Dieser Nachweis muss für jede Authentisierung neu erzeugt werden.

Bewertung:

Begründung:

## 3.9 Generische Anforderung G9: Sperrung

Referenz: 3.4 Rückruf/Sperrung, 3.4.1 Sperrung

Anforderung: Im Falle der Kompromittierung von Authentisierungsmitteln muss es dem Inhaber möglich sein, die Authentisierungsmittel zu sperren;

Für alle Vertrauensniveaus muss der Rückruf bzw. Sperrung von Authentisierungsmitteln durch den Inhaber möglich sein.

Bewertung:

Begründung:

<!-- page: 11 -->

# 3.10 Generische Anforderung G10: Übermittlung der Sperrmeldung

Referenz: 3.4.1 Sperrung

Anforderung: Die Möglichkeit zur Übermittlung der Sperrmeldung muss über öffentliche Kommunikationswege verfügbar sein und den Inhabern von Authentisierungsmitteln in geeigneter Weise bekannt gemacht werden.

Bewertung:

Begründung:

# 3.11 Generische Anforderung G11: Attributsänderung

Referenz: 3.4 Rückruf/Sperrung, 3.2.1 Identitätsprüfung

Anforderung: Ein Rückruf von Authentisierungsmitteln ist auch dann notwendig, wenn die authentisierten Identitätsattribute nicht mehr gültig sind (z. B. Namensänderung) oder der Inhaber nicht mehr zum Besitz berechtigt ist.

Sowohl für externe als auch interne Attribute muss festgelegt sein, inwiefern deren Gültigkeit erlischt, wenn sich die zugrunde liegende nachgewiesene Identität der Entität ändert.

Bewertung:

Begründung:

# 3.12 Generische Anforderung G12: Absicherung von Kommunikationsbeziehungen

Referenz: 3.6 Absicherung von Kommunikationsbeziehungen

Anforderung: Diverse Anforderungen aus Abschnitt 3.6 aus [TR-03107-1] „Absicherung von Kommunikationsbeziehungen“.

Für das Vertrauensniveau normal ist eine Absicherung der Kommunikation zwischen den beteiligten Stellen auf Transportebene ausreichend.

Für die Vertrauensniveaus substantiell und hoch ist eine Ende-zu-Ende-Beziehung zwischen den beteiligten Stellen notwendig.

Bewertung:

Begründung:

# 3.13 Generische Anforderung G13: Kryptographie

Referenz: 3.7 Kryptographie

Anforderung: Für verschiedene Mechanismen werden konkrete kryptographische Anforderungen in den verschiedenen Teilen der [TR-03116] festgelegt, die jeweils in den Beschreibungen der Mechanismen referenziert werden. Sofern die [TR-03116] für einen Mechanismus keine Vorgaben enthält, so sind die Anforderungen aus [TR-02102] einzuhalten.

Bewertung:

Begründung:

<!-- page: 12 -->

## 3.14 Generische Anforderung G14: Speicherung privater Schlüssel

Referenz: 3.7.1 Schlüsselspeicherung

Anforderung: Private kryptographische Schlüssel aller Entitäten eines Authentisierungssystems (einschließlich des Inhabers von Authentisierungsmitteln) müssen sicher, das heißt vertraulich, gespeichert werden. Dies setzt voraus, dass der private Schlüssel gegen Kopieren geschützt ist und die Verwendung des Schlüssels durch Unberechtigte verhindert wird.

Bewertung:

Begründung:

## 3.15 Generische Anforderung G15: Speicherung öffentlicher Schlüssel

Referenz: 3.7.1 Schlüsselspeicherung

Anforderung: [...] müssen öffentliche Schlüssel, die für die Authentifizierung genutzt werden, sicher, also gegen Manipulation geschützt, gespeichert werden.

Bewertung:

Begründung:

## 3.16 Generische Anforderung G16: Agilität

Referenz: 3.7.2 Agilität

Anforderung: Die kryptographischen Verfahren müssen so gestaltet sein, dass sie neuen kryptographischen Erkenntnissen angepasst werden können.

Bewertung:

Begründung:

## 3.17 Generische Anforderung G17: Nutzerumgebung

Referenz: 3.8 Anforderungen an die Nutzerumgebung

Anforderung: Es muss sichergestellt werden, dass die Mechanismen mit entsprechend den Empfehlungen [des BSI für Bürger zur Absicherung des lokalen Endgeräts] konfigurierten Rechnern verwendbar sind, Mechanismen dürfen keine Anforderungen stellen, die den Empfehlungen des BSI [für Bürger zur Absicherung des lokalen Endgeräts] widersprechen.

Bewertung:

Begründung:

## 3.18 Generische Anforderung G18: Eindeutige Inhaberidentifizierung

Referenz: 4 Authentisierungsverfahren

Anforderung: Authentisierungsverfahren müssen den Inhaber der Authentisierungsmittel gegenüber der Gegenstelle eindeutig identifizieren (üblicherweise durch die Registrierung einer eindeutigen Kennung des Authentisierungsmittels bei der Gegenstelle).

Bewertung:

Begründung:

<!-- page: 13 -->

## 3.19 Generische Anforderung G19: Geheimhaltung der Nutzerkennung

Referenz: 4 Authentisierungsverfahren

Anforderung: Das Authentisierungsverfahren muss einerseits diese Kennung der Gegenstelle gegenüber entsprechend der Anforderungen des jeweiligen Vertrauensniveaus nachweisen, Dritten darf die Kennung aus Datenschutzgründen aber nicht bekannt werden.

Bewertung:

Begründung:

## 3.20 Generische Anforderung G20: Dienstbindung an den Sitzungskontext

Referenz: 6.2.3 Bindung der Identifizierung an den Sitzungskontext

Anforderung: Als Bestandteil des Aufbaus eines Sitzungskontextes muss sichergestellt werden, dass die Identifizierungen des Dienstes an diese Sitzung gebunden werden. Dies umfasst, dass die Identität eindeutig einer bestimmten Session und nicht lediglich einem bestimmten Kommunikationsendpunkt zugeordnet werden muss und auch nur dort gültig sein darf. Für die Vertrauensniveaus substantiell/hoch muss diese Bindung über geeignete technische/kryptographische Mechanismen erfolgen, etwa kryptographisch sichere Session-Identifier/-Cookies.

Bewertung:

Begründung:

## 3.21 Generische Anforderung G21: Nutzerbindung an den Sitzungskontext

Referenz: 5.2.3 Bindung der Identifizierung an den Sitzungskontext

Anforderung: Die übertragene Identität muss an den Sitzungskontext gebunden werden. Dies bedeutet unter anderem, dass die Identität einer Person eindeutig einer bestimmten Session und nicht lediglich einem bestimmten Kommunikationsendpunkt zugeordnet werden muss und auch nur dort gültig sein darf. Für die Vertrauensniveaus substantiell/hoch muss diese Bindung über geeignete technische/kryptographische Mechanismen erfolgen.

Bewertung:

Begründung:

## 3.22 Generische Anforderung G22: Übermittlung der Identitätsattribute

Referenz: 5.2.4 Vertraulichkeit der Identitätsattribute

Anforderung: Es muss sichergestellt sein, dass Identitätsattribute erst nach erfolgter Freigabe durch die Person übermittelt werden.

Bewertung:

Begründung:

## 3.23 Generische Anforderung G23: Identifizierung des Dienstes

Referenz: 5.2.2 Identifizierung des Dienstanbieters, 5.2.4 Vertraulichkeit der Identitätsattribute

<!-- page: 14 -->

Anforderung: Eine vorhergehende Identifizierung des Dienstes (und damit verbunden der Aufbau einer sicheren Verbindung) ist Voraussetzung für die nachfolgenden Kriterien und muss daher mindestens mit dem angestrebten Vertrauensniveau der Identifizierung einer Person erfolgen;

Die Vertraulichkeit der Identitätsattribute einer Person setzt eine Identifizierung des empfangenden Dienstanbieters auf gleichem Vertrauensniveau wie die Identifizierung der Person voraus.

Bewertung:

Begründung:

## 3.24 Generische Anforderung G24: Multi-Faktor

Referenz: 3.3.1.4 Zwei-Faktor-Authentifizierung

Anforderung: Zur Erreichung des Vertrauensniveaus substantiell ist grundsätzlich die Nutzung von zwei Faktoren zur Absicherung der Authentisierungsmittel notwendig, die die alleinige Kontrolle des Nutzers über seine Authentisierungsmittel sicherstellen. Dabei müssen die beiden Faktoren unterschiedlichen Kategorien angehören.

Bewertung:

Begründung:

## 3.25 Generische Anforderung G25: Widerstandsfähigkeit des Authentisierungsmittels

Referenz: 3.3.1 Authentisierungsmittel

Anforderung: Die Authentisierungsmittel müssen so gestaltet werden, dass der berechtigte Inhaber sie gegen Missbrauch durch Dritte mit Angriffspotential gemäß Abschnitt 3.1 schützen kann.

Für Vertrauensniveau hoch müssen die Authentisierungsmittel gegen Duplizierung und Manipulation durch Angreifer mit hohem Angriffspotential (siehe Abschnitt 3.1) geschützt sein

Bewertung:

Begründung:

<!-- page: 15 -->

# 4 Prüfobjektspezifische Module

Dieses Kapitel beinhaltet diejenigen spezifischen Anforderungen aus [TR-03107-1], welche für das Prüfobjekt relevant sind.

## 4.1 Anforderungskatalog zu Stellen

### 4.1.1 Spezifische Anforderung S1: Stellen

Referenz: 3.5 Vertrauenswürdigkeit von Stellen

Anforderung: Bei den meisten Mechanismen übernehmen – neben dem Inhaber der Authentisierungsmittel und der vertrauenden Entität – weitere Stellen für die Sicherheit des Mechanismus relevante Aufgaben, zum Beispiel Enrolment, Identitätsprüfung und Ausgabe der Authentisierungsmittel (Abschnitt 3.2), Sicherung von Kommunikationsbeziehungen (Abschnitt 3.6) oder Speicherung von Daten. Auch Identitätsprovider sind Stellen in diesem Sinne.

Sämtliche Stellen müssen

- Behörden oder juristische Personen sein und rechtlich befugt sein, die jeweilige Aufgabe wahrzunehmen;

- für ihre jeweiligen wahrgenommen Aufgaben ein Regelwerk aufstellen und dieses einhalten;

- organisatorisch und technisch in der Lage sein, die Aufgaben auf Basis des Regelwerks wahrzunehmen;

- genügend Ressourcen für die Erfüllung der Aufgaben und ggf. die Übernahme der sich aus den Aufgaben ergebende Haftung haben; und

ein Informationssicherheitsmanagementsystem auf Basis etablierter Standards (z. B. IT-Grundschutz [BSI100-2] oder [ISO27001]) nutzen.

Bewertung:

Begründung:

## 4.2 Anforderungskatalog zum Authentisierungsmittel Besitz

### 4.2.1 Spezifische Anforderung B1: Ausgabe des Tokens

Referenz: 3.2.2 Ausgabe der Authentisierungsmittel

Anforderung: Die Ausgabe eines auf Besitz basierenden Sicherungsmittels muss so erfolgen, dass der berechtigte Inhaber nach Erhalt erkennen kann, ob das Sicherungsmittel unberechtigt benutzt wurde [...]

Bewertung:

Begründung:

### 4.2.2 Spezifische Anforderung B2: Anforderungen an den Token

Referenz: 3.3.1 Authentisierungsmittel

Anforderung: Anforderungen aus Tabelle 3 in [TR-03107-1]: Eigenschaften von Authentisierungsfaktoren

Bewertung:

Begründung:

<!-- page: 16 -->

## 4.2.3 Spezifische Anforderung B3: Besondere Anforderungen für das Vertrauensniveau „hoch“

Referenz: 3.3.1.1 Besitz

Anforderung: Für das Vertrauensniveau hoch muss der Token auch gegen Veränderung (Manipulation) durch Angreifer mit hohem Angriffspotential geschützt sein. Darüber hinaus muss der Inhaber sicherstellen können, dass der Besitztoken nur für eine intendierte Authentisierung aktiviert wird.

Bewertung:

Begründung:

## 4.3 Anforderungskatalog zum Authentisierungsmittel Wissen

## 4.3.1 Spezifische Anforderung W1: Ausgabe des Wissens

Referenz: 3.2.2 Ausgabe der Authentisierungsmittel

Anforderung: Die Ausgabe von wissensbasierten Sicherungsmitteln muss so erfolgen, dass der Inhaber unberechtigte Kenntnisnahme erkennen kann (Unversehrtheit des „PIN-Briefes“)

Bewertung:

Begründung:

## 4.3.2 Spezifische Anforderung W2: Anforderungen an das Wissen

Referenz: 3.3.1 Authentisierungsmittel

Anforderung: Anforderungen aus Tabelle 3 in [TR-03107-1]: Eigenschaften von Authentisierungsfaktoren

Bewertung:

Begründung:

## 4.3.3 Spezifische Anforderung W3: Passwortgebrauch

Referenz: 3.3.1.2 Wissen

Anforderung: Bei Nutzung von Wissen als alleinigem Sicherungsfaktor sind die Anforderungen aus Maßnahme M 2.11 „Regelung des Passwortgebrauchs“ der IT-Grundschutz-Kataloge des BSI (siehe [BSI-GS]) einzuhalten.

Bewertung:

Begründung:

## 4.3.4 Spezifische Anforderung W4: Passwortentropie

Referenz: 3.3.1.2 Wissen

Anforderung: Bei Verwendung eines Fehlbedienungszählers, der maximal drei Versuche, eine PIN zu raten zu-lässt, sollte eine PIN mindestens 4 (Vertrauensniveau normal), 5 (Vertrauensniveau substantiell) bzw. 6 (Vertrauensniveau hoch) dezimale Stellen haben (vgl. [AIS 20/31]).

Bewertung:

Begründung:

<!-- page: 17 -->

# 4.4 Anforderungskatalog zum Authentisierungsmittel Biometrie

## 4.4.1 Spezifische Anforderung Bio1: Anforderungen an die Biometrie

Referenz: 3.3.1 Authentisierungsmittel

Anforderung: Anforderungen aus Tabelle 3 in [TR-03107-1]: Eigenschaften von Authentisierungsfaktoren

Bewertung:

Begründung:

## 4.4.2 Spezifische Anforderung Bio2: Sicherheit Biometrie

Referenz: 3.3.1.3 Biometrie

Anforderung: Die Erfolgswahrscheinlichkeit für eine Überwindung der biometrischen Erkennung, ausgedrückt durch False Acceptance Rate, darf nicht wesentlich schlechter als die entsprechenden Vorgaben für den Sicherungsfaktor Wissen sein.

Bewertung:

Begründung:

# 4.5 Anforderungskatalog zu Multi-Faktor Authentisierung

## 4.5.1 Spezifische Anforderung MF1: Verknüpfung Sicherungsfaktoren

Referenz: 3.3.1.2 Wissen

Anforderung: Bei Nutzung von Wissen in Kombination mit Besitz müssen beide Sicherungsfaktoren miteinander verknüpft sein, zum Beispiel die Benutzung einer PIN zur Freischaltung einer Chipkarte.

Bewertung:

Begründung:

## 4.5.2 Spezifische Anforderung MF2: Fehlschlagen eines Faktors

Referenz: 3.3.1.4 Zwei-Faktor-Authentisierung

Anforderung: [...] darf ein Angreifer das Fehlschlagen eines Authentisierungsversuchs nicht einem einzelnen Authentisierungsfaktor zuordnen können.

Bewertung:

Begründung:

## 4.5.3 Spezifische Anforderung MF3: Resistenz beider Faktoren

Referenz: 3.3.1.4 Zwei-Faktor-Authentisierung

Anforderung: [...] dürfen nicht beide Faktoren gemeinsam durch einen einzelnen Angriff auf die Nutzerumgebung angreifbar sein.

Bewertung:

Begründung:

<!-- page: 18 -->

# 4.5.4 Spezifische Anforderung MF4: Ausgabe über getrennte Übermittlungswege

Referenz: 3.2.2 Ausgabe der Authentisierungsmittel

Anforderung: Die Ausgabe für die Vertrauensniveaus substantiell/hoch muss so erfolgen, dass die beiden Sicherungsfaktoren [...] auf verschiedenen Übermittlungswegen ausgegeben werden. Diese Anforderung kann auch dadurch erfüllt werden, in dem die beiden Faktoren zeitlich getrennt auf gleichem Wege übermittelt werden, sofern sichergestellt ist, dass der erste Faktor den Inhaber erreicht hat, bevor der zweite übermittelt wird.

Bewertung:

Begründung:

# 4.6 Anforderungskatalog zum Authentisierungsmittel eID

## 4.6.1 Spezifische Anforderung eID1: eID-Funktion

Referenz: 4.1 Elektronischer Identitätsnachweis

Anforderung: Der elektronische Identitätsnachweis [...] ist für die Authentisierung auf hohem Vertrauensniveau geeignet. Dies gilt auch bei Einsatz des Pseudonyms (dienste- und kartenspezifische Kennung).

Bewertung:

Begründung:

# 4.7 Anforderungskatalog zum Authentisierungsmittel Softwaretoken

## 4.7.1 Spezifische Anforderung SW1: Schlüsselspeicherung

Referenz: 4.2 Kryptographische Token

Anforderung: Es gelten die Anforderungen aus Abschnitt 3.7 [„Kryptographie“]. Die privaten kryptographischen Schlüssel dürfen nicht außerhalb des Tokens vorliegen (kein Key-Backup oder Key-Escrow).

Bewertung:

Begründung:

## 4.7.2 Spezifische Anforderung SW2: Erzeugung und Löschung der Schlüssel

Referenz: 4.2 Kryptographische Token

Anforderung: Sofern Schlüssel außerhalb des Tokens erzeugt werden, so muss dies in einer sicheren Umgebung erfolgen und die außerhalb des Tokens vorliegenden privaten Schlüssel vor Auslieferung des Tokens gelöscht werden.

Bewertung:

Begründung:

# 4.8 Anforderungskatalog zum Authentisierungsmittel OTP

## 4.8.1 Spezifische Anforderung OTP1: TANs

Referenz: 4.3 One Time Passwords

Anforderung: Diverse Anforderungen aus Abschnitt 4.3 von [TR-03107-1]

<!-- page: 19 -->

Das Vertrauensniveau hoch kann grundsätzlich nur mit TAN-Verfahren erreicht werden, bei denen wesentliche Vorgangsdaten in die Erzeugung der TAN eingehen und dem Nutzer unabhängig von der primären Verbindung zwischen Bürger und vertrauenden Entität angezeigt werden.

Bewertung:

Begründung:

## 4.8.2 Spezifische Anforderung OTP2: TAN-Generatoren

Referenz: 4.3.4 TAN-Generatoren

Anforderung: Der TAN-Generator muss individuell sein, d. h. Generatoren unterschiedlicher Inhaber sind nicht gegeneinander austauschbar;

Der Generator (Faktor Besitz, z. B. eine Chipkarte) ist zur Erzeugung der TAN durch eine PIN oder Ähnliches (Faktor Wissen) geschützt.

Bewertung:

Begründung:

# 4.9 Anforderungskatalog zum Authentisierungsmittel smsTAN

## 4.9.1 Spezifische Anforderung sms1: Registrierung der SIM

Referenz: 4.3.2 smsTAN

Anforderung: Die Registrierung der SIM-Karte (bzw. genauer der Telefonnummer) auf das Konto des Bürgers bei der Behörde erfolgt in Verbindung mit einer Identifizierung des Bürgers mindestens auf Vertrauensniveau substantiell [...].

Bewertung:

Begründung:

## 4.9.2 Spezifische Anforderung sms2: Displaysperre

Referenz: 4.3.2 smsTAN

Anforderung: Das smsTAN-Verfahren bildet eine Zwei-Faktor-Authentisierung über die Telefonnummer (Faktor Besitz) und den Zugangscode (PIN, Geste – Faktor Wissen) des Mobiltelefons. Daher darf das Verfahren nur mit Mobiltelefonen benutzt werden, die einen eingeschalteten und wirksamen Mechanismus zur Zugangssperre haben. Alternativ kann die smsTAN in Verbindung mit einem anderen wissensbasierten Faktor eingesetzt werden, wobei Abschnitt 3.3.1.4 zu beachten ist.

Bewertung:

Begründung:

## 4.9.3 Spezifische Anforderung sms3: Getrennter Kanal

Referenz: 4.3.2 smsTAN

Anforderung: Die primäre Verbindung zwischen Bürger und Behörde (d.h. die eigentliche Transaktion) erfolgt nicht über das Mobiltelefon, sondern über ein separates Endgerät und ein anderes Netzwerk.

Bewertung:

Begründung:

<!-- page: 20 -->

# 4.10 Anforderungskatalog zur Reaktivierung

## 4.10.1 Spezifische Anforderung R1: Identifizierung

Referenz: 3.4.2 Reaktivierung

Anforderung: Für eine Rücknahme einer Sperrung – sofern vom System unterstützt – muss eine Identifizierung des Inhabers eines Authentisierungsmittels mindestens auf dem Vertrauensniveau des Authentisierungssystems erfolgen.

Bewertung:

Begründung:

## 4.10.2 Spezifische Anforderung R2: Kompromittierung

Referenz: 3.4.2 Reaktivierung

Anforderung: Es muss sichergestellt sein, dass die Sicherheit der Authentisierungsmittel nicht kompromittiert wurde.

Bewertung:

Begründung:

<!-- page: 21 -->

# 5 Ergebnis der Prüfung

Dieses Kapitel beinhaltet das Ergebnis der Prüfung sowie etwaige Anmerkungen und Auflagen, welche bei der Bewertung zu beachten sind. Die Bewertung ist anhand einer Zusammenfassung aller Teilbewertungen vorzunehmen.

## 5.1 Vertrauensniveau des Prüfobjekts

Das Prüfobjekt hat folgendes Vertrauensniveau erreicht: ____

## 5.2 Begründung

Das Vertrauensniveau wird wie folgt begründet: ____

<!-- page: 22 -->

# 6 Informationen zu den Prüfern

Die Prüfung wurde durch die im Folgenden benannten Prüfer durchgeführt. Diese bestätigen durch ihre Unterschrift die Richtigkeit der im Dokument festgehaltenen Angaben.

## 1. Prüfer

Name:

Vorname:

Anschrift:

Unterschrift: ____

## 2. Prüfer

Name:

Vorname:

Anschrift:

Unterschrift: ____

<!-- page: 23 -->

# 7 Anhang

## 7.1 Fragebogen zur allgemeinen Beschreibung des Authentisierungsverfahrens

Dieser Prüfbericht bezieht sich auf eine konkrete Ausprägung des analysierten Authentisierungsverfahrens (nachfolgend Prüfobjekt). Dies bedeutet, dass das Ergebnis einen eindeutigen Bezug zu einem bestimmten Authentisierungsverfahren in einer bestimmten Konfiguration mitsamt dem zugehörigen E-Government-Onlinedienst hat. Insbesondere sind die Ergebnisse nicht notwendigerweise auf anderen Ausprägungen des Verfahrens, z. B. andere Versionsnummern oder Konfigurationen, übertragbar.

In diesem Fragebogen soll Ihr Authentisierungsverfahren eindeutig identifiziert werden. Die korrekte und ausführliche Beantwortung der Fragen ist essentiell, um weitere Nachfragen zu vermeiden. Um die Prüfung schnellstmöglich durchführen zu können, sollten Sie einen konkreten Ansprechpartner benennen, der für eine korrekte und zeitnahe Beantwortung der Fragen während der Prüfung zur Verfügung steht.

### 7.1.1 Allgemeine Angaben

Zur Prüfung wird folgendes Authentisierungsverfahren angemeldet:

• Angaben zum Verfahrensbetreiber

• Kontaktdaten des technischen Ansprechpartners

• Name und Versionsnummer des Prüfobjekts (falls zutreffend)

- Falls das Prüfobjekt aus mehreren Komponenten besteht, listen Sie bitte alle verwendeten Module hier auf

### 7.1.2 Zertifizierungen

Falls das Prüfobjekt oder von diesem verwendete Bestandteile bereits zertifiziert wurden (Pentests, ISO, etc.), tragen Sie diese bitte im Folgendem ein. Fügen Sie Ihrer Antwort bitte die entsprechenden Nachweise bei.

• Das Produkt besitzt folgende Zertifizierungen

<!-- page: 24 -->

## 7.1.3 URLs bzw. Online-Verfügbarkeit

Die Prüfung bezieht sich auf ein Prüfobjekt, welches den Nutzern Zugriff auf Dienste im E-Government-Bereich anbietet und besitzt dementsprechend Onlineschnittstellen, die bei der Prüfung zu berücksichtigen sind. Bitte geben Sie sämtliche verwendeten URLs hier an. Falls es bei der Authentisierung zur Kommunikation mit externen Serverbetreibern kommt, geben sie bitte jeweils auch den jeweiligen Kommunikationspartner an. Beispiel: https://egov.meindienst.de (Adresse für Nutzer), https://oauth.dienstleister.de (Adresse des Authentisierungsfaktors x)

• Das Produkt steht unter folgenden URLs zur Verfügung

## 7.1.4 Allgemeine Beschreibung des Prüfobjekts

Bitte liefern Sie eine Übersicht über das Prüfobjekt und seine Komponenten. Hierbei ist, neben einer textuellen Beschreibung, auch ein Ablaufdiagramm der drei Funktionen Enrolment, Authentisierung und Revo- zierung wichtig. Welche Mechanismen gemäß [TR-03107-1] werden dabei genutzt? Welche Authentisierungsfaktoren kommen in Ihrem Authentisierungsverfahren zum Einsatz?

## 7.1.5 Angestrebtes Vertrauensniveau

Bitte legen Sie fest, für welches Vertrauensniveau Sie eine Prüfung Ihres Verfahrens anvisieren. Ohne Angaben kann das höchstmögliche Vertrauensniveau in der Prüfung ermittelt werden. Dies kann allerdings erheblichen zeitlichen und organisatorischen Zusatzaufwand verursachen.

normal [ ]

substantiell [ ]

hoch [ ]

## 7.1.6 Auflistung der eingesetzten Protokolle

Bei einem Authentisierungsverfahren kommen meistens mehrere Protokolle zum Einsatz (z. B. TLS, SAML, Kerberos etc.). Um einen Überblick über die relevanten Protokolle zu geben, listen Sie bitte diese auf. Bitte ergänzen Sie nach Möglichkeit entsprechende Zusatzinformationen (z. B. SAML mit WebSSO-Profil).

• Das Produkt verwendet folgende Protokolle

<!-- page: 25 -->

## 7.1.7 Festlegung des Authentisierungsmittels

Falls Ihr Authentisierungsverfahren mehrere Authentisierungsmittel unterstützt (z. B. Benutzername/Passwort, Softwaretoken und Hardwaretoken), muss hier eine Festlegung getroffen werden, welches Mittel als Grundlage für die Bewertung gelten soll. Eine Feststellung des Sicherheitsniveaus bezieht sich dann genau auf dieses bestimmte Authentisierungsmittel. Sollten mehrere Authentisierungsmittel bewertet werden, so müssen separate Vertrauensniveaubewertungen durchgeführt werden.

• Die Vertrauensniveaubewertung bezieht sich auf folgendes Authentisierungsmittel

## 7.1.8 Nutzung von externen Stellen

Die [TR-03107-1] berücksichtigt neben dem Inhaber des Authentisierungsmittels und der vertrauenden Entität auch weitere externe Stellen, die z. B. für Enrolment, Identitätsprüfung, Ausgabe der Authentisierungsmittel, Sicherung von Kommunikationsbeziehungen oder Speicherung von Daten zuständig sein können. Diese Stellen müssen vom Hersteller identifiziert und benannt werden. Im weiteren Verlauf der Vertrauensniveaufeststellung werden hierzu gesonderte Fragen gestellt.

Bitte benennen Sie daher hier alle Stellen, die im Sinne der [TR-03107-1] relevant sind.

## 7.1.9 Reaktivierung

Die [TR-03107-1] stellt besondere Anforderungen an die Rücknahme einer Sperrung. Sollte eine Rücknahme möglich sein, werden auch entsprechende Fragen für die Bewertung gestellt. Geben Sie bitte an, ob eine Reaktivierung in Ihrem Produkt vorgesehen ist.

Reaktivierung ist vorgesehen [ ]

Reaktivierung ist nicht vorgesehen [ ]

## 7.2 Prüfobjektbezogener Fragenkatalog

Die Bewertung wird anhand der folgenden Fragen vorgenommen.

## 7.2.1 Generische Fragen

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>G1</td><td>Liegt für die Identitätsprüfung eine Bewertung gemäß [TR-03147] vor? Wie lautet ggf. das Endergebnis dieser Bewertung?</td></tr><tr><td>3.1</td><td></td></tr><tr><td>G2</td><td>Mit welchen Verfahren wird sichergestellt, dass verwendete Authentisierungsmittel nur an die dafür berechtigten Nutzer ausgegeben werden?</td></tr><tr><td>3.2</td><td>Falls keine Ausgabe des Authentisierungsmittels seitens des Prüflings erfolgt, sondern stattdessen ein beim Benutzer bereits vorhandenes Authentisierungsmittel verwendet wird, wie erfolgt die Bindung des Authentisierungsmittels an den Nutzer?</td></tr><tr><td>G3</td><td>Nur relevant, falls das Vertrauensniveau hoch angestrebt wird</td></tr><tr><td>3.3</td><td>Ist eine explizite Aktivierung eines oder mehrerer der Authentisierungsmittel erforderlich? Falls ja, wie ist diese Aktivierung jeweils ausgestaltet?</td></tr></table>

<!-- page: 26 -->

<table><tr><td></td><td></td></tr><tr><td>G4</td><td>Wie werden dem Authentisierungsmittelinhaber Geschäftsbedingungen sowie notwendige Verhaltensregeln zum Umgang mit den Authentisierungsmitteln übermittelt?</td></tr><tr><td>3.4</td><td></td></tr><tr><td>G5</td><td>Wie werden alle betroffenen Stellen und Authentisierungsmittelinhaber über Änderungen im Umgang mit den Authentisierungsmitteln oder notwendigen Verhaltensregeln informiert? Bitte benennen Sie dabei insbesondere, ob die Benachrichtigung aktiv erfolgt, oder die Stellen sich selbst regelmäßig informieren müssen.</td></tr><tr><td>3.5</td><td></td></tr><tr><td>G6</td><td>Gegen welches Angriffspotential (enhanced-basic, moderate oder high gemäß [CC] / [CEM]) ist das eingesetzte Authentisierungsprotokoll geschützt? Wurden für kryptographische Verfahren entsprechende Sicherheitsbeweise durchgeführt?</td></tr><tr><td>3.6</td><td></td></tr><tr><td></td><td>Wenn keine Nachweise zum Schutzniveau vorliegen, muss eine Beschreibung des Authentisierungsprotokolls zur Verfügung gestellt werden. Diese soll ausreichend detailliert sein, damit der Prüfer eine Einschätzung selbstständig vornehmen kann. Z. B. können hierfür weitere Dokumente angegeben werden, die das Authentisierungsprotokoll technisch beschreiben. Sollten zudem noch Sicherheitsbeweise existieren, so sollen diese ebenfalls angegeben werden.</td></tr><tr><td>G7</td><td>Welche der eingesetzten Mechanismen / Protokolle verwenden Forward Secrecy? Legen Sie ggf. dar, ob Forward Secrecy garantiert oder nur optional ist.</td></tr><tr><td>3.7</td><td></td></tr><tr><td>G8</td><td>Nur relevant, falls Vertrauensniveau substantiell oder hoch angestrebt wird</td></tr><tr><td>3.8</td><td>Wie kann das von Ihnen eingesetzte Authentisierungsprotokoll nachweisen, dass sich die Authentisierungsmittel im Augenblick der Authentisierung unter Kontrolle des Nutzers befinden? Wird dieser Nachweis für jede Authentisierung neu erzeugt?</td></tr><tr><td></td><td></td></tr><tr><td>G9</td><td>Wie kann ein Nutzer sein Authentisierungsmittel bei Bedarf (z. B. im Falle der Kompromittierung oder Verlust) sperren? Bitte machen Sie eine genaue Angabe zu allen vorgesehenen Sperrmöglichkeiten. Ist für die Sperrung das Authentisierungsmittel erforderlich (z. B. für das Anmelden am Self-Service)?</td></tr><tr><td></td><td></td></tr><tr><td></td><td>Wie viel Zeit wird für eine effektive Sperrung eines Authentisierungsmittels nach der Sperrmeldung durch den Nutzer maximal benötigt? Nach [TR-03107-1], „eine Sperrung ist effektiv zu dem Zeitpunkt, an dem die Sperrinformation für vertrauende Entitäten zur Verfügung steht.“</td></tr><tr><td></td><td></td></tr><tr><td></td><td>Bitte wählen Sie, zu welchen Zeiten die Sperrung durch den Nutzer möglich ist:• [ ] während der üblichen Geschäftszeiten (bitte Zeiten angeben)• [ ] jederzeit• [ ] jederzeit und allgemein bekannt (z. B. unmittelbar auf der Online-Präsenz des Dienstes ersichtlich)</td></tr></table>

<!-- page: 27 -->

<table><tr><td>G10</td><td>Wie werden die Möglichkeiten zur Übermittlung der Sperrmeldung den Nutzern von Authentisierungsmitteln bekannt gemacht? Mit Hilfe von welchen öffentlichen Kommunikationswegen werden die Sperrmöglichkeiten bekannt gemacht?</td></tr><tr><td>3.10</td><td></td></tr><tr><td>G11</td><td>Wie erlangt der Vertrauensdienst Kenntnis davon, dass der Nutzer nicht mehr zum Besitz des Authentisierungsmittels berechtigt ist oder sich seine relevanten / authentisierten Identitätsattribute ändern?</td></tr><tr><td>3.11</td><td></td></tr><tr><td></td><td>Welche Identitätsattribute werden zu einer Identität erfasst? Bitte geben Sie eine Liste mit allen durch den Dienst erfassten Identitätsattribute und markieren Sie dabei, welche davon den minimalen konstanten Datensatz für eine Identität darstellen.</td></tr><tr><td></td><td>Was passiert, wenn sich mindestens eines der Identitätsattribute ändert, das zum minimalen konstanten Datensatz gehört?</td></tr><tr><td>G12</td><td>Wie ist die Kommunikation zwischen den beteiligten Stellen gesichert? Bitte die Protokolle benennen, z. B. TLS mit oder ohne Client-Authentisierung</td></tr><tr><td>3.12</td><td></td></tr><tr><td>G13</td><td>Erläutern Sie die kryptographischen Mechanismen, Algorithmen, Schlüssellängen, Cipher Suites etc., die Sie einsetzen. Listen Sie diese nach Schnittstellen (URL angeben) bzw. Kommunikationsbeziehungen und auf allen Ebenen (Transport/Inhalt) eingesetzten kryptografischen Mechanismen gegliedert auf. Sofern die Verfahren gemäß Technischen Richtlinien des BSI formuliert sind, geben Sie diese zusätzlich an und schlüsseln Sie die Algorithmen in vergleichbarer Weise auf.</td></tr><tr><td></td><td></td></tr><tr><td>G14</td><td>Wie werden die privaten kryptographischen Schlüssel aller Entitäten gespeichert? Benennen Sie hierbei insbesondere auch die relevanten Zertifizierungen der verwendeten Komponenten.</td></tr><tr><td>3.14</td><td></td></tr><tr><td></td><td>Wie wird sichergestellt, dass Auslesen, Kopieren oder unberechtigtes Nutzen von privaten Schlüsseln nicht möglich ist?</td></tr><tr><td></td><td></td></tr><tr><td></td><td>Werden einzelne, zur Aufbewahrung privater Schlüssel genutzte Komponenten in geschützten Umgebungen (entsprechend [ISO27001]) betrieben? Falls ja, geben Sie bitte an, welche Komponenten dies sind und in welcher Umgebung sich diese jeweils befinden.</td></tr><tr><td></td><td></td></tr><tr><td>G15</td><td>Wie werden die öffentlichen Schlüssel, die für die Authentifizierung genutzt werden, gegen Manipulation geschützt? Benennen Sie hierbei insbesondere auch die relevanten Zertifizierungen der zur Aufbewahrung genutzten Komponenten.</td></tr><tr><td>3.15</td><td></td></tr></table>

<!-- page: 28 -->

<table><tr><td></td><td>Werden einzelne, zur Aufbewahrung öffentlicher Schlüssel genutzte Komponenten in geschützten Umgebungen (entsprechend [ISO27001]) betrieben? Falls ja, geben Sie bitte an welche Komponenten dies sind und in welcher Umgebung sich diese jeweils befinden.</td></tr><tr><td></td><td></td></tr><tr><td>G16</td><td>Bitte beschreiben Sie in wie fern Ihr Authentisierungsverfahren modularisiert und konfigurierbar ist, sodass die kryptographischen Verfahren neuen kryptographischen Erkenntnissen angepasst werden können (z. B. Austausch von Schlüsseln, Austausch kryptographischer Primitiven und die Erhöhung von Schlüssellängen)? Bitte listen Sie auf, welche Parameter genau angepasst werden können (TLS Version, Cipher Suites, Elliptische Kurven, Hashalgorithmen, Schlüssellängen, xmlenc, xmldsig etc.). Sollten Sie externe Kryptografiebibliotheken einsetzen, listen Sie diese hier bitte auf.</td></tr><tr><td>G17</td><td>Gibt es spezielle Anforderungen an die Client-Systeme der Nutzer, welche Technischen Richtlinien oder Empfehlungen des BSI widersprechen (insbesondere den unter https://www.bsi-fuer-buerger.de/BSIFB/DE/Empfehlungen/empfehlungen_node.html bereitgestellten Empfehlungen)? Bitte benennen Sie sämtliche notwendige Abweichungen. Benennen Sie bitte weiterhin, welche Empfehlungen des BSI dabei berücksichtigt wurden (z. B. aktive Firewall, aktueller Virusscanner, letzte Sicherheitsupdates etc.)</td></tr><tr><td></td><td></td></tr><tr><td>G18</td><td>Wird der Inhaber des Authentisierungsmittels gegenüber dem Diensteanbieter eindeutig identifiziert? Falls ja, wie ist die Eindeutigkeit sichergestellt?</td></tr><tr><td>3.18</td><td></td></tr><tr><td></td><td></td></tr><tr><td>G19</td><td>Falls bei Ihrem Verfahren eine eindeutige Kennung verwendet wird, wie wird diese geschützt, so-dass diese gegenüber Dritten nicht zugänglich ist?</td></tr><tr><td>3.19</td><td></td></tr><tr><td>G20</td><td>Wie wird sichergestellt, dass die Identifizierungen des Dienstes eindeutig einer bestimmten Session zugeordnet werden und auch nur dort gültig sind? Über welche organisatorische/technische/kryptographische Mechanismen findet die Bindung statt? Beschreiben Sie diese (inklusive Algorithmen, Schlüssellängen etc.).</td></tr><tr><td></td><td></td></tr><tr><td>G21</td><td>Wie findet die Bindung der übertragenen Identität bzw. eines vorangegangenen Identifizierungs-prozesses an den Sitzungskontext statt? Wird die Identität einer Person eindeutig einer bestimmten Session zugeordnet? Wie wird sichergestellt, dass sie auch nur dort gültig ist? Über welche techni-sche/kryptographische Mechanismen findet die Bindung statt? Beschreiben Sie diese (inklusive Al-gorithmen, Schlüssellängen etc.).</td></tr><tr><td></td><td></td></tr><tr><td>G22</td><td>Nur relevant, falls datenschutzrechtlich relevante ID-Attribute übertragen werden.</td></tr><tr><td>3.22</td><td>Wie wird sichergestellt, dass Identitätsattribute erst nach erfolgter Freigabe durch den Nutzer über-mittelt werden?</td></tr></table>

<!-- page: 29 -->

<table><tr><td></td><td></td></tr><tr><td rowspan="2"></td><td></td></tr><tr><td></td></tr><tr><td>G23</td><td>Wie erfolgt eine Identifizierung des Dienstes gegenüber dem Nutzer bevor sich dieser authentisiert?</td></tr><tr><td>3.23</td><td></td></tr><tr><td>G25</td><td>Gegen welches Angriffspotential (enhanced-basic, moderate oder high gemäß [CC] / [CEM]) sind die eingesetzten Authentisierungsmittel geschützt? Bitte für jedes zum Einsatz kommende Authentisierungsmittel benennen und begründen.</td></tr><tr><td>3.25</td><td></td></tr></table>

Tabelle 2: Generische Fragen

<!-- page: 30 -->

# 7.2.2 Fragen zu Stellen

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>S1</td><td>Bitte benennen Sie alle weiteren Stellen, die mit folgenden Aufgaben in Ihrem Authentisierungsverfahren betraut sind:</td></tr><tr><td>4.1.1</td><td>EnrolmentIdentitätsprüfungAusgabe der AuthentisierungsmittelSicherung von KommunikationsbeziehungenSpeicherung von DatenAndere relevanten StellenBitte beachten Sie, dass für die Beantwortung dieser Frage nur externe Stellen relevant sind, also solche, die nicht dem Vertrauensdienstanbieter selbst angehören.</td></tr><tr><td>ID</td><td>Stelle</td></tr><tr><td>1</td><td></td></tr></table>

<!-- page: 31 -->

Bitte für jede der genannten Stellen, für welche die jeweilige Aussage zutrifft, die ihr zugeordnete ID eintragen:

• Die Stelle ist eine Behörde oder juristische Person

• Die Stelle ist rechtlich befugt, ihre Aufgabe wahrzunehmen

- Die Stelle stellt für ihre Aufgabe ein Regelwerk auf und hält dieses ein. Bitte benennen Sie das Dokument und die aktuell gültige Versionsnummer. Besteht seitens der Stelle die Möglichkeit, dem Prüfer Einsicht in das Dokument zu gewähren (ggf. in gekürzter Form)?

• Die Stelle ist organisatorisch und technisch in der Lage, ihre Aufgaben auf Basis des Regelwerks wahrzunehmen

- Sämtliche anwendbare Technischen Richtlinien des BSI und relevante Standards werden durch die Stelle eingehalten. Dies betrifft insbesondere die Einhaltung der Vorgaben von [TR-02102] / [TR-03116] sowie die anwendbaren Module des IT-Grundschutzes

• Die Stelle hat genügend Ressourcen für die Erfüllung ihrer Aufgaben und ggf. für die Übernahme der sich aus den Aufgaben ergebender Haftung

• Die Stelle greift zur Erfüllung Ihrer Aufgaben auf externe Dritte zurück. Sind diese Dritten dem eigentlichen Dienst bekannt und erreichen sie mindestens das gleiche Vertrauensniveau?

- Die Stelle ist gemäß IT-Grundschutz [BSI100-2] oder [ISO27001] zertifiziert. Die Zertifizierung erstreckt sich über sämtliche für die Tätigkeit in Ihrem Authentisierungsverfahren relevanten Systeme und Komponenten

- Falls die Stelle nicht selbst eine Behörde ist: ist sie behördlich für die wahrgenommene Aufgabe nach geltenden Gesetzen / Prozessen anerkannt? Durch welche Behörde?

Tabelle 3: Fragen zu Stellen

<!-- page: 32 -->

# 7.2.3 Fragen zum Authentisierungsmittel Besitz

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>B1</td><td>Wie kann der berechtigte Inhaber nach Erhalt erkennen, ob das Sicherungsmittel unberechtigt benutzt wurde?</td></tr><tr><td>4.2.1</td><td></td></tr><tr><td>B2</td><td>Nicht relevant für Softwaretoken</td></tr><tr><td rowspan="9">4.2.2</td><td>Wie wird die Einmaligkeit und Nicht-Kopierbarkeit des Besitzes sichergestellt?</td></tr><tr><td>Wie wird der Inhaber darauf hingewiesen, dass er den Besitz nicht weitergeben darf?</td></tr><tr><td>Nicht relevant für Softwaretoken</td></tr><tr><td>Wie wird verifiziert, ob der Besitz unter physischer Kontrolle des Inhabers ist?</td></tr><tr><td>Wie wird der Inhaber darauf hingewiesen, dass der Besitz nur zur Authentisierung genutzt werden darf?</td></tr><tr><td>Wie wird ein Verlust des Besitzes erkannt?</td></tr><tr><td>Ist eine Missbrauchserkennung realisiert? Falls ja: wie?</td></tr><tr><td>Ist eine Sperrung über ein eindeutiges Merkmal des Besitzes möglich? Falls ja: wie?</td></tr><tr><td>Ist die Ausstellung eines neuen Besitztokens als Ersatz für ein gesperrtes Authentisierungsmittel möglich?</td></tr><tr><td>B3</td><td>Nur relevant, falls das Vertrauensniveau hoch angestrebt wird</td></tr><tr><td rowspan="2">4.2.3</td><td>Wie kann der Inhaber des Authentisierungsmittels sicherstellen, dass der Besitztoken nur für eine intendierte Authentisierung aktiviert wird?</td></tr><tr><td></td></tr></table>

Tabelle 4: Fragen zum Authentisierungsmittel Besitz

# 7.2.4 Fragen zum Authentisierungsmittel Wissen

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>W1</td><td>Wie kann der berechtigte Inhaber nach Erhalt erkennen, ob das Sicherungsmittel unberechtigt von einem Dritten eingesehen wurde?</td></tr><tr><td>4.3.1</td><td></td></tr></table>

<!-- page: 33 -->

<table><tr><td rowspan="3"></td><td>Wie werden diese Erkennungsmerkmale für eine unberechtigte Kenntnisnahme an den Inhaber kommuniziert?</td></tr><tr><td></td></tr><tr><td>Wie wird der Inhaber über die auf seiner Seite notwendigen Schritte hingewiesen, falls eine unberechtigte Kenntnisnahme des Wissens festgestellt wird?</td></tr><tr><td rowspan="11">W2 4.3.2</td><td>Wie wird sichergestellt, dass das Wissen nur dem Inhaber und ggf. der verifizierenden Entität bekannt ist?</td></tr><tr><td></td></tr><tr><td>Wird das Wissen zu irgendeinem Zeitpunkt ungesichert übertragen oder gespeichert?</td></tr><tr><td>Können die Mitarbeiter oder Dienstleister des Verfahrensbetreibers einen Zugriff auf ungesichertes Wissen erhalten?</td></tr><tr><td></td></tr><tr><td>Wie wird der Inhaber darauf hingewiesen, dass das Wissen nicht weitergegeben werden darf?</td></tr><tr><td></td></tr><tr><td>Wie wird der Inhaber darauf hingewiesen, dass das Wissen nur zur Authentisierung genutzt werden darf?</td></tr><tr><td></td></tr><tr><td>Wie wird der Inhaber darauf hingewiesen, dass der gleiche Wissens-Token nicht noch für andere Dienste verwendet werden darf?</td></tr><tr><td></td></tr><tr><td>Wird der Inhaber darauf hingewiesen, dass er den Wissens-Token nicht aufschreiben oder in der Cloud speichern soll? Gibt es besondere Ausnahmen, die erlauben, das Wissen aufzuschreiben?</td></tr><tr><td></td></tr><tr><td></td><td>Ist eine Missbrauchserkennung realisiert? Falls ja, wie?</td></tr><tr><td></td><td></td></tr><tr><td></td><td>Ist Sperren des zugehörigen Accounts (bei entfernter Verifikation durch Server) bzw. Besitzes (bei lokaler Verifikation durch Besitztoken) bei Missbrauchsverdacht möglich?</td></tr><tr><td></td><td></td></tr><tr><td></td><td>Ist Setzen eines neuen Passworts / einer neuen PIN als Ersatz für gesperrtes Passwort / PIN möglich?</td></tr><tr><td></td><td></td></tr><tr><td>W3</td><td>Diese Anforderung gilt nur für Passwort-basierte Sicherungsfaktoren.</td></tr><tr><td>4.3.3</td><td>Nur bei Nutzung von Wissen als alleinigem Sicherungsfaktor: Wie sind die Anforderungen aus Maßnahme M 2.11 „Regelung des Passwortgebrauchs“ der IT-Grundschutz-Kataloge des BSI (siehe [BSI-GS]) auf Diensteseite umgesetzt? Wie werden die durch den Nutzer beeinflussbaren Regelungen forciert?</td></tr></table>

<!-- page: 34 -->

<table><tr><td>W4</td><td>Ist ein Fehlbedienungszähler implementiert? Wie viele Versuche lässt er zu? Wie viele Stellen hat das Passwort/die PIN mindestens? Welcher Zeichensatz ist erlaubt?</td></tr><tr><td>4.3.4</td><td></td></tr><tr><td></td><td>Wenn kein Fehlbedienungszähler vorhanden ist, welcher andere wirksamer Schutz ist gegen Brute-Force Angriffe implementiert?</td></tr><tr><td></td><td></td></tr></table>

Tabelle 5: Fragen zum Authentisierungsmittel Wissen

7.2.5 Fragen zum Authentisierungsmittel Biometrie

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>Bio1</td><td>Wird Lebenderkennung bei Authentisierung durchgeführt? Falls ja, wie?</td></tr><tr><td rowspan="5">4.4.1</td><td></td></tr><tr><td>Wird das biometrische Merkmal ausschließlich für die Authentisierung verwendet?</td></tr><tr><td></td></tr><tr><td>Ist eine Missbrauchserkennung realisiert? Falls ja, wie?</td></tr><tr><td></td></tr><tr><td rowspan="3"></td><td>Ist Sperren des zugehörigen Accounts (bei entfernter Verifikation durch Server) bzw. Besitzes (bei lokaler Verifikation durch Besitztoken) möglich?</td></tr><tr><td></td></tr><tr><td>Wie ist eine Registrierung und Nutzung eines anderen biometrischen Merkmals als Ersatz für ein gesperrtes Merkmal realisiert?</td></tr><tr><td></td><td></td></tr><tr><td>Bio2</td><td>Bitte benennen Sie die ermittelte False Acceptance Rate. Wie wurden diese ermittelt?</td></tr><tr><td>4.4.2</td><td></td></tr></table>

Tabelle 6: Fragen zum Authentisierungsmittel Biometrie

# 7.2.6 Fragen zur Multi-Faktor Authentisierung

Nur relevant, falls die Vertrauensniveaus substantiell oder hoch angestrebt werden.

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>MF1</td><td>Nur relevant, falls Wissen in Kombination mit Besitz verwendet wird. Sonst ist die Frage nicht anwendbar.</td></tr><tr><td>4.5.1</td><td>Wie sind die Sicherungsfaktoren miteinander verknüpft?</td></tr><tr><td>MF2</td><td>Wie wird sichergestellt, dass das Fehlschlagen eines Authentisierungsversuchs nicht einem einzelnen Authentisierungsfaktor zugeordnet werden kann?</td></tr><tr><td>4.5.2</td><td></td></tr><tr><td>MF3</td><td>Wie wird verhindert, dass bei einem einzelnen Angriff auf die Nutzerumgebung das gesamte Verfahren kompromittiert werden kann? Bitte berücksichtigen Sie bei Ihrer Antwort sowohl die Aufbe-</td></tr></table>

<!-- page: 35 -->

<table><tr><td>4.5.3</td><td>wahrung der Faktoren, als auch deren Einsatz während des Authentisierungsvorgangs.</td></tr><tr><td>MF4</td><td>Auf welchen Übermittlungswegen werden dem Nutzer die Authentisierungsmittel bereitgestellt?</td></tr><tr><td>4.5.4</td><td>Bitte für jedes Authentisierungsmittel einzeln benennen.</td></tr></table>

Tabelle 7: Fragen zur Multi-Faktor Authentisierung

# 7.2.7 Fragen zum Authentisierungsmittel eID

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>eID1</td><td>Auf welche Art und Weise wird die eID-Funktion in Ihrem Prüfobjekt genutzt? Ist die Verwendung der eID-Funktion für jeden einzelnen Authentisierungsvorgang vorgesehen?</td></tr><tr><td>4.6.1</td><td></td></tr></table>

Tabelle 8: Fragen zum Authentisierungsmittel eID

# 7.2.8 Fragen zum Authentisierungsmittel Softwaretoken

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>SW1</td><td>Liegen die privaten kryptographischen Schlüssel auch außerhalb des Tokens vor (beispielsweise für Key-Backup oder Key-Escrow)?</td></tr><tr><td>4.7.1</td><td></td></tr><tr><td></td><td>Wird der Nutzer darauf hingewiesen, dass er diese auch bei gegebenen technischen Möglichkeiten nicht extrahieren darf?</td></tr><tr><td></td><td>Welche Schlüsselableitungsfunktion wurde implementiert, um Brute-Force Angriffe abzuwehren? Welchen Rechenaufwand und Speicherplatz erfordert diese?</td></tr><tr><td></td><td>Wie werden die Benutzer verpflichtet, keine leicht zu erratenden Passwörter („Trivialpasswörter“) zu wählen? Bietet das System Hilfestellungen wie starke Passwörter gewählt werden können?</td></tr><tr><td></td><td>Wenn der Token auf dem Computersystem gespeichert wird, wie ist er vor Kopieren oder Export geschützt (z. B. Windows Zertifikatsspeicher, macOS Schlüsselbund)?</td></tr><tr><td></td><td>Werden bestimmte Anforderungen an die Nutzergruppen gestellt, die den Zugriff auf das Computersystem regeln?</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 36 -->

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>SW2</td><td>In welcher Umgebung wird das Schlüsselmaterial erzeugt? Sollte die Erzeugung außerhalb des Tokens erfolgen, wann werden die vorliegenden privaten Schlüssel gelöscht?</td></tr><tr><td>4.7.2</td><td></td></tr></table>

Tabelle 9: Fragen zum Authentisierungsmittel Softwaretoken

7.2.9 Fragen zum Authentisierungsmittel OTP

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>OTP1</td><td>Wie werden die TANs generiert? Bitte beschreiben Sie insbesondere, wie und welche Vorgangsdaten in die Erzeugung der TAN eingehen. Wie werden diese dem Inhaber angezeigt?</td></tr><tr><td>4.8.1</td><td></td></tr><tr><td>OTP2</td><td>Nur relevant, falls die Vertrauensniveaus substantiell oder hoch angestrebt werden</td></tr><tr><td>4.8.2</td><td>Nicht anwendbar, falls keine TAN-Generatoren zum Einsatz kommen.</td></tr><tr><td></td><td>Falls TAN-Generatoren eingesetzt werden (z. B. ChipTAN): Sind diese individuell? D.h. wie lässt sich sicherstellen, dass die Generatoren unterschiedlicher Inhaber nicht gegeneinander austauschbar sind? Wie ist die Erzeugung der TAN geschützt (bspw. durch eine PIN)?</td></tr><tr><td></td><td></td></tr></table>

Tabelle 10: Fragen zum Authentisierungsmittel OTP

7.2.10 Fragen zum Authentisierungsmittel smsTAN

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>sms2</td><td>Nur relevant, falls das Vertrauensniveau substantiell angestrebt wird</td></tr><tr><td>4.9.2</td><td>Wie wird dem Benutzer mitgeteilt, dass das Prüfobjekt nur mit Mobiltelefonen benutzt werden darf, die einen eingeschalteten und wirksamen Mechanismus zur Zugangssperre haben? Wird ein weiterer Faktor Wissen zusätzlich eingesetzt?</td></tr><tr><td>sms3</td><td>Nur relevant, falls das Vertrauensniveau substantiell angestrebt wird</td></tr><tr><td>4.9.3</td><td>Wie wird sichergestellt, dass die primäre Verbindung zwischen Bürger und Behörde (d.h. die eigentliche Transaktion) nicht über das Mobiltelefon erfolgt, sondern über ein separates Endgerät und ein anderes Netzwerk? Wie wird dem Nutzer diese Notwendigkeit signalisiert?</td></tr><tr><td></td><td></td></tr></table>

Tabelle 11: Fragen zum Authentisierungsmittel smsTAN

<!-- page: 37 -->

# 7.2.11 Fragen zur Reaktivierung

<table><tr><td>ID</td><td>Frage</td></tr><tr><td>R1</td><td>Wie findet die Identifizierung des Inhabers eines Authentisierungsmittels für eine Rücknahme einer Sperrung statt?</td></tr><tr><td>4.10.1</td><td></td></tr><tr><td>R2</td><td>Wie wird sichergestellt, dass die Sicherheit der Authentisierungsmittel vor oder während einer Sperrung nicht kompromittiert wurde?</td></tr><tr><td>4.10.2</td><td></td></tr></table>

Tabelle 12: Fragen zur Reaktivierung

<!-- page: 38 -->

Literaturverzeichnis

<table><tr><td>[AIS 20/31]</td><td>BSI: AIS 20/31 -- A proposal for: Functionality classes for random number generators</td></tr><tr><td>[Bew/TR-03107]</td><td>BSI: Bewertung von Authentisierungslösungen gemäß TR-03107: Anwendungs- und Vorgehensbeschreibung Version 0.6</td></tr><tr><td>[BSI-GS]</td><td>BSI: IT-Grundschutz-Kataloge, https://www.bsi.bund.de/DE/Themen/ITGrundschutz/ITGrundschutzKataloge/itgrundschutzkataloge_node.html</td></tr><tr><td>[BSI100-2]</td><td>BSI: BSI-Standard 100-2: IT-Grundschutz-Vorgehensweise</td></tr><tr><td>[CC]</td><td>CCRA: Common Criteria for Information Technology Security Evaluation 3.1</td></tr><tr><td>[CEM]</td><td>CCMB: Common Methodology for Information Technology Security Evaluation</td></tr><tr><td>[ISO27001]</td><td>ISO/IEC: ISO/IEC 27001: Information technology -- Security techniques -- Information security management systems -- Requirements</td></tr><tr><td>[TR-02102]</td><td>BSI: Technische Richtlinie TR-02102, Kryptographische Verfahren: Empfehlungen und Schlüssellängen</td></tr><tr><td>[TR-03107-1]</td><td>BSI: Technische Richtlinie TR-03107, Elektronische Identitäten und Vertrauensdienste im E-Government</td></tr><tr><td>[TR-03107-1]</td><td>BSI: Technische Richtlinie TR-03107-1, Elektronische Identitäten und Vertrauensdienste im E-Government</td></tr><tr><td>[TR-03116]</td><td>BSI: Technische Richtlinie TR-03116, Kryptographische Vorgaben für Projekte der Bundesregierung</td></tr><tr><td>[TR-03147]</td><td>BSI: Technische Richtlinie TR-03147, Vertrauensniveaubewertung von Verfahren zur Identitätsprüfung natürlicher Personen</td></tr></table>
