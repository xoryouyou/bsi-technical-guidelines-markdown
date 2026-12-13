---
source: "tr/TR-03153-TS_Version1-1-0_Anhang-A.pdf"
doc: "TR-03153-TS_Version1-1-0_Anhang-A"
pages: 11
sha256: "bd3f233f63cf542d23b56ac3d0db8a4f3efde72e619dfd1192a0df4b292e21b5"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 1
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Schlüsselworte](#1-1-schl-sselworte)
- [1.2 Hinweis zur Profilierung](#1-2-hinweis-zur-profilierung)
- [2.1 Herstellererklärung](#2-1-herstellererkl-rung)
- [3.1 Profile](#3-1-profile)
- [3.2 Testfälle](#3-2-testf-lle)
- [4.1 Profile](#4-1-profile)
- [4.2 Testfälle](#4-2-testf-lle)

<!-- page: 0 -->

BSI TR-03153-1 Anhang A - TS

# Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme

Teil 1: Anforderungen an die Technische Sicherheitseinrichtung Anhang A - TS – Prüfung der Zertifizierungsanforderungen

Version 1.1.0
2023-12-19

![Figure](images/image_000000_d6c46ab7944b1c09.png)

<!-- page: 1 -->

Änderungshistorie

<table><tr><td>Version</td><td>Datum</td><td>Beschreibung</td></tr><tr><td>1.1.0</td><td>2023-12-19</td><td>Initiale Version</td></tr></table>

Tabelle 1: Änderungshistorie

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: registrierkassen@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2023

<!-- page: 2 -->

# Inhalt

1 EINLEITUNG......4

1.1 SCHLÜSSELWORTE 4

1.2 HINWEIS ZUR PROFILIERUNG 4

2 IMPLEMENTATION CONFORMANCE STATEMENT......5

2.1 HERSTELLERERKLÄRUNG 5

2.2 VERSICHERUNG ZU GEMACHTEN ANGABEN 6

2.3 ZUSTIMMUNG ZUR VERÖFFENTLICHUNG DER BESCHRÄNKUNGEN 6

3 PRÜFUNG DER FORMELLEN ANFORDERUNGEN UND RAHMENBEDINGUNGEN ...... 7

3.1 PROFILE 7

3.2 TESTFÄLLE 7

4 PRÜFUNGEN DER SICHERHEITSZERTIFIZIERUNGEN......9

4.1 PROFILE 9

4.2 TESTFÄLLE 9

LITERATURVERZEICHNIS....11

<!-- page: 3 -->

# 1 Einleitung

Dieses Dokument ergänzt [BSI TR-03153-1-TS] um Prüfanweisungen basierend auf Anhang A [BSI TR-03153-1 Anhang A] der Technischen Richtlinie [BSI TR-03153-1].

## 1.1 Schlüsselworte

Anforderungen als Ausdruck normativer Festlegungen werden durch die in Großbuchstaben geschriebenen deutschen Schlüsselworte MUSS/MÜSSEN, DARF/DÜRFEN NICHT/KEINE, VERPFLICHTEND, SOLLTE/SOLLTEN, EMPFOHLEN, SOLLTE/SOLLTEN NICHT/KEINE, KANN/KÖNNEN/DARF/DÜRFEN, und OPTIONAL gekennzeichnet.

Die verwendeten Schlüsselworte sind auf Basis der folgenden Übersetzungstabelle gemäß [BSI TR-03153-1 Anhang A] zu interpretieren:

<table><tr><td>Deutsch</td><td>Englisch</td></tr><tr><td>MUSS / MÜSSEN</td><td>MUST</td></tr><tr><td>DARF/DÜRFEN NICHT/KEINE</td><td>MUST NOT</td></tr><tr><td>VERPFLICHTEND</td><td>REQUIRED</td></tr><tr><td>SOLLTE / SOLLTEN</td><td>SHOULD</td></tr><tr><td>SOLLTE/SOLLTEN NICHT/KEINE</td><td>SHOULD NOT</td></tr><tr><td>EMPFOHLEN</td><td>RECOMMENDED</td></tr><tr><td>KANN / KÖNNEN / DARF / DÜRFEN</td><td>MAY</td></tr><tr><td>OPTIONAL</td><td>OPTIONAL</td></tr></table>

Tabelle 2 Schlüsselworte

## 1.2 Hinweis zur Profilierung

Eine Kombination bzw. Zuordnung von mehreren Profilen führt zur Auswahl der Schnittmenge der jeweiligen Profile.

<!-- page: 4 -->

# 2 Implementation Conformance Statement

Das Implementation Conformance Statement (ICS) enthält die für die Durchführung der Konformitätsprüfung benötigten Informationen zur Technischen Sicherheitseinrichtung.

## 2.1 Herstellererklärung

In der Tabelle 3 macht der Antragssteller Angaben zur Sicherheitsmodulanwendung der Technischen Sicherheitseinrichtung.

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Hersteller, Modell, Version und Zertifizierungs-ID(s) der Sicherheitsmodulanwendung (SMAERS)</td><td></td></tr><tr><td>Dokumententitel, Version und Datum des Provisionierungskonzepts</td><td></td></tr><tr><td>Dokumententitel, Version und Datum des Umgebungsschutzkonzepts</td><td></td></tr><tr><td>Dokumententitel, Version und Datum des Updatekonzepts</td><td></td></tr><tr><td>Dokumententitel, Version und Datum des CSP-Konfigurationskonzepts</td><td></td></tr></table>

Tabelle 3: Angaben zur Sicherheitsmodulanwendung der TSE

In Tabelle 4 macht der Antragssteller Angaben zum Krypto-Kern (CSP) der Technischen Sicherheitseinrichtung. Diese Tabelle ist nur auszufüllen, wenn der Krypto-Kern in einem zentralen Rechenzentrum betrieben wird.

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Hersteller, Modell, Version und Zertifizierungs-ID(s) des Krypto-Kern (CSP)</td><td></td></tr><tr><td>Betreiber des Rechenzentrums, in dem der Krypto-Kern der Technischen Sicherheitseinrichtung betrieben wird.</td><td></td></tr><tr><td>Zertifizierungs-ID der ISO/IEC 27001-Zertifizierung des Rechenzentrums, in dem der Krypto-Kern der Technischen Sicherheitseinrichtung betrieben wird.</td><td></td></tr><tr><td>Zertifizierungs-ID der Plattform, auf der der Krypto-Kern betrieben wird.</td><td></td></tr></table>

Tabelle 4: Angaben zum Krypto-Kern bei Betrieb in zentralem Rechenzentrum

In Tabelle 5 macht der Antragssteller Angaben zu funktionalen Änderungen im Vergleich zum vorherigen Zertifizierungsstand. Diese Tabelle ist nur auszufüllen, wenn es sich im aktuellen Zertifizierungsverfahren um eine Aktualisierung einer bereits bestehenden Zertifizierung handelt.

<!-- page: 5 -->

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Die Technische Sicherheitseinrichtung implementiert funktionale Änderungen im Vergleich zum vorherigen Zertifizierungsstand.</td><td>□ Ja□ Nein</td></tr><tr><td>Die an der Technischen Sicherheitseinrichtung im Vergleich zum vorherigen Zertifizierungsstand durchgeführten Änderungen sind reine sicherheitsrelevante Verbesserungen oder rein formelle Änderungen.</td><td>□ Ja□ Nein</td></tr></table>

Tabelle 5: Angaben zu funktionalen Änderungen

# 2.2 Versicherung zu gemachten Angaben

Der Antragsteller versichert, dass die gemachten Angaben vollständig und wahr sind.

Der Antragsteller versichert zusätzlich, dass die TSE

- keine Funktionalität bereitstellt um zukünftige, aktuelle oder abgeschlossene Aufzeichnungen zu manipulieren oder eine ordnungsgemäße Verarbeitung zu verhindern,

- und dass das eingereichte Testobjekt funktionell dem finalen Stand einspricht und höchstens ein anderer Formfaktor gewählt wurde.

Datum / Name / Unterschrift Antragsteller

# 2.3 Zustimmung zur Veröffentlichung der Beschränkungen

Der Antragsteller stimmt der Veröffentlichung aller Beschränkungen, insbesondere der Angaben im ICS, der Technischen Sicherheitseinrichtung durch das BSI und das Bundesministerium der Finanzen zu.

Datum / Name / Unterschrift Antragsteller

<!-- page: 6 -->

# 3 Prüfung der formellen Anforderungen und Rahmenbedingungen

Die folgenden Testfälle prüfen, ob die erforderlichen Anforderungen und Rahmenbedingungen erfüllt sind. Die folgenden Testfälle MÜSSEN, in Abhängigkeit der Profilierung, durchgeführt und bestanden werden.

Die Prüfungen werden durch die Zertifizierungsstelle durchgeführt.

## 3.1 Profile

<table><tr><td>Profil-ID</td><td>Beschreibung</td></tr><tr><td>V1.0.1_ZERT</td><td>Prüfungen, die von allen Produkten bestanden werden MÜSSEN, die nach der Technischen Richtlinie [BSI TR-03153-1] in Version 1.0.1 initial zertifiziert werden sollen.</td></tr><tr><td>V1.0.1_UPDATEZERT</td><td>Prüfungen, die von allen Produkten bestanden werden MÜSSEN, deren Zertifizierung nach der Technischen Richtlinie [BSI TR-03153-1] in Version 1.0.1 im Rahmen eines Rezertifizierungs- oder Maintenanceverfahrens aktualisiert werden sollen.</td></tr><tr><td>V1.0.1_NOT_TIMELY</td><td>Prüfungen, die von allen Produkten bestanden werden MÜSSEN, deren Abschluss des Zertifizierungs-, Rezertifizierungs- oder Maintenanceverfahrens nach der Technischen Richtlinie [BSI TR-03153-1] in der Version 1.0.1 nach dem 30.04.2025 liegt bzw. liegen wird.</td></tr><tr><td>V1.0.1_FUN_CHANGES</td><td>Prüfungen, die von allen Produkten bestanden werden MÜSSEN, an denen funktionale Änderungen im Vergleich zum vorherigen Zertifizierungsstand durchgeführt worden sind.</td></tr></table>

Tabelle 6 Profile für die Konformitätszertifizierung nach [BSI TR-03153-1] in der Version 1.0.1

## 3.2 Testfälle

<table><tr><td>Testfall-ID</td><td>Beschreibung</td><td>Profile</td></tr><tr><td>FOR_UPD_01</td><td>Prüfung, ob der Antrag auf Zertifizierung vor dem Ablauf des 30.04.2024 erfolgreich durch das BSI angenommen wurde.</td><td>V1.0.1_ZERT</td></tr><tr><td>FOR_UPD_02</td><td>Prüfung, ob der Zeitpunkt des Abschlusses der Zertifizierung nicht nach dem Ablauf des 30.04.2025 liegt.</td><td>V1.0.1_ZERT</td></tr><tr><td>FOR_UPD_03</td><td>Prüfung, ob die Technische Sicherheitseinrichtung nach [BSI TR-03153-1] in der Version 1.0.1 zertifiziert ist und ob als Nachweis dessen ein entsprechendes Zertifikat nach [BSI TR-03153-1] in der Version 1.0.1 vorliegt.</td><td>V1.0.1_UPDATEZERT</td></tr><tr><td>FOR_UPD_04</td><td>Prüfung, ob der Zeitpunkt des Abschlusses der Zertifizierung nicht nach dem Ablauf des 30.04.2025 liegt.</td><td>V1.0.1_UPDATEZERTV1.0.1_FUN_CHANGES</td></tr><tr><td>FOR_UPD_05</td><td>Prüfung, ob im Vergleich zum vorherigen Zertifizierungsstand nur Veränderungen durchgeführt worden sind, die reine sicherheitsrelevante Verbesserungen oder rein formelle Änderungen darstellen.</td><td>V1.0.1_UPDATEZERTV1.0.1_NOT_TIMELY</td></tr></table>

<!-- page: 7 -->

<table><tr><td>Testfall-ID</td><td>Beschreibung</td><td>Profile</td></tr><tr><td>FOR_UPD_06</td><td>Prüfung, ob das Gültigkeitsende des aktualisierten Zertifikats kleiner oder gleich dem Gültigkeitende des vorhergehenden Zertifikats ist.</td><td>V1.0.1_UPDATEZERTV1.0.1_NOT_TIMELY</td></tr></table>

Tabelle 7 Testfälle für die Konformitätszertifizierung nach [BSI TR-03153-1] in der Version 1.0.1

<!-- page: 8 -->

# 4 Prüfungen der Sicherheitszertifizierungen

Die folgenden Testfälle prüfen, ob die geforderten Common Criteria-Sicherheitszertifizierungen und die notwendigen Unterlagen vorliegen. Die folgenden Testfälle MÜSSEN, in Abhängigkeit der Profilierung, von der Prüfstelle durchgeführt und bestanden werden.

## 4.1 Profile

<table><tr><td>Profil-ID</td><td>Beschreibung</td></tr><tr><td>CC_BASIC</td><td>Prüfungen, die von allen Produkten bestanden werden MÜSSEN, die nach der Technischen Richtlinie [BSI TR-03153-1] zertifiziert werden sollen.</td></tr><tr><td>CC_0104</td><td>Prüfung, die von allen Produkten bestanden werden MÜSSEN, die einen Krypto-Kern (CSP) nach dem Schutzprofil [BSI-CC-PP-0104] verwenden.</td></tr><tr><td>CC_0111</td><td>Prüfung, die von allen Produkten bestanden werden MÜSSEN, die einen Krypto-Kern (CSP) nach dem Schutzprofil \( [BSI-CC-PP-0111] \) (CSP Light) verwenden.</td></tr></table>

Tabelle 8 Profil für die Sicherheitszertifizierungen der Technischen Sicherheitseinrichtung

## 4.2 Testfälle

Die folgenden zusätzlichen Prüfungen MÜSSEN von der Prüfstelle durchgeführt werden:

<table><tr><td>Testfall-ID</td><td>Beschreibung</td><td>Profil</td></tr><tr><td>DOC_CC_01</td><td>Prüfung, ob ein Nachweis über die Eignung der folgend aufgeführten Konzepte der Schutzprofile nach dem Supporting Document [BSI-CC-SUP-SMA] durch die jeweilige Common Criteria-Prüfstelle, oder übergangsweise/ersatzweise durch das BSI, vorliegt:ProvisionierungskonzeptUmgebungsschutzkonzeptUpdatekonzeptCSP-Konfigurationskonzept</td><td>CC_BASIC</td></tr><tr><td>DOC_CC_02</td><td>Prüfung, ob die Sicherheitsmodulanwendung der Technischen Sicherheitseinrichtung nach dem Schutzprofil [BSI-CC-PP-0105-V2] durch eine anerkannte Common-Criteria-Zertifizierungsstelle gemäß SOGIS-MRA / CCRA zertifiziert ist und ob als Nachweis dessen ein entsprechendes Zertifikat vorliegt.</td><td>CC_BASIC</td></tr><tr><td>DOC_CC_03</td><td>Prüfung, ob der Krypto-Kern (CSP) der Technischen Sicherheitseinrichtung nach dem Schutzprofil [BSI-CC-PP-0104] in der Konfiguration nach dem Schutzprofil [BSI-CC-PP-0107] (Time Stamp Service and Audit) oder dem Schutzprofil [BSI-CC-PP-0108] (Time Stamp Service, Audit and Clustering) durch eine anerkannte Common-Criteria-Zertifizierungsstelle gemäß SOGIS-MRA zertifiziert ist und ob als Nachweis dessen ein entsprechendes Zertifikat vorliegt.</td><td>CC_0104</td></tr></table>

<!-- page: 9 -->

<table><tr><td>Testfall-ID</td><td>Beschreibung</td><td>Profil</td></tr><tr><td>DOC_CC_04</td><td>Prüfung, ob der Krypto-Kern (CSP) der Technischen Sicherheitseinrichtung nach dem Schutzprofil [BSI-CC-PP-0111] (CSP Light) in der Konfiguration nach dem Schutzprofil [BSI-CC-PP-0113] (Time Stamp Service, Audit and Clustering) durch eine anerkannte Common-Criteria-Zertifizierungsstelle gemäß SOGIS-MRA zertifiziert ist und ob als Nachweis dessen ein entsprechendes Zertifikat vorliegt.</td><td>CC_0111</td></tr><tr><td>DOC_CC_05</td><td>Prüfung, obder Krypto-Kern (CSP-Einheit) in einem zentralen Rechenzentrum betrieben wird,dieses Rechenzentrum nach ISO/IEC 27001 zertifiziert ist als Nachweis für das physikalische und organisatorische Sicherheitsniveau für das Rechenzentrum undob als Nachweis dessen ein entsprechendes ISO/IEC 27001-Zertifikat vorliegt.</td><td>CC_0111</td></tr><tr><td>DOC_CC_06</td><td>Prüfung, ob die Plattform, auf der der CSPL betrieben wird, über eines der folgenden Zertifikate verfügt:Ein Zertifikat nach ISO/IEC 19790 Level 3, oder alternativ,für den Fall, dass sich der CSP-L gemäß der Definition nach dem Schutzprofil [CEN EN 419221-5] als lokale Client-Applikation innerhalb der Hardware-Appliance des CEN 419221-5-TOE befindet, ein Zertifikat nach dem Schutzprofil [CEN EN 419221-5] oderein vergleichbares Zertifikat in Abstimmung mit dem BSI.</td><td>CC_0111</td></tr></table>

Tabelle 9 Testfälle für die Sicherheitszertifizierungen der Technischen Sicherheitseinrichtungen

<!-- page: 10 -->

Literaturverzeichnis

<table><tr><td>BSI-CC-PP-0104</td><td>BSI: BSI-CC-PP-0104-2019 Protection Profile Cryptographic Service Provider (CSP)</td></tr><tr><td>BSI-CC-PP-0105-V2</td><td>BSI: BSI-CC-PP-0105-V2-2020 Protection Profile Security Module Application for Electronic Record-keeping Systems V2 (SMAERS)</td></tr><tr><td>BSI-CC-PP-0107</td><td>BSI: BSI-CC-PP-0107-2019 Protection Profile Configuration Cryptographic Service Provider – Time Stamp Service and Audit</td></tr><tr><td>BSI-CC-PP-0108</td><td>BSI: BSI-CC-PP-0108-2019 Protection Profile Configuration Cryptographic Service Provider – Time Stamp Service, Audit and Clustering</td></tr><tr><td>BSI-CC-PP-0111</td><td>BSI: BSI-CC-PP-0111-2019 Protection Profile Cryptographic Service Provider Light (CSPL)</td></tr><tr><td>BSI-CC-PP-0113</td><td>BSI: BSI-CC-PP-0113-2020 Protection Profile Time Stamp Service, Audit and Clustering</td></tr><tr><td>BSI-CC-SUP-SMA</td><td>BSI: Supporting Document for Common Criteria Protection Profile SMAERS, Version 1.0</td></tr><tr><td>BSI TR-03153</td><td>BSI: Technische Richtlinie TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme, Version 1.0.1, 20. Dezember 2018</td></tr><tr><td>BSI TR-03153-1</td><td>BSI: Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme - Teil 1: Anforderungen an die Technische Sicherheitseinrichtung</td></tr><tr><td>BSI TR-03153-1 Anhang A</td><td>BSI: Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme – Teil 1: Anforderungen an die Technische Sicherheitseinrichtung, Anhang A - Zertifizierungsanforderungen</td></tr><tr><td>BSI TR-03153-1-TS</td><td>BSI: Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme – Teil 2: Anforderungen an die Technische Sicherheitseinrichtung, Testspezifikation (TS)</td></tr><tr><td>CEN EN 419221-5</td><td>CEN: Protection Profiles for TSP Cryptographic Modules - Part 5: Cryptographic Module for Trust Services, 2018</td></tr><tr><td>CSA</td><td>Verordnung (EU) 2019/881 des Europäischen Parlaments und des Rates vom 17. April 2019 über die ENISA (Agentur der Europäischen Union für Cybersicherheit) und über die Zertifizierung der Cybersicherheit von Informations- und Kommunikationstechnik und zur Aufhebung der Verordnung (EU) Nr. 526/2013 (Rechtsakt zur Cybersicherheit)</td></tr><tr><td>RFC 2119</td><td>Bradner, S.: Key words for use in RFCs to indicate requirement levels</td></tr></table>
