---
source: "tr/BSI_TR_03125_Anlage_APP.pdf"
doc: "BSI_TR_03125_Anlage_APP"
pages: 73
sha256: "00f8208cdad77ed6c611710b8d9e834fadf1b791b583cdf9847818cd31da2e7d"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [2.1 Nutzung eines zertifizierte TR-ESOR Produktes in Kombination mit einem Bewahrungsdienst eines Preservation Service Provider (PSP)](#2-1-nutzung-eines-zertifizierte-tr-esor-produktes-in-kombination-mit-einem-bewahrungsdienst-eines-preservation-service-provider-psp)
- [2.2 Nutzung eines zertifizierte TR-ESOR Produktes (V1.2.1 und V1.2.2) in Kombination mit einem Bewahrungsdienst eines Preservation Service Provider (PSP)](#2-2-nutzung-eines-zertifizierte-tr-esor-produktes-v1-2-1-und-v1-2-2-in-kombination-mit-einem-bewahrungsdienst-eines-preservation-service-provider-psp)
- [2.3 Wesentlichen Ergänzungen in diesem Appendix](#2-3-wesentlichen-erg-nzungen-in-diesem-appendix)
- [3.1 Ergänzung zu Kapitel “4.1 Bundesarchivgesetz und Landesarchivgesetze”](#3-1-erg-nzung-zu-kapitel-4-1-bundesarchivgesetz-und-landesarchivgesetze)
- [3.2 Ergänzung zu Kapitel 5 „Funktionen einer Middleware zum Beweis-werterhalt“](#3-2-erg-nzung-zu-kapitel-5-funktionen-einer-middleware-zum-beweis-werterhalt)
- [3.3 Ergänzung zu Kapitel „5.1.1 Bewahrung kryptographisch signierter und unsignierter Daten“](#3-3-erg-nzung-zu-kapitel-5-1-1-bewahrung-kryptographisch-signierter-und-unsignierter-daten)
- [3.7 Ergänzung zu Kapitel „ArchiSig-Modul (TR-ESOR-M.3)“](#3-7-erg-nzung-zu-kapitel-archisig-modul-tr-esor-m-3)
- [3.8 Ergänzung zu Kapitel “8.2.3 Maßnahmen zum Schutz der Authentizität, Integrität und Verbindlichkeit”](#3-8-erg-nzung-zu-kapitel-8-2-3-ma-nahmen-zum-schutz-der-authentizit-t-integrit-t-und-verbindlichkeit)
- [3.12 Zeitstempel](#3-12-zeitstempel)
- [4.1 Ergänzung des Titels von Kap. 2.5 „Vorgehensweise beim Import von XAIPs mit Evidence Records“](#4-1-erg-nzung-des-titels-von-kap-2-5-vorgehensweise-beim-import-von-xaips-mit-evidence-records)
- [4.2 Ergänzung zu Kap. 2.7: Details zum Export-Import Prozess von ECM/Langzeitspeicher-Beständen](#4-2-erg-nzung-zu-kap-2-7-details-zum-export-import-prozess-von-ecm-langzeitspeicher-best-nden)
- [4.3 Ergänzung zu Kap. 3.1 „Grundlegender Aufbau und funktionale Abgrenzung“](#4-3-erg-nzung-zu-kap-3-1-grundlegender-aufbau-und-funktionale-abgrenzung)
- [4.4 Ergänzung zu Kap.4.5 „Erzeugung initialer Archivzeitstempel“](#4-4-erg-nzung-zu-kap-4-5-erzeugung-initialer-archivzeitstempel)
- [5.1 Ergänzung zu Kapitel 5.1: Erstellung eines Evidence Records gem. Basis-ERS-Profil](#5-1-erg-nzung-zu-kapitel-5-1-erstellung-eines-evidence-records-gem-basis-ers-profil)
- [6.1 Ergänzung zu Kapitel 2: Überblick](#6-1-erg-nzung-zu-kapitel-2-berblick)
- [6.2 Ergänzung zu Kapitel 3, Unterkapitel 3.6.1 ArchiveDataRequest](#6-2-erg-nzung-zu-kapitel-3-unterkapitel-3-6-1-archivedatarequest)
- [6.3 Ergänzung zu Kapitel 4: Funktionen der Preservation-API gemäß ETSI TS 119 512 in der Profilierung [TR-ESOR-TRANS] (ab TR-ESOR V1.2.2)](#6-3-erg-nzung-zu-kapitel-4-funktionen-der-preservation-api-gem-etsi-ts-119-512-in-der-profilierung-tr-esor-trans-ab-tr-esor-v1-2-2)
- [7.1 Additional Tests for all products](#7-1-additional-tests-for-all-products)
- [7.2.1 M.2-05 – Support of Hash functions](#7-2-1-m-2-05-support-of-hash-functions)
- [7.3.1 M.3-04 – Creation of Initial Archive Timestamps according to [RFC4998] or [RFC6283]](#7-3-1-m-3-04-creation-of-initial-archive-timestamps-according-to-rfc4998-or-rfc6283)
- [7.4.1 S.4.1-05 – 13 additional Test Steps to “Archive Submission includes the validation of supplemental evidence data and evidence records validation and storage of results”](#7-4-1-s-4-1-05-13-additional-test-steps-to-archive-submission-includes-the-validation-of-supplemental-evidence-data-and-evidence-records-validation-and-storage-of-results)

<!-- page: 0 -->

Profilierung im Rahmen der
<MERGE>

BSI Technischen Richtlinie 03125 Beweiswerterhaltung kryptographisch signierter Dokumente

# Anlage TR-ESOR-Profil-APP: Appendix für TR-ESOR V1.2.1 und TR-ESOR V1.2.2 - Profilierung einiger TR-ESOR-Assessment-Kriterien zur ETSI TS 119 511 Prüferleichterung

Bezeichnung Profilierung einiger TR-ESOR-Assessment-Kriterien zur ETSI TS 119 511 Prüferleichterung als Appendix für TR-ESOR V1.2.1 und TR-ESOR V1.2.2

Kürzel BSI TR-ESOR-APP

Version 1.2.1 und 1.2.2 (auf Basis der eIDAS-Verordnung und ETSI Preservation Standards)

Datum 01.04.2021

<!-- page: 1 -->

# Inhaltsverzeichnis

1. Einführung......6

2. Übersicht....9

2.1 Nutzung eines zertifizierte TR-ESOR Produktes in Kombination mit einem Bewahrungsdienst eines Preservation Service Provider (PSP)....9

2.2 Nutzung eines zertifizierte TR-ESOR Produktes (V1.2.1 und V1.2.2) in Kombination mit einem Bewahrungsdienst eines Preservation Service Provider (PSP) 9

2.3 Wesentlichen Ergänzungen in diesem Appendix 9

3. Appendix zum TR-ESOR Hauptdokument 11

3.1 Ergänzung zu Kapitel “4.1 Bundesarchivgesetz und Landesarchivgesetze”...... 11

3.2 Ergänzung zu Kapitel 5 „Funktionen einer Middleware zum Beweiswerterhalt“...... 11

3.3 Ergänzung zu Kapitel „5.1.1 Bewahrung kryptographisch signierter und unsignierter Daten“.. 11

3.4 Änderung in Kapitel „Ändern von bereits archivierten Daten“......13

3.5 Ergänzung zu Kapitel „5.1.5 Löschen bewahrter Daten“......13

3.6 Ergänzung zu Kapitel “6.1 Systemtechnische Anforderungen”...... 13

3.7 Ergänzung zu Kapitel „ArchiSig-Modul (TR-ESOR-M.3)“ 14

3.8 Ergänzung zu Kapitel “8.2.3 Maßnahmen zum Schutz der Authentizität, Integrität und Verbindlichkeit” 14

3.9 Ergänzung zu Kapitel “13 Quellenverzeichnis” 15

3.10 Ergänzung zu Kapitel “4 Grundlegende Anforderungen und Parameter”...... 15

3.11 Ergänzung zu Kapitel “5.1.2 Validierung digitaler Signaturen” 15

3.12 Zeitstempel 16

4. Appendix zu TR-ESOR-M.3....17

4.1 Ergänzung des Titels von Kap. 2.5 „Vorgehensweise beim Import von XAIPs mit Evidence Records“....17

4.2 Ergänzung zu Kap. 2.7: Details zum Export-Import Prozess von ECM/Langzeitspeicher-Beständen ....17

4.3 Ergänzung zu Kap. 3.1 „Grundlegender Aufbau und funktionale Abgrenzung“...... 18

4.4 Ergänzung zu Kap.4.5 „Erzeugung initialer Archivzeitstempel“...... 18

4.5 Ergänzung zu Kap. 5.3: Überwachung der Gültigkeitszeiträume von Algorithmen ...... 19

5. Appendix zu TR-ESOR-ERS 20

5.1 Ergänzung zu Kapitel 5.1: Erstellung eines Evidence Records gem. Basis-ERS-Profil ...... 20

6. Appendix zu TR-ESOR-E 22

6.1 Ergänzung zu Kapitel 2: Überblick....22

6.2 Ergänzung zu Kapitel 3, Unterkapitel 3.6.1 ArchiveDataRequest ...... 23

6.3 Ergänzung zu Kapitel 4: Funktionen der Preservation-API gemäß ETSI TS 119 512 in der Profilierung [TR-ESOR-TRANS] (ab TR-ESOR V1.2.2)....23

7. Additional Test Cases for Conformity Level 1 – Functional Conformity....25

7.1 Additional Tests for all products....25

7.1.1 A-11 – What happens to the Data at the End of the Preservation Period shall be stated in the in the Preservation Evidence Policy of the TR-ESOR Product-Manufacturer....25

7.1.2 A-12 – The TOT shall support at least one Preservation Profile, which is publicly published and can be retrieved as described in the User Manual and Preservation Evidence Policy (PEP) of the TOT (TR-ESOR Product)....27

<!-- page: 2 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 228 99 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2021

<!-- page: 3 -->

7.1.3 A-13 – Each installed Preservation Profile shall contain an identifier which uniquely identifies this Preservation Profile ....30

7.1.4 A-14 – The Preservation Evidence Policy of the TR-ESOR-Product Manufacturer shall contain the description of how the preservation evidence is created including which cryptographic algorithms are used....31

7.1.5 A-15 – The Evaluation Report of the TR-ESOR-Product, written by the Testing Body, shall contain the digital fingerprints of the relevant Programs of the TR-ESOR-Product....32

7.2 Appendix to Module 2 – Crypto-Module....33

7.2.1 M.2-05 – Support of Hash functions ....33

7.2.2 M.2-11 – Suitability of cryptographic algorithms should be defined by User Manual and the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT]....35

7.2.3 M.2-18 – Crypto-Module supports [RFC 3161], [RFC5816], [RFC5652] and [EN 319 422] and suitable algorithms....36

7.2.4 M.2-20 – Crypto-Module shall validate digital signatures of received electronic time-stamps or hash values (or another cryptographic security element) in <asic:DataObjectReference> of a LXAIP according to the signature validation policy ....39

7.3 Appendix to Module 3 – ArchiSig Module 42

7.3.1 M.3-04 – Creation of Initial Archive Timestamps according to [RFC4998] or [RFC6283]......42

7.3.2 M.3-13– ArchiSig-Module supports Timestamp Renewal and Hash-Tree Renewal ...... 44

7.3.3 M.3-14 – Timestamp Renewal 48

7.3.4 M.3-15 – ArchiSig-Module shall validate requested electronic time-stamps ....50

7.3.5 M.3-16 – Time-stamps shall be verified prior to renewal ....53

7.3.6 M.3-23 – The Process of requesting Export-Import package(s) and the Production Methods of the Export-Import Packages shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT, based on the BSI-[TR-ESOR-PEPT], and is allowed for authorized clients or preservation services (TR-ESOR Product)....56

7.3.7 M.3-24 - How the Request for an Export-Import Package can be done with standardised formats, shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT....59

7.3.8 M.3-25 – The TR-ESOR middleware shall keep records of all released export-import packages and shall allow only authorized clients or preservation services to request export-import packages ....61

7.4 Interface S4....63

7.4.1 S.4.1-05 – 13 additional Test Steps to “Archive Submission includes the validation of supplemental evidence data and evidence records validation and storage of results”......63

8. Generelle Änderung von TR-ESOR-C.1 V1.2.1 seit 30.7.2019 unabhängig davon, ob der Einsatz eines TR-ESOR-Produktes in einen Bewahrungsdienst gemäß [ETSI TS 119 511] angestrebt wird und die Prüferleichterungen gemäß [ASS 119 511] in Anspruch genommen werden sollen....73

# Abbildungsverzeichnis

Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur für TR-S.4....7

Abbildung 2: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.512 (ab TR-ESOR V1.2.2)....7

# Tabellenverzeichnis

Tabelle 1: Aktuell zugelassene Hashalgorithmen für die Erzeugung technische Beweisdaten (Evidence Records) (Stand Januar.2021)....21

<!-- page: 4 -->

Tabelle 2: Aktuell zusätzlich erforderliche Hashalgorithmen für die Verifikation eines Evidence Records (Stand Januar 2021)....21

<!-- page: 5 -->

# 1. Einführung

Ziel der Technischen Richtlinie „Beweiswerterhaltung kryptographisch signierter Dokumente“ ist die Spezifikation sicherheitstechnischer Anforderungen für den langfristigen Beweiswerterhalt von kryptographisch signierten elektronischen Dokumenten und Daten nebst zugehörigen elektronischen Verwaltungsdaten (Metadaten).

Eine für diese Zwecke definierte Middleware (TR-ESOR-Middleware) im Sinn dieser Richtlinie umfasst alle diejenigen Module (M) und Schnittstellen (S), die zur Sicherung und zum Erhalt der Authentizität und zum Nachweis der Integrität der aufbewahrten Dokumente und Daten eingesetzt werden.

Die im Hauptdokument dieser Technischen Richtlinie vorgestellte Referenzarchitektur besteht aus den nachfolgend beschriebenen Schnittstellen, Funktionen und logischen Einheiten:

- der S.4- oder ab TR-ESOR V1.2.2 auch die TS119512-Schnittstelle S.512 in der Profilierung [TR-ESOR-TRANS] der TR-ESOR-Middleware, die dazu dient, die TR-ESOR-Middleware in die bestehende IT- und Infrastrukturlandschaft einzubetten;

- dem „ArchiSafe-Modul“ ([TR-ESOR-M.1]), welches den Informationsfluss in der Middleware regelt, die Sicherheitsanforderungen an die Schnittstellen zu den IT-Anwendungen umsetzt und für eine Entkopplung von Anwendungssystemen und ECM/Langzeitspeicher sorgt;

- dem „Krypto“-Modul ([TR-ESOR-M.2]) nebst den zugehörigen Schnittstellen S.1 und S.3, das alle erforderlichen Funktionen zur Berechnung von Hashwerten, zur Prüfung elektronischer Signaturen bzw. Siegel bzw. Zeitstempel, zur Nachprüfung elektronischer Zertifikate und zum Einholen qualifizierter Zeitstempel sowie (optional) elektronischer Signaturen bzw. Siegel für die Middleware zur Verfügung stellt. Darüber hinaus kann es Funktionen zur Ver- und Entschlüsselung von Daten und Dokumenten zur Verfügung stellen;

- dem „ArchiSig-Modul“ ([TR-ESOR-M.3]) mit der Schnittstelle S.6, das die erforderlichen Funktionen für die Beweiswerterhaltung der digital signierten Unterlagen bereitstellt;

- einem ECM/Langzeitspeicher mit den Schnittstellen S.2 und S.5, der die physische Archivierung/Aufbewahrung und auch das Speichern der beweiswerterhaltenden Zusatzdaten übernimmt.

Dieser ECM/Langzeitspeicher ist nicht mehr direkt Teil der Technischen Richtlinie gleichwohl werden über die beiden Schnittstellen, die noch Teil der TR-ESOR-Middleware sind, Anforderungen daran gestellt.

Ebenso wenig ist die Applikationsschicht, die auch einen XML-Adapter enthalten kann, direkter Teil der Technischen Richtlinie, auch wenn dieser XML-Adapter als Teil einer Middleware implementiert werden kann.

Die empfohlene IT-Referenzarchitektur ist in Abbildung 1 und Abbildung 2 dargestellt und besteht im Wesentlichen aus den in ([TR-ESOR], Kap. 7) grob beschriebenen logischen Komponenten und Schnittstellen. Diese werden in Anhängen zur TR weiter detailliert. Die Grafik zeigt zudem die externen Komponenten und Systeme an, die das Bild vervollständigen. Grundsätzlich wird als obere Schnittstelle der TR-ESOR-Middleware entweder die S.4-Schnittstelle gemäß [TR-ESOR-E], die in Abbildung 1 dargestellt ist, oder ab TR-ESOR v1.2.2 auch die S.512-Schnittstelle gemäß [ETSI TS 119512] in der Profilierung [TR-ESOR-TRANS], die in Abbildung 2 gezeigt wird, unterstützt.

<!-- page: 6 -->

![Figure](images/image_000000_16898db865a937e1.png)

![Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur für TR-S.4](images/image_000001_c32599514c80a0fa.png)

*Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur für TR-S.4*

<!-- page: 7 -->

Die in Abbildung 1 bzw. Abbildung 2 dargestellte IT-Referenzarchitektur orientiert sich an der Archi-Safe Referenzarchitektur und soll die logische (funktionale) Interoperabilität künftiger Produkte mit den Zielen und Anforderungen der Technischen Richtlinie ermöglichen und unterstützen.

Sofern der optionale XML-Adapter und/oder der optionale TR-ESOR-512-Transformer $ ^{1} $ vorhanden sind, können beide in folgenden Ausprägungen vorliegen:

- Jeweils eigenständige Komponente mit Schnittstellen zur Applikation sowie zum ArchiSafe-Modul

- Jeweils eigenständige Komponente, jedoch Teil der Applikation mit Schnittstelle zum ArchiSafe-Modul

- XML-Adapter und TR-ESOR-512-Transformerat als eine gemeinsame Komponente, die beide Teile enthält mit Schnittstellen zur Applikation sowie zum ArchiSafe-Modul

- XML-Adapter und TR-ESOR-512-Transformerat als eine gemeinsame Komponente, die beide Teile enthält und Teil der Applikation ist, mit Schnittstelle zum ArchiSafe-Modul.

Der Einsatz des TR-ESOR-512-Transformators wird EMPFOHLEN, sofern das TR-ESOR-Produkt mit einer TR-S.4-Schnittstelle in Europa zum Einsatz kommt und Interoperabilität mit europäischen (qualifizierten) Bewahrungsdiensten und Bewahrungsprodukten hergestellt werden soll.

Diese Technische Richtlinie ist modular aufgebaut und spezifiziert in einzelnen Anlagen zum Haupt-dokument die funktionalen und sicherheitstechnischen Anforderungen an die erforderlichen IT-Komponenten und Schnittstellen der TR-ESOR-Middleware. Die Spezifikationen sind strikt plattform-, produkt-, und herstellerunabhängig.

Das vorliegende Dokument trägt die Bezeichnung „TR-ESOR-Appendix“ [TR-ESOR-APP] und stellt eine Ergänzung für [TR-ESOR(-C.1), V1.2.1] $ ^{2} $ und [TR-ESOR(-C.1), V1.2.2] dar, um die in [TR-ESOR(-C.1), V1.2.1] und [TR-ESOR(-C.1), V1.2.2] fehlenden, aber in [TR-ESOR(-C.1) V1.3] vorhandenen notwendigen zusätzlichen Anforderungen und Testfälle gemäß [ETSI TS 119511] für eine TR-ESOR-Zertifizierung [TR-ESOR V1.2.1] bzw. [TR-ESOR V1.2.2] bereitzustellen, so dass die Zertifizierungserleichterungen für einen Preservation Service (deutsch auch Bewahrungsdienst genannt) gemäß [ASS 119 511] in Anspruch genommen werden können.

$ ^{1} $  Siehe ETSI TS 119512 TR-ESOR Transformator unter einer Open Source Lizenz, ab TR-ESOR V1.2.2
 $ ^{2} $  [TR-ESOR(-C.1)] bedeutet [TR-ESOR] bzw. [TR.ESOR-C.1]

<!-- page: 8 -->

# 2. Übersicht

## 2.1 Nutzung eines zertifizierte TR-ESOR Produktes in Kombination mit einem Bewahrungsdienst eines Preservation Service Provider (PSP)

Falls der Preservation Service Provider ein zertifiziertes TR-ESOR Produkt [TR-ESOR] der Version V1.2.1 oder höher nutzt,

- nachgewiesen durch einen entsprechenden aktuellen TR-ESOR-Prüfbericht und das TR-ESOR-Zertifizierungs-Test-Protokoll,

und dieses [TR-ESOR] zertifizierte Produkt in der Tat für diesen Preservation Service produktiv eingesetzt wird,

- nachgewiesen z.B. durch Vergleich des digitalen Fingerabdrucks der relevanten ausführbaren Dateien,

dann kann das Prüfergebnis der äquivalenten [ETSI TS 119 511] – Testfälle durch die äquivalenten TR-ESOR-Zertifizierungs-Ergebnisse ersetzt werden und diese [ETSI TS 119 511] - Assessment Testschritte sind zu streichen.

## 2.2 Nutzung eines zertifizierte TR-ESOR Produktes (V1.2.1 und V1.2.2) in Kombination mit einem Bewahrungsdienst eines Preservation Service Provider (PSP)

Eine TR-ESOR-Zertifizierung gemäß TR-ESOR V1.2.1 bzw. TR-ESOR V1.2.2 kann auch ohne diesen optionalen Appendix [TR-ESOR-APP] durchgeführt werden.

Sofern aber ein Produktionseinsatz dieses TR-ESOR-Produktes in einen Bewahrungsdienst gemäß [ETSI TS 119 511] angestrebt wird und die Prüferleichterungen gemäß [ASS 119 511] in Anspruch genommen werden sollen, dann sollten die in diesem Anhang enthaltenden Anforderungen und Testfälle die in [TR-ESOR-C.1, V1.2.1] bzw. [TR-ESOR-C.1, V1.2.2] enthaltenden Anforderungen und Testfälle ersetzen, so dass

- die Assessment-Testschritte von [ETSI TS 119 511], die gemäß [ASS 119 511] äquivalent zu TR-ESOR (ab V1.2.1 und höher) -Testschritten sind,

entfallen können.

Dadurch wird bei der PSP-Zertifizierung eine vollumgängliche Verringerung der Testfälle erreicht, wie im Assessment Handbuch [ASS 119 511] dargestellt.

Diese unter diesen Umständen erforderlichen Änderungen und Ergänzungen der TR-ESOR-Anforderungen und –Testfälle sind hier in der Kopie der ursprünglichen TR-ESOR-V1.2.1/V1.2.2-Texte jeweils in „Fettdruck und kursiv“ in den folgenden Kapiteln dargestellt.

In TR-ESOR V1.3 sind die hier enthaltenden Anforderungen und Testfälle als reguläre Anforderungen und Testfälle enthalten.

## 2.3 Wesentlichen Ergänzungen in diesem Appendix

Neben Ergänzungen in den TR-ESOR V1.2.1/V1.2.2-Texten müssen gemäß [TR 119 511] auch das aktuelle „Preservation Profile“ gemäß [ETSI TS 119 511, Anhang 6.4] und [ETSI TS 119 512, Anhang 5.4.7], die aktuelle und historische „Preservation Evidence Policies“ [ETSI TS 119 511, Anhang 6.5] und die „Signature Validation Policy“ [ETSI TS 119 511, Anhang 6.6] be-

<!-- page: 9 -->

reitgestellt werden. Das BSI stellt hierfür den TR-ESOR-Anhang [TR-ESOR-PEPT]: „Preservation Evidence Policy Template for TR-ESOR (PEPT)” zur Verfügung.

<!-- page: 10 -->

# 3. Appendix zum TR-ESOR Hauptdokument

Die Änderungen und Ergänzungen sind in den folgenden Kapiteln im Fettdruck, kursiv und größer dargestellt.

## 3.1 Ergänzung zu Kapitel “4.1 Bundesarchivgesetz und Landesarchivgesetze”

Auf Basis von OVR-6.1-09: Hier wird lediglich eine zusätzliche Anforderungsnummer „(A4.1-1)“ eingeführt, damit diese Anforderung geeignet referenziert werden kann. Die ergänzte Textstelle sieht dann wie folgt aus:

„(A4.1-1) Alle öffentlichen Stellen des Bundes und der Länder sind gesetzlich verpflichtet, Unterlagen, die für die Aufgabenwahrnehmung nicht mehr benötigt werden, vor ihrer Vernichtung dem Bundes- bzw. Landesarchiv zur Übernahme als Archivgut des Bundes / des Landes anzubieten (vgl. §§ 3 und 5 [BArchG] und entsprechende Landesarchivgesetze). Diese Anbietungspflicht gilt selbstverständlich auch für elektronische Unterlagen.“

## 3.2 Ergänzung zu Kapitel 5 „Funktionen einer Middleware zum Beweis-werterhalt“

In Hinblick auf PRP-8.1-06 wird die Anforderung am Ende ergänzt. „

(A5.1-1) Der Zugriff auf die TR-ESOR-Middleware bzw. den ECM/Langzeitspeicher zu Zwecken der Ablage, des Änderns, des Abrufs der Daten oder des Abrufs von technischen Beweisdaten oder der Bewahrungs-Profile oder Log-Daten oder auch des Löschens abgelegter Dokumente und Daten muss in jedem Falle nachweisbar (z.B. protokolliert) über definierte Schnittstellen aus den vorgelagerten IT-Anwendungen erfolgen. Diese Aktionen/Vorgänge dürfen nur von dazu autorisierten (natürlichen oder juristischen) Personen vorgenommen werden. Unberechtigte Zugriffe sind zuverlässig zu verhindern. Die Nachweisführung muss in der Middleware an geeigneter Stelle, z.B. im Archi-Safe-Modul, erfolgen und kann im vorhandenen Berechtigungsfall für eine vorgegebene AOID zur Verfügung gestellt werden.“

## 3.3 Ergänzung zu Kapitel „5.1.1 Bewahrung kryptographisch signierter und unsignierter Daten“

Im folgenden Text wird ergänzt, welche binären Datentypen erlaubt sind mit näheren Informationen zu AOID (siehe PRP-8.1-05).

„(A5.1-3) Die Ablagen der Dokumente und Daten müssen in einem Archivinformationspaket (AIP) als ein XML-basiertes Archivdatenobjekt (XAIP) gemäß ([TR-ESOR-F], Kap. 3.1) oder als ein logisches XAIP (LXAIP) gemäß ([TR-ESOR-F], Kapitel 3.2) oder als ein ASiC-AIP gemäß ([TR-ESOR-F], Kapitel 3.3) erfolgen. Dieses AIP muss grundsätzlich in der Lage sein, 1-n Dokumente und Daten aufzunehmen. Das XAIP-Format gemäß Kapitel 3.1 ist das Default-Format und muss in jedem Fall unterstützt werden können. Zusätzlich kann die Ablage als ein logisches XAIP (LXAIP) $ ^{3} $ gemäß ([TR-ESOR-F], Kap. 3.2, oder als ein ASiC-AIP gemäß ([TR-ESOR-F], Kap. 3.3) erfolgen. Nur für die in [TR-ESOR F, Hinweis 2], angegebenen binären Datentypen CAdES, XAdES, PAdES, ASiC-E und DigestList oder bei der Nutzung eines “Upload-Requests” zusammen mit einem LXAIP ist die Ablage der Daten außerhalb eines Archivinformationspakets (AIP) möglich. Bei der Ablage der Dokumente und Daten im ECM/Langzeitspeicher muss jedem

$ ^{3} $  Eine Variante des XAIP, bei dem auf extern im ECM/Langzeitspeicher abgelegte Datenobjekte verwiesen werden kann.

<!-- page: 11 -->

Archivdatenobjekt (z.B. für ein XML-basiertes Archivdatenobjekt (XAIP) gemäß ([TR-ESOR-F], Kap. 3.1) oder ein logisches XAIP (LXAIP) gemäß ([TR-ESOR-F], Kap. 3.2) oder ein ASiC-AIP gemäß ([TR-ESOR-F], Kap. 3.3)) ein eindeutiger und in der Regel unveränderbarer Bezeichner (Archivdatenobjekt ID, AOID) zugewiesen werden. Durch die Übergabe eines AOID-Elementes bei der Bewahrung kryptographisch signierter und unsignierter Daten kann die AOID von der aufrufenden Anwendung vergeben werden, wie z.B. im Fall eines LXAIP. Im Regelfall eines XAIP fehlt dieses Element und die AOID wird vom aufgerufenen Modul bereitgestellt. Die AOID dient der zuverlässigen Wiederauffindbarkeit der gespeicherten Dokumente und Daten und als Schlüssel für den autorisierten Zugriff auf die im ECMLangzeitspeicher abgelegten Archivdatenobjekte.“

In Bezug zu OVR-9.3-01 und OVR-9.3-02 wird hier wird lediglich die folgende Ergänzung vorgenommen: “according to the signature validation policy supported by the Preservation Profile”.

„(A5.1-5) Für die Aufbewahrung kryptographisch signierter Daten muss die Middleware die Möglichkeit vorsehen, die digitalen Signaturen bzw. elektronischen Zeitstempel vor der Übergabe an den ECM/Langzeitspeicher umfassend sowohl auf Basis des Schalenmodells als auch des Kettenmodells gemäß den in dem Bewahrungs- Profil (engl. „Preservation Profile“) referenzierten Signatur- bzw. Zeitstempel-Validierungs-Richtlinien (engl. „signature validation policy“ bzw. „time-stamp validation policy“) zu prüfen oder bei einem (qualifizierten) Vertrauensdiensteanbieter prüfen zu lassen und die Prüfergebnisse gemeinsam mit den kryptographisch signierten Daten abzulegen. Im Fall, dass die Validierungsdaten der digitalen Signaturen bzw. Zeitstempel von der IT-Anwendung nicht übergeben wurden, muss die TR-ESOR-Middleware alle Anstrengungen unternehmen, die Validierungsdaten gemäß der Signatur- bzw. Zeitstempel-Validierungs-Richtlinien zu sammeln und zu prüfen. Wenn die Middleware nicht in der Lage ist, alle Validierungsdaten gemäß der der Signatur- bzw. Zeitstempel-Validierungs-Richtlinien zu sammeln und zu verifizieren, dann muss die TR-ESOR-Middleware eine entsprechende verständliche Fehlermeldung an die IT-Anwendung zurückgegeben und diesen Fall als Fehlerfall behandeln. In jedem Fall ist es für eine Weiterverarbeitung erforderlich, dass mindestens eines der beiden Validierungsmodelle (Schalenmodell bzw. Kettenmodell) erfolgreich ist. Schlägt die Prüfung für beide Validierungsmodelle (Schalenmodell bzw. Kettenmodell) fehl, soll, ggf. auf Basis von konfigurierbaren Optionen, wie folgt vorgegangen werden:

a. Im Fall XAIP oder ASiC-AIP: ArchiSafe [TR-ESOR-M.1] liefert eine verständliche Fehlermeldung an die Anwendung zurück und lehnt die Aufbewahrung des Objekts ab.

b. Im Fall LXAIP: Die entsprechende Fehlermeldung kommt zusammen mit allen anderen ggf. vorhandenen Prüfinformationen in die Credential-Section. Das Objekt wird danach im ECM/Langzeitspeicher abgelegt. Zusätzlich wird eine Fehlermeldung an die IT-Anwendung oder den XML-Adapter gegeben. $ ^{4} $

c. Im Fall eines logischen XAIP (LXAIP) ist stets der vorstehende Fall b) anzuwenden. Auf Basis von konfigurierbaren Optionen soll die IT-Anwendung oder der XML-Adapter nach Empfang der Fehlermeldung das LXAIP und die dazugehörigen Datenobjekte im ECM/Langzeitspeicher löschen. Es wird empfohlen, die Datenobjekte, deren Signaturprüfung fehlschlägt, durch die Anwendung in ein dezidiertes Fehlerverzeichnis auszugeben und zu analysieren. Für nicht mehr prüfbare digitale Signaturen und Zeitstempel wird die Ablage dieser Objekte (geschützt oder nicht geschützt) in der MetaDataSection empfohlen.

4 Wenn mindestens eine Signaturprüfung fehlschlägt dann ist es nicht mehr „.../resultmajor#ok“. Wenn mindestens Kette- oder Schalenprüfung einer Signatur nicht fehlschlägt, sollte „.../resultmajor#warning“ und „.../resultminor/arl/XAIP_NOK_SIG“ zurückgeliefert werden. Im anderen Fall „.../resultmajor#error“.

<!-- page: 12 -->

# 3.4 Änderung in Kapitel „Ändern von bereits archivierten Daten“

Das Wort „soll“ wird durch „müssen ersetzt:

„(A5.1-17) Sämtliche Änderungen müssen nachvollziehbar protokolliert werden. Soweit als möglich ist der Zeitpunkt der Änderung, der Urheber und der Inhalt der Änderung zu protokollieren.“

# 3.5 Ergänzung zu Kapitel „5.1.5 Löschen bewahrter Daten“

Gemäß OVR-6.1-09 ist es erforderlich, zu erklären, was mit den bewahrten Archivdatenobjekten nach Ablauf der Aufbewahrungspflicht passiert.

„(A5.1-29) Das Löschen von Daten und Dokumenten nach Ablauf des gesetzlich vorgeschriebenen Aufbewahrungszeitraums kann durch organisatorisch berechtigte Nutzer einer technisch berechtigten vorgelagerten IT-Anwendung angestoßen werden, oder durch einen zentralen Prozess, der diese Funktion für den gesamten ECM/Langzeitspeicher ausführt und entsprechend berechtigt ist. In jedem Fall muss die Middleware den Ablauf von Aufbewahrungsfristen sowie den Umgang mit den Archivdatenobjekten nach Ablauf der Aufbewahrungsfrist überwachen und dies entsprechend in der Preservation Evidence Policy des Herstellers dokumentieren.“

# 3.6 Ergänzung zu Kapitel “6.1 Systemtechnische Anforderungen”

Gemäß [ETSI TS 119 511] und [ETSI TS 119 512] ist es erforderlich, ein aktuelles „Preservation Profile“ gemäß [ETSI TS 119 511, Anhang 6.4] und [ETSI TS 119 512, Anhang 5.4.7] sowie eine „Preservation Evidence Policy“ gemäß [ETSI TS 119 512, Anhang 6.5] zu veröffentlichen.

Siehe auch OVR-6.4-01, OVR-6.4-04a), PRP-8.1-04 und PRP-8.1-05, OVR-6.5-03, OVR-7.14-01, OVR-7.14-02, OVR-7.15-03.

Hier werden die nachfolgenden drei neuen Anforderungen (A6.1-6), (A6.1-7), (A6.1-8) an das Ende des Kapitels 6.1 im Hauptdokument eingefügt. Die drei ergänzten Textstellen sehen dann wie folgt aus:

„(A6.1-6) Die TR-ESOR-Middleware muss mindestens ein aktuelles „Preservation Profile“ gemäß [ETSI TS 119 512, Anhang 5.4.7] unterstützen und die vorausgegangenen „Preservation Profile“ gemäß [ETSI TS 119 512, Anhang 5.4.7] referenzieren. Diese „Preservation Profile“, aufgebaut auf Basis des BSI TR-ESOR „Preservation Profile-Templates“ (PEPT), müssen als öffentliche Dokumente auf der Webseite des TR-ESOR-Produkt-Herstellers und in der veröffentlichten Preservation Evidence Policy (PEP) des entsprechenden TR-ESOR-Produkts des TR-ESOR-Produkt-Herstellers zu finden sein. Jedes Preservation Profile muss einen eindeutigen Identifikator enthalten.“

„(A6.1-7) Die TR-ESOR-Middleware muss mindestens eine „Preservation Evidence Policy“ (PEP) gemäß [ETSI TS 119 511, Anhang 6.5], aufbauend auf dem „Preservation Evidence Policy Template“ (PEPT) des BSI, unterstützen, die im „Preservation Profile“ des TR-ESOR-Produkt-Herstellers referenziert und auf der Webseite des TR-ESOR-Produkt-Herstellers veröffentlicht ist. Die „Preservation Evidence Policy“ muss die Beschreibung, wie der „Preservation Evidence“ erzeugt wird, und welcher kryptographische Algorithmus dabei verwendet werden, enthalten.“

<!-- page: 13 -->

„(A6.1-8) Falls einer der Algorithmen oder Parameter, die im „Preservation Evidence“ genutzt werden, droht, seine Sicherheitseignung zu verlieren oder ein relevantes Zertifikat droht, seine Gültigkeit zu verlieren, dann muss der „Preservation Evidence“ durch die TR-ESOR-Middleware gemäß einer neuen „Preservation Evidence Policy“ während der Aufbewahrungszeit „augmentiert“ werden. Diese neue „Preservation Evidence Policy“ muss für zukünftige Aufnahmen von neu zu speichernden Archvidatenobjekte vorher vom TR-ESOR-Produkt Herstellers erstellt und veröffentlicht worden sein und dann vom Bewahrungsdienst (engl. Preservation Service Provider (PSP)) im „Preservation Service Practice Statement“ (PSPS) neu eingefügt werden.“

„(A6.1-9) Das Monitoring der verwendeten kryptographischen Algorithmen sollte auf Basis eines elektronischen Algorithmenkatalogs gemäß [TSI19312] und [SOGIS] automatisch vorgenommen werden.“

## 3.7 Ergänzung zu Kapitel „ArchiSig-Modul (TR-ESOR-M.3)“

Eine neue Anforderung

„(A7.4-13) Für die Aufbewahrung der Archividatenobjekte und der kryptographischen Beweisdaten muss das ArchiSig-Modul über eine (oder mehrere) sichere und performante Schnittstelle(n) TR-S.2 zu einem (oder mehreren) vertrauenswürdigen elektronischen ECM/Langzeitspeicher(n) verfügen.“

„(A7.4-14) Für die Erzeugung von Hashwerten und die Anforderung, den Abruf und die Verifikation von qualifizierten Zeitstempeln muss das ArchiSig-Modul über eine sichere und performante Schnittstelle TR-S.3$ ^{5} $ auf ein kryptographisches Modul zugreifen können, das mindestens die in der Anlage [TR-ESOR-M.2] dieser TR beschriebenen obligatorischen Anforderungen erfüllt.

## 3.8 Ergänzung zu Kapitel “8.2.3 Maßnahmen zum Schutz der Authentizität, Integrität und Verbindlichkeit”

Gemäß [ETSI TS 119 511] ist es erforderlich, OVR-9.3-03 zu erfüllen: “[PDS] To extend the ability to validate a digital signature and to maintain its validity status, the preservation service shall, at the minimum, provide a proof of existence of the signature and of the validation data needed to validate the signature using digital signature techniques (digital signatures, time-stamps, evidence records).”

Hier wird daher die nachfolgende Anforderung (A8.2-1) entsprechend ergänzt. (A8.2-1) sieht dann wie folgt aus:

$ ^{5} $  Um einen performanten Umgang mit der Hashwertberechnung innerhalb des ArchiSig-Moduls zu ermöglichen, ist es durchaus möglich, das dafür vorgesehene Krypto-Modul über ein alternatives Binding der Schnittstelle mit dem ArchiSig-Modul zu verbinden. So könnte beispielweise durch die Verwendung eines direkten Java-Binding der Overhead der SOAP-basierten Remote-Kommunikation zwischen den ArchiSig- und Krypto-Modulen entfallen. Eine solche Konstellation hätte zur Folge, dass es sich innerhalb der Middleware mehr als eine Instanz (hier genau 2) des (gleichen) Krypto-Moduls befinden würden:

1. Eine Instanz für die alleinige Benutzung durch das ArchiSig für die Berechnung der Hashwerte, angesprochen über die direkte Java Schnittstelle (In-Proc-Binding)

2. Eine zweite Instanz für die sonstigen Aufgaben des Krypto-Moduls, erreichbar wie gewöhnlich durch einen entfernten Aufruf der SOAP-basierten Schnittstelle (HTTPS-SOAP-Binding).

<!-- page: 14 -->

„(A8.2-1) Um die langfristige Nachprüfbarkeit der digitalen Signaturen bzw. elektronische Zeitstempel zu gewährleisten, müssen die digitalen Signaturen bzw. elektronischen Zeitstempeln und Signatur- bzw. Siegel- bzw. Zeitstempelprüfdaten (Zertifikate und Statusabfragen/-informationen) in standardisierten Datenformaten abgelegt werden. Details dazu finden sich in [TR-ESOR-F] bzw. [TR-ESOR-ERS]. Um die langfristige Nachprüfbarkeit digitaler Signaturen und deren Gültigkeitsstatus sowie der signierten Daten zu erhalten, muss die TR-ESOR-Middleware einen Existenzbeweis dieser digitalen Signaturen und deren Prüfdaten, die für eine Prüfung der Signaturen erforderlich sind, sowie der signierten Daten unter Verwendung von Evidence Records gemäß (A8.2-5)erzeugen.“

# 3.9 Ergänzung zu Kapitel “13 Quellenverzeichnis”

Die folgenden Referenzen werden für [TR-ESOR], V1.2.1 und V1.2.2 ergänzt:

[TR-ESOR-APP] Profilierungen im Rahmen der BSI Technischen Richtlinie 03125 Beweiswerterhaltung kryptographisch signierter Dokumente, Anlage TR-ESOR-Profile-APP: Appendix für TR-ESOR V1.2.1 und TR-ESOR V1.2.2 – Profilierung einiger Assessment-Kriterien auf Basis von ETSI TS 119 511, V1.2.1 und V1.2.2

[TR-ESOR-PEPT] BSI TR 03125: Preservation of Evidence of Cryptographically Signed Documents: Annex TR-ESOR-PEPT: Preservation Evidence Policy Template, V1.2.1 and higher

[TR-ESOR-TRANS] BSI TR 03125 Beweiswerterhaltung kryptographisch signierter Dokumente, Appendix zu Anlage TR-ESOR-E: Konkretisierung der Schnittstellen auf Basis des eCard-API-Frameworks – Grobkonzept ETSI TS119512 TR-ESOR Transformator, V1.2.1 und V1.2.2 Appendix zu TR-ESOR-M.2

# 3.10 Ergänzung zu Kapitel “4 Grundlegende Anforderungen und Parameter”

Hier wird eine zusätzliche Anforderungsnummer „(A4.1-1)“ eingeführt, damit diese Anforderung geeignet referenziert werden kann und der Absatz leicht überarbeitet. Siehe auch OVR-6.5-03, OVR-6.5-04, OVR-7.14-03. Die ergänzte Textstelle sieht dann wie folgt aus.

„(A4.0-1) Diese Vorgaben gemäß [ETSI TS 119 312] $ ^{6} $ und [SOG-IS] $ ^{7} $ sind für das Krypto-Modul verbindlich und müssen stets den aktuellen Empfehlungen gemäß [ETSI TS 119 312] und [SOG-IS] folgend angepasst werden. Weiterhin müssen die allgemeinen Empfehlungen des BSI hinsichtlich der Sicherheitseignung kryptographischer Funktionen beachtet werden ([TR-02102]: Kryptographische Verfahren: Empfehlungen und Schlüssellängen). Auch hier muss das Krypto-Modul an aktualisierte Empfehlungen laufend angepasst werden.“

# 3.11 Ergänzung zu Kapitel “5.1.2 Validierung digitaler Signaturen”

Gemäß [ETSI TS 119 511, Kap. 6-6] wird die folgende Ergänzung eingefügt:”—gemäß der in dem Bewahrungs-Profil (engl. Preservation profile) referenzierten „signature validation policy“ erfolgen und”
<MERGE>

„(A5.1-10) Diese Funktion muss selbst prüfen können oder durch den beauftragten Vertrauensdiensteanbieter prüfen lassen, ob das für die Erstellung der digitalen Signatur verwendete Nutzer-Zertifikat zum Zeitpunkt der Signatur- bzw. Siegelerstellung gültig war (vgl. Kapitel 5.1.3 und [eIDAS-VO, Artikel 32 bzw. 40]) sowie ob die durch den Aussteller der Zertifikats gesetzte Signatur bzw. das Siegel gültig ist und ob Zertifikatserweiterungen gemäß [eIDAS-VO, Artikel 28 bzw. 38 Absatz 3]

6 ETSI TS 119 312: "ETSI: Electronic Signatures and Infrastructures (ESI); Cryptographic Suites"

7 SOG-IS Crypto Working Group: "SOG-IS Crypto Evaluation Scheme – Agreed Cryptographic Mechanisms", 2016, https://www.sogis.org/uk/supporting_doc_en.html

<!-- page: 15 -->

und der Verwendungszweck des Zertifikates richtig gesetzt wurden. Die Gültigkeitsprüfung muss gemäß der in dem Bewahrungs-Profil (engl. Preservation profile) referenzierten „signature validation policy“ erfolgen und vollständig sein, d. h. die gesamte Zertifikatskette bis hin zu einem vertrauenswürdigen Wurzel-Zertifikat umfassen. Diese Funktion des Krypto-Moduls muss bei der Prüfung ermittelte oder erhaltene zusätzliche Prüinformationen an das aufrufende Modul zurückgeben. Diese hierbei ermittelten Prüinformationen (Zertifikate, Sperrlisten, OCSP-Responses) sind im Archivdatenobjekt zu ergänzen oder als Prüfbericht gemäß [OASIS-VR] bzw. [TR-ESOR-VR] zurückzugeben.“ Siehe auch OVR-9.3-01.

Eine zusätzliche Anforderung bzgl. des LXAIP:

„(A5.1-14) Im Falle eines LXAIP muss das Krypto-Modul über geeignete Funktionen verfügen, die im LXAIP gem. [TR-ESOR F] enthaltenen Verweise auf die extern im ECM/Langzeitspeicher abgelegten Inhaltsdaten aufzulösen und so die Signaturprüfung vornehmen zu können. Dabei muss das Krypto-Modul über eine sichere und performante Schnittstelle auf den ECM/Langzeitspeicher zugreifen, um die signierten/gesiegelten/zeitgestempelten Daten zur Prüfung der kryptographischen Signaturen/Siegel/Zeitstempel gemäß Kap. 5.1.2, 5.1.3, 5.4.2 bzw. 5.2 abzurufen und den Hashwert bzw. das kryptographischen Sicherungsmittels in der <asic:DataObjectReference> zu prüfen.“

Zusätzlich die Angabe eines “Reason Codes” im Fall einer „Public Key Certificate“-Sperrung erforderlich:

„(A5.1-17) Die Validierung der Zertifikatsgültigkeit muss auf der Basis eines Standardprotokolls erfolgen. Empfohlen wird das Protokoll:

- OCSP – Online Certificate Status Protocol ([RFC6960], vormals [RFC2560]) mit Angabe eines “Reason Codes” im Fall einer „Public Key Certificate“-Sperrung:...“

Siehe auch OVR-7.5-03.

## 3.12 Zeitstempel

„(A5.4-1) Das Krypto-Modul muss über eine Funktion zur Abfrage eines qualifizierten Zeitstempels verfügen. Falls die Abfrage bei einem qualifizierten Vertrauensdiensteanbieter erfolgt, muss dieser mindestens die Anforderungen nach den [eIDAS-VO, Artikel 24], erfüllen, in der Vertrauensliste der Europäischen Kommission gemäß Kapitel 3.3 mit dem Status „granted“ gelistet sein und qualifizierte Zeitstempel gemäß [eIDAS-VO, Artikel 42] erzeugen. Darüber hinaus soll dieser qualifizierter Vertrauensdiensteanbieter konform zu ETSI EN 319 421 sein.“

Siehe auch OVR-7.5-02.

<!-- page: 16 -->

# 4. Appendix zu TR-ESOR-M.3

## 4.1 Ergänzung des Titels von Kap. 2.5 „Vorgehensweise beim Import von XAIPs mit Evidence Records“

Ergänzung: „von XAIPs mit ..“

Siehe dazu OVR-7.16-01.

## 4.2 Ergänzung zu Kap. 2.7: Details zum Export-Import Prozess von ECM/Langzeitspeicher-Beständen

„Im Fall einer TR-ESOR-Middleware, kombiniert mit einem ECM/Langzeitspeicher, wie in Abbildung 1 bzw. Abbildung 2 beschrieben, ist es eine wichtige Anforderung bzgl. der Interoperabilität, dass es möglich sein muss, den gesamten Datenbestand von einem Bewahrungsdienst exportieren und zu einem anderen anschließend importieren zu können.

Für diesen Zweck muss mindestens ein der folgenden Ansätze verfolgt werden:

- Mindestanforderung: Ansatz 1: Anwendung der im Kap. 2.6 dargestellten generischen Methode für die Migration der bewahrten Bestände,

- Optional: Ansatz 2: Export-Import der (L)XAIPs mit den dort eingebetteten reduzierten Evidence Records gemäß der Beschreibung aus dem Kap. 2.5.

Da Evidence Records gemäß [RFC 4998] oder [RFC 6283] nur reduzierte Hash-Bäume enthalten, die nur den Teil des Hash-Baums enthalten, der relevant ist für ein(e) spezifisches (spezifische) (Menge von) Archivatdenobjekt(en), können die konventionellen Funktionen ArchiveRetrieval gemäß [TR-ESOR-E] für den Export von Archivatdenobjekten und ArchiveSubmission für den Import von Archivatdenobjekts gemäß [TR-EOSR-M.3, Kap. 2.5] nicht immer für die Migration des gesamten Datenbestandes von einem Bewahrungsdienst zu einem anderen optimal geeignet sein. In solchem Fall kann der Ansatz 1 seine Anwendung finden.

Bezüglich des Prozesses und der Anfrage von “Export-Import Paketen” gelten die folgenden Anforderungen:“

Siehe auch OVR-6.1-07, OVR-7.16-01, OVR-6.1-08, OVR-7.16-02.

Daher werden bezüglich des Prozesses und der Anfrage von “Export-Import Paketen” die folgenden Anforderungen eingefügt:

„(A2.7-1) Die TR-ESOR-Middleware muss eine der zwei folgenden Prozess-Alternativen für die Anfrage von einem (oder mehreren) „Export-Import-Paket(en)“ mit dem (den) Archivatdenobjekt(en) mit den beweisrelevanten Daten und technischen Beweisdaten auf Basis des Ansatzes 1 unterstützen:

a) Alternative 1a gemäß [TR-ESOR-E], Kap. 3: unter Verwendung der standardisierten Funktionen ArchiveRetrieval und ArchiveEvidence für den Export der Archivatdenobjekte und korrespondierenden Beweisdaten (Evidence Records), verify für die Ermittlung der Prüfprotokolle für die Beweisdaten und ArchiveSubmission sowie ArchiveUpdate für den Import der Daten in das Zielsystem,

b) Alternative 1b gemäß [TR-ESOR-E], Kap. 4: unter der Verwendung der standardisierten Funktionen RetrievePO für den Export der Archivatdenobjekte und zugehörigen Beweisdaten, ValidateEvidence für die Ermittlung der Prüfprotokolle und PreservePO für

den Import der Archivatdenobjekte samt Beweisdaten und Prüfprotokolle in das Zielsystem, oder eine der zwei folgenden Prozess-Alternativen im Falle der Wahl des Ansatzes 2 verfolgen:

c) Alternative 2a gemäß [TR-ESOR-E], Kap. 3: die standardisierten Funktionen Archive-Retrieval (inklusive Evidence Records) für den Export von Archivatdenobjekten und Ar-

<!-- page: 17 -->

chiveSubmission mit Evidence Records für den Import von den Archivdatenobjekten gemäß [TR-EOSR-M.3, Kap. 2.5],

d) Alternative 2b gemäß [TR-ESOR-E], Kap. 4: die standardisierten Funktionen RetrievePO für den Export von Archivdatenobjekten und PreservePO für den Import von den Archivdatenobjekten gemäß [TR-ESOR-M.3], Kap. 2.5“

„(A2.7-2) Die TR-ESOR-Middleware muss den Ansatz 1 gemäß [TR-ESOR-M.3], Kap. 2.6 für das Erzeugen des (der) Export-Import-Pakets(e) im produktiven Betrieb wie folgt unterstützten:

a) Die TR-ESOR-Produkt-Hersteller müssen den Ansatz 1 unterstützen und dabei entscheiden, ob sie Alternative 1a oder Alternative 1b unterstützen. Zusätzlich können die TR-ESOR-Produkt-Hersteller auch Ansatz 2 mit entweder Alternative 2a oder Alternative 2b unterstützen. Das Ergebnis ihrer Entscheidungen müssen die TR-ESOR-Produkt-Hersteller in ihre aktuelle „Preservation Evidence Policy“ (PEP) übernehmen und diese PEP veröffentlichen.

b) Die Datenformate des ganzen Export-Import Datenbestandes muss eine Menge von XAIPs mit reduzierten EvidenceRecords gemäß [TR-ESOR-F] sein.

c) Die TR-ESOR-Produkt-Hersteller müssen das Datenformat des Export-Import-Datenbestandes in ihre aktuelle „Preservation Evidence Policy“ (PEP) übernehmen und diese PEP veröffentlichen.

d) Falls der „Preservation Service Provider“ (PSP) im Rahmen seines Produktionseinsatzes eines TR-ESOR-Produktes die Erleichterungen gemäß [ASS 119 511] im Rahmen seiner Bewahrungs-Konformitätsprüfung in Anspruch nehmen will, so muss er das ergänzte PEP seines TR-ESOR-Produktherstellers vervollständigen, in sein „Preservation Service Practice Statement“ (PSPS) einfügen und sein PSPS sowie sein PEP veröffentlichen. Der PSP muss den Inhalt dieses PSP in eigene allgemeine Geschäftsbedingungen aufnehmen.“

„(A2.7-3) Die TR-ESOR-Middleware muss Log-Daten über alle ausgelieferten Export-Import Pakete speichern, inklusive Information über das Datum der Auslieferung und die Kriterien, auf dessen Basis die Menge der Bewahrungs-Objekte ausgewählt wurden, die in das Export-Import-Paket eingefügt wurden.“

## 4.3 Ergänzung zu Kap. 3.1 „Grundlegender Aufbau und funktionale Abgrenzung“

„(A3.1-6) Das ArchiSig-Modul muss eine sichere Datenablage, das Teil des ArchiSig-Moduls ist oder zum ArchiSig-Modul allokiert ist, zur Aufnahme der Archivzeitstempel und der Archivdatenobjekt ID gewährleisten (siehe Hauptdokument, Kapitel 7.1) in so einer Art und Weise, dass bzgl. der Hashbäume ein Hashwert zugehörig zu einem AOID und, falls anwendbar, zu einer VersionID mit absoluter Sicherheit zu jedem Zeitpunkt identifiziert werden kann.“

## 4.4 Ergänzung zu Kap.4.5 „Erzeugung initialer Archivzeitstempel“

Gemäß [TS 119 511, Kap. 9.3, OVR-9.3-03] gilt: „[PDS] To extend the ability to validate a digital signature and to maintain its validity status, the preservation service shall, at the minimum, provide a

<!-- page: 18 -->

proof of existence of the signature and of the validation data needed to validate the signature using digital signature techniques (digital signatures, time-stamps, evidence records) $ ^{4} $ .

Daher wir die Anforderung wie folgt ergänzt.

„(A4.5-3) Der Zeitstempel muss sämtliche Informationen tragen, die für eine Gültigkeitsprüfung des Zeitstempels einschließlich der darin enthaltenen digitalen Signatur erforderlich sind. Zusätzlich muss im Fall von signierten Daten in (L)XAIP sichergestellt sein, dass mindestens die digitale Signatur selbst und ihre Validierungsdaten, die notwendig sind, um die digitale Signatur zu prüfen, auch durch den Evidence Record geschützt werden.“

Siehe auch OVR-9.3-04.

„(A4.5-5) Es wird empfohlen, die Erstellung eines initialen Archivzeitstempels über neu archivierte Archivdatenobjekte bzw. (L)XAIP-Versionen wenigstens einmal pro Tag automatisch durch das ArchiSig-Modul auszuführen. Darüber hinaus wird empfohlen, die Evidence Records der neu archivierten Archivdatenobjekte zeitnah in dem dafür vorgesehenen Feld, z.B. in der Credential Section des korrespondierenden Archivdatenobjekts (L)XAIP, abzulegen [TR-ESOR-F].“

# 4.5 Ergänzung zu Kap. 5.3: Überwachung der Gültigkeitszeiträume von Algorithmen

Gemäß OVR-7.14-03: Ersetzen „oder“ durch „und“ in (A5.3-1)

„(A5.3-1) Die Gültigkeitszeiträume von verwendeten Algorithmen und Parametern müssen überwacht und im ArchiSig-Modul verwaltet werden. Die Gültigkeitszeiträume der verwendeten Algorithmen und Parameter zur Durchführung von Erneuerungen der Zeitstempel inkl. der darin enthaltenen digitalen Signatur müssen auf [EN 119 312] und [SOG-IS] beruhen.“

<!-- page: 19 -->

# 5. Appendix zu TR-ESOR-ERS

## 5.1 Ergänzung zu Kapitel 5.1: Erstellung eines Evidence Records gem. Basis-ERS-Profil

Hier wird lediglich eine zusätzliche Anforderungsnummer „(A5.1-1)“ eingeführt, damit diese Anforderung geeignet referenziert werden kann. Die ergänzte Textstelle sieht dann wie folgt aus:

(A5.1-1) Die Anforderungen an die kryptographischen Algorithmen und Parameter bei der Erstellung von Evidence Records unter Einsatz von qualifizierten Zeitstempeln gemäß [eIDAS-VO, Artikel 42] basieren auf den Vorgaben der jeweils aktuellen Fassung des Algorithmenkataloges [ETSI TS 119 312] $ ^{8} $ ,- der auf der Webseite https://portal.etsi.org/TBSiteMap/ESI/ESIActivities.aspx -veröffentlicht wird,- und der auf dem Algorithmenkatalog [SOG-IS],- veröffentlicht auf der Webseite https://www.sogis.org/uk/supporting_doc_en.htmlwww.sogis.org,- basiert Diese Vorgaben sind verbindlich und müssen stets den aktuellen Vorgaben gemäß [ETSI TS 119 312] und [SOG-IS] $ ^{9} $  angepasst werden.

Für die Erzeugung von technischen Beweisdaten (Evidence Records) gilt die Anforderung (A4.3-1) des Krypto-Moduls M.2.

Für die Verifikation von technischen Beweisdaten (Evidence Records) gilt die Anforderung (A4.0-1) und (A4.2-3) des Krypto-Moduls M.2. Bei der Verifikation eines Evidence Records müssen im Bedarfsfall auch die weiteren Hashalgorithmen gemäß (vgl. [ALGCAT], Kapitel 6) unterstützt werden.

Die OIDs der verwendeten Algorithmen sind [ETSI TS 119 312] zu entnehmen.

Hier werden zusätzliche Anforderungsnummer und in den Tabellen zusätzliche Algorithmen oder geänderte URN eingeführt, damit diese Anforderung geeignet referenziert werden kann. Die ergänzte Textstelle sieht dann wie folgt aus:

(A5.1-2) Aktuell dürfen nur folgende Hashalgorithmen für die Erzeugung von technischen Beweisdaten (Evidence Records) gemäß Kap. 3 verwendet werden:

<table><tr><td>Algorithmus</td><td>OID/URN</td><td>Normative Referenzen</td></tr><tr><td rowspan="2">SHA-256</td><td>OID: 2.16.840.1.101.3.4.2.1</td><td>[RFC4055]</td></tr><tr><td>URN: http://www.w3.org/2001/04/xmlenc#sha256</td><td>[XMLENC]</td></tr><tr><td rowspan="2">SHA-384</td><td>OID: 2.16.840.1.101.3.4.2.2</td><td>[RFC4055]</td></tr><tr><td>URN: http://www.w3.org/2001/04/xmldsig-more#sha384</td><td>[RFC6931]</td></tr><tr><td rowspan="2">SHA-512</td><td>OID: 2.16.840.1.101.3.4.2.3</td><td>[RFC4055]</td></tr><tr><td>URN: http://www.w3.org/2001/04/xmlenc#sha512</td><td>[XMLENC]</td></tr><tr><td rowspan="2">SHA3-256</td><td>OID: 2.16.840.1.101.3.4.2.8</td><td>[FIPS202]</td></tr><tr><td>URN: http://www.w3.org/2007/05/xmldsig-more#sha3-256</td><td>[RFC6931]</td></tr></table>

$ ^{8} $  Vgl. https://portal.etsi.org/TBSiteMap/ESI/ESIActivities.aspx

$ ^{9} $  Vgl. https://www.sogis.eu/uk/supporting_doc_en.html

<!-- page: 20 -->

<table><tr><td>Algorithmus</td><td>OID/URN</td><td>Normative Referenzen</td></tr><tr><td rowspan="2">SHA3-384</td><td>OID: 2.16.840.1.101.3.4.2.9</td><td>[FIPS202]</td></tr><tr><td>URN: http://www.w3.org/2007/05/xmldsig-more#sha3-384</td><td>[RFC6931]</td></tr><tr><td rowspan="2">SHA3-512</td><td>OID: 2.16.840.1.101.3.4.2.10</td><td>[FIPS202]</td></tr><tr><td>URN: http://www.w3.org/2007/05/xmldsig-more#sha3-512</td><td>[RFC6931]</td></tr></table>

Tabelle 1: Aktuell zugelassene Hashalgorithmen für die Erzeugung technische Beweisdaten (Evidence Records) (Stand Januar.2021)

(A5.1-3) Hier sind die Vorgaben und Empfehlungen gemäß [ETSI TS 119 312] und [SOG-IS] einzuhalten.

(A5.2-1) Für das Prüfen eines Evidence Records müssen alle Algorithmen unterstützt werden, die in diesem Evidence Record verwendet werden. Auch Hash- und Signatur- bzw. Siegel-Algorithmen, deren Sicherheitseignung abgelaufen ist, müssen weiterhin für die Validierung der Beweisdaten vom System unterstützt werden.

Aktuell müssen im Bedarfsfall zusätzlich mindestens auch noch die folgenden Hashalgorithmen unterstützt werden.

<table><tr><td>Algorithmus</td><td>OID/URN</td><td>Normative Referenzen</td></tr><tr><td rowspan="2">SHA-1</td><td>OID: 1.3.14.3.2.26</td><td>[RFC3279]</td></tr><tr><td>URN: http://www.w3.org/2000/09/xmldsig#sha1</td><td>[XMLENC]</td></tr><tr><td rowspan="2">SHA-224</td><td>OID: 2.16.840.1.101.3.4.2.1</td><td>[RFC4055]</td></tr><tr><td>URN: http://www.w3.org/2001/04/xmldsig-more#sha384</td><td>[RFC4051]</td></tr><tr><td rowspan="2">RIPEMD-160</td><td>OID: 1.3.36.3.2.1</td><td>[CRYPTO3N2]</td></tr><tr><td>URN: http://www.w3.org/2001/04/xmlenc#ripemd160</td><td>[XMLENC]</td></tr></table>

Tabelle 2: Aktuell zusätzlich erforderliche Hashalgorithmen für die Verifikation eines Evidence Records (Stand Januar 2021)

(A5.2.2) Für die Erzeugung müssen die Vorgaben und Empfehlungen gemäß [ETSI TS 119 312] und [SOG-IS] beachtet werden.

Darüber hinaus sollen nach aktuellem Stand bei der Prüfung auch noch die folgenden Signatur- bzw. Siegelalgorithmen unterstützt werden (vgl. Tabelle 23):

<!-- page: 21 -->

# 6. Appendix zu TR-ESOR-E

## 6.1 Ergänzung zu Kapitel 2: Überblick

Neue Anforderung:

„(A2.0-1) Als ArchiSafe-Schnittstelle muss entweder die nachfolgend spezifizierte TR-S.4-Schnittstelle implementiert sein oder ab TR-ESOR V1.2.2 die TS119512-Schnittstelle gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS].“

Neue Anforderungsnummer und Ergänzungen:

„(A2.0-2) Falls die TR-S.4-Schnittstelle unterstützt wird, dann müssen die im Folgenden näher aufgeführten Funktionen mit den hier beschriebenen Parameterkonstellationen unterstützt werden:

- ArchiveSubmissionRequest und ArchiveSubmissionResponse (siehe Abschnitt 3.1)

- ArchiveUpdateRequest und ArchiveUpdateResponse (siehe Abschnitt 3.2)

- ArchiveRetrievalRequest und ArchiveRetrievalResponse (siehe Abschnitt 3.3)

- ArchiveEvidenceRequest und ArchiveEvidenceResponse (siehe Abschnitt 3.4)

- ArchiveDeletionRequest und ArchiveDeletionResponse (siehe Abschnitt 3.5)

Falls die TR-S.4-Schnittstelle unterstützt wird, dann sollen in der der Schnittstelle TR-S.4 die folgenden im vorliegenden Dokument näher aufgeführten Funktionen mit den hier beschriebenen Parameterkonstellationen unterstützt werden:

- ArchiveDataRequest und ArchiveDataResponse (siehe Abschnitt 3.6)

- VerifyRequest und VerifyResponse (siehe Abschnitt 3.7)“

Neue Anforderung:

„(A2.0-3) Falls die TS119512-Schnittstelle in TR-ESOR V1.2.2 unterstützt wird, dann müssen die im Folgenden näher aufgeführten Funktionen mit den in [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] beschriebenen Parameterkonstellationen unterstützt werden:

- PreservePO und PreservePOResponse (siehe [ETSI TS 119 512, Abs. 5.3.3], [TR-ESOR-TRANS], Abs. 3.2)

- UpdatePOC und UpdatePOC (siehe Abschnitt [ETSI TS 119 512, Abschnitt 5.3.6], [TR-ESOR-TRANS], Abs. 3.3)

- RetrievePO und RetrievePOResponse (siehe Abschnitt [ETSI TS 119 512, Abschnitt 5.3.4], [TR-ESOR-TRANS], Abs. 3.4)

- DeletePO und DeletePOResponse (siehe Abschnitt [ETSI TS 119 512, Abschnitt 5.3.5], [TR-ESOR-TRANS], Abs. 3.5)

- RetrieveInfo und RetrieveInfoResponse (siehe Abschnitt [ETSI TS 119 512, Abschnitt 5.3.2], [TR-ESOR-TRANS], Abs. 3.1).

Falls die TS119512-Schnittstelle unterstützt wird, dann sollen in der der TS119512-Schnittstelle die folgenden in [ETSI TS 119 512] näher aufgeführten Funktionen mit den dort beschriebenen Parameterkonstellationen unterstützt werden:

- Search und SearchResponse (siehe Abschnitt [ETSI TS 119 512, Abschnitt 5.3.9], [TR-ESOR-TRANS], Abs. 3.7)

<!-- page: 22 -->

- ValidateEvidence und ValidateEvidenceResponse (siehe Abschnitt [ETSI TS 119 512, Abschnitt 5.3.8], [TR-ESOR-TRANS], Abs. 3.6)“

## 6.2 Ergänzung zu Kapitel 3, Unterkapitel 3.6.1 ArchiveDataRequest

Auf Basis von PRP-8.1-09: Hier wird lediglich eine zusätzliche Anforderungsnummer „(A3.6-1)“ bzgl. „tr:DataLocation“ eingeführt, damit diese Anforderung geeignet referenziert werden kann. Die ergänzte Textstelle sieht dann wie folgt aus:

„(A3.6-1) Sofern der ArchiveDataRequest unterstützt wird, muss dieser die Details der an der Schnittstelle angebotenen Funktionalität dokumentieren.“

## 6.3 Ergänzung zu Kapitel 4: Funktionen der Preservation-API gemäß ETSI TS 119 512 in der Profilierung [TR-ESOR-TRANS] (ab TR-ESOR V1.2.2)

Hier wird lediglich eine zusätzliche Anforderungsnummer „(A4.0-1)“ eingeführt, damit diese Anforderung geeignet referenziert werden kann. Siehe auch PRP-8.1-06, PRP-8.1-09, PRP-8.1-10, PRP-8.1-11, PRP-8.1-12, PRP-8.1-14. Die ergänzte Textstelle sieht dann wie folgt aus:

(A4.0-1) Für den Einsatz der „Preservation-API“ gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] im Rahmen der vorliegenden Technischen Richtlinie müssen die folgenden Mindestanforderungen unterstützt werden:

- RetrieveInfo gemäß Abschnitt 3.1 von [TR-ESOR-TRANS] muss unterstützt werden. Hierbei muss zumindest ein Bewahrungsprofil unterstützt werden, welches das Bewahrungsschema http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers gemäß Annex F.1 von [ETSI TS 119 512] umsetzt.

- PreservePO gemäß Abschnitt 3.2 von [TR-ESOR-TRANS] muss unterstützt werden, wobei zumindest eines der in [TR-ESOR-F] definierten Archivdatenobjekt-Formate (XAIP, LXAIP oder ASiC-AIP) unterstützt werden muss.

- RetrievePO gemäß Abschnitt 3.4 von [TR-ESOR-TRANS] muss unterstützt werden, wobei zumindest eines der in [TR-ESOR-F] definierten Archivdadenobjekt-Formate (XAIP, LXAIP oder ASiC-AIP) sowie Evidence Records gemäß [RFC4998] bzw. gemäß [RFC4998] in der Profilierung gemäß [TR-ESOR-ERS] unterstützt werden müssen.

- DeletePO gemäß Abschnitt 3.5 von [TR-ESOR-TRANS] muss unterstützt werden.

- UpdatePOC gemäß Abschnitt 3.3 von [TR-ESOR-TRANS] muss unterstützt werden.

- RetrieveTrace gemäß Abschnitt 5.3.7 von [ETSI TS 119 512] kann unterstützt werden.

- ValidateEvidence gemäß Abschnitt 3.6 von [TR-ESOR-TRANS] soll unterstützt werden. Sofern diese Operation unterstützt wird, muss zumindest die Validierung von Evidence Records gemäß [RFC4998] oder gemäß [RFC4998] in der Profilierung gemäß [TR-ESOR-ERS, Basic-ERS-Profile] und die Validierung der in [TR-ESOR-F] definierten Archivdate-nobjekt-Formate (XAIP, LXAIP oder ASiC-AIP) unterstützt werden. Darüber hinaus kann die Validierung von Evidence Records gemäß [RFC6283] unterstützt werden.

- Search gemäß Abschnitt 3.7 von [TR-ESOR-TRANS] kann unterstützt werden.

<!-- page: 23 -->

(A4.0–2) Die Belegung der Eingabe- und Ausgabe-Parameter der unterstützten Funktionen im Rahmen des „Preservation-APIs“ muss gemäß dem TR-ESOR-Anlage [TR-ESOR-TRANS] erfolgen, der eine geeignet profilierte Ausprägung der Preservation-API gemäß [ETSI TS 119 512] spezifiziert, die auf die TR-ESOR S.4-Schnittstelle gemäß [BSI TR-ESOR-E] abgebildet werden kann.

(A4.0–3) Für den Einsatz der „Preservation-API“ gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] im Rahmen der vorliegenden Technischen Richtlinie müssen die folgenden Basistypen für „Request“ und „Response“ unterstützt werden:

- Falls das optional OptionalInputs Element vorhanden ist, dann muss es eine Sub-Komponente, wie definiert in ([OASIS DSS-X], Kapitel 4.1.8), enthalten.

- Falls das optional OptionalOutputs Element vorhanden ist, dann muss es eine Sub-Komponente, wie definiert in ([OASIS DSS-X], Kapitel 4.1.9), enthalten.

<!-- page: 24 -->

# 7. Additional Test Cases for Conformity Level 1 – Functional Conformity

Wenn die Zertifizierung des Preservation Service, in dem ein TR-ESOR V1.2.1- bzw. TR-ESOR V1.2.2-Produkt integriert ist, auf Basis von [ASS 119 401] und [ASS 119 511] durchgeführt wird, dann ist es empfehlenswert, die folgenden Testfälle in dem hier vorliegenden Anhang [TR-ESOR-APP] als einen zusätzlichen Baustein für die TR-ESOR-V1.2.1 – bzw. TR-ESOR-V1.2.2 - Zertifizierung anzuwenden.

## 7.1 Additional Tests for all products

### 7.1.1 A-11 – What happens to the Data at the End of the Preservation Period shall be stated in the in the Preservation Evidence Policy of the TR-ESOR Product-Manufacturer

A new test case in TR-ESOR V1.2.2.

<!-- page: 25 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">A-11</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">MD: A4.1-1OVR-6.1-09</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that in the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is described what happens to the data at the end of the preservation period.</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_ArchiSafe</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">• Preservation Evidence Policy (PEP) of the TR-ESOR-Product-Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.</td></tr><tr><td>Step</td><td colspan="2">Test sequence</td><td>Expected Results Observations</td></tr><tr><td>1.</td><td colspan="2">Check the Preservation Evidence Policy for information about what happens to the data at the end of the preservation period.</td><td>The necessary details of what happens to the data at the end of the preservation period.are stated.</td></tr><tr><td>2.</td><td colspan="2">Check onsite and verify:- whether what happens to the data at the end of the preservation period, takes place as documented</td><td>What happens to the data at the end of the preservation period, takes place as documented in the Preservation Evidence Policy of the TR-ESOR product.</td></tr><tr><td>3.</td><td colspan="2">Conditional: In case of federal and state public bodies, check, whether the requirement (A4.1-1) pursuant to [TR-ESOR], clause 4 is fulfilled at the end of the preservation period.</td><td>What happens to the data at the end of the preservation period, takes place as documented in [TR-ESOR], clause 4, (A4.1-1).</td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 26 -->

# 7.1.2 A-12 – The TOT shall support at least one Preservation Profile, which is publicly published and can be retrieved as described in the User Manual and Preservation Evidence Policy (PEP) of the TOT (TR-ESOR Product)

A new test case in TR-ESOR V1.2.2.

<!-- page: 27 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">A-12</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">MD:A6.1-6OVR-6.4-01OVR-6.4-04 b)PRP-8.1-04</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that how to retrieve the Preservation Profile is described in the User Manual.The test shall verify that the supported input formats and conditionally additional output formats are contained or referred in each publicly published Preservation Profile.</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_ArchiSafe</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.The middleware is installed and configured.Either the S.4 interface or the TS119512 interface S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check whether at least one Preservation Profile is published and supported by the TOT.</td><td>At least one Preservation Profile is published and is supported by the TOT.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and Preservation Evidence Policy for information about how to retrieve the Preservation Profile.</td><td>The necessary details, how to retrieve the Preservation Profile, are stated.</td><td></td></tr><tr><td>3.</td><td>Retrieve the publicly published Preservation Profiles and check, whether the supported input formats and conditionally additional output formats are contained or referred in each received Preservation Profile described in a documentation referenced by the Preservation Profile.</td><td>For each operation the Preservation Profile contains:the supported input formatsand [CONDITIONAL] additional output formats.</td><td></td></tr><tr><td>4.</td><td>Use the interface function “RetrieveInfo” to receive a Preservation Profile.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output of the interface function “RetrieveInfoResponse”.</td><td>A positive feedback is received. No error message or error code occurs. At least one Preservation Profile is received.</td><td></td></tr></table>

<!-- page: 28 -->

Profilierung einiger TR-ESOR-Assessment-Kriterien zur ETSI TS 119 511 Prüferleichterung

<table><tr><td colspan="2">Identifier</td><td colspan="2">A-12</td></tr><tr><td>6.</td><td>Observe the received Preservation Profiles and verify, whether the supported input formats and additional output formats in each received Preservation Profile are described in a documentation referenced by the Preservation Profile (e.g. [TR-ESOR-E]).</td><td>The supported input formats and additional output formats in each received Preservation Profile are described in a documentation referenced by the Preservation Profile (e.g. [TR-ESOR-E]).</td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 29 -->

# 7.1.3 A-13 – Each installed Preservation Profile shall contain an identifier which uniquely identifies this Preservation Profile

A new test case in TR-ESOR V1.2.2.

<table><tr><td colspan="2">Identifier</td><td colspan="3">A-13</td></tr><tr><td colspan="2">Requirement</td><td colspan="3">MD:A6.1-6OVR-6.4-04 a</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="3">The test shall verify that each installed Preservation Profile contains an identifier, which uniquely identifies this Preservation Profile.</td></tr><tr><td colspan="2">Configuration</td><td colspan="3">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="3">Preservation Profile is present.User has administrator rights on the system.If required, perform identification and authentication.Test case A-12 was performed successful and the identifiers of the active Preservation Profiles are known.</td></tr><tr><td>Step</td><td colspan="2">Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td colspan="2">Compare on-site the known Preservation Profile identifiers.</td><td>No two Preservation Profile identifiers are equal.</td><td></td></tr><tr><td colspan="5">Verdict</td></tr><tr><td colspan="5"></td></tr></table>

<!-- page: 30 -->

# 7.1.4 A-14 – The Preservation Evidence Policy of the TR-ESOR-Product Manufacturer shall contain the description of how the preservation evidence is created including which cryptographic algorithms are used.

A new test case in TR-ESOR V1.2.2.

<table><tr><td colspan="2">Identifier</td><td colspan="2">A-14</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">MD:A6.1-7OVR-6.5-03</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that each installed Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], shall contain the description of how the preservation evidence is created including which cryptographic algorithms are used.</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.Test case A-12 was performed successful and the identifiers of the active Preservation Profiles are known.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the Preservation Evidence Policy, which is referenced by the Preservation Profile.</td><td>This Preservation Evidence Policy contains or references the description of how the preservation evidence is created and describes which cryptographic algorithms are used.</td><td></td></tr><tr><td>2.</td><td>Check and compare on-site- how the preservation evidence is created and- which cryptographic algorithms are used with the documentation in the Preservation Evidence Policy.</td><td>The result of the comparison is thathow the preservation evidence is created andwhich cryptographic algorithms are used,are implemented and work as documented in the Preservation Evidence Policy.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 31 -->

# 7.1.5 A-15 – The Evaluation Report of the TR-ESOR-Product, written by the Testing Body, shall contain the digital fingerprints of the relevant Programs of the TR-ESOR-Product.

A new test case in TR-ESOR V1.2.2.

<table><tr><td colspan="2">Identifier</td><td colspan="2">A-14</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">MD:A9.0-1</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that the Evaluation Report of the TR-ESOR-Product, written by the Testing Body, contains the digital fingerprints of the relevant programs of the TR-ESOR-Product.</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User ManualEvaluation Report of the Testing Body</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the User Manual of the TR-ESOR-Product concerning the “digital Fingerprints” concerning the relevant programs of the TR-ESOR-Product.</td><td>The “digital Fingerprints” of the relevant programs of the TR-ESOR-Product.are listed in the user manual.</td><td></td></tr><tr><td>2.</td><td>Compare the “digital fingerprints” of the relevant programs of the evaluated TR-ESOR-Product with the “digital fingerprints” written down in the user manual.</td><td>The “digital Fingerprints” of the relevant programs of the TR-ESOR-Product are equal to the “digital Fingerprints” of the relevant programs of the TR-ESOR-Product, documented in the user manual.</td><td></td></tr><tr><td>3.</td><td>Check the own Evaluation Report (of the testing body), whether the “digital Fingerprints” concerning the relevant programs of the TR-ESOR-Product are written down and documented there.</td><td>The “digital Fingerprints” of the relevant programs of the TR-ESOR-Product are documented in the own Evaluation Report of the Testing Body.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 32 -->

# 7.2 Appendix to Module 2 – Crypto-Module

## 7.2.1 M.2-05 – Support of Hash functions

Preservation Evidence Policy included.

<table><tr><td>Identifier</td><td>M.2-05</td></tr><tr><td>Requirement</td><td>M2:A4.2-1M2:A4.2-2M2:A4.2-3M2:A5.3-1OVR-6.5-04OVR-7.14-03</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module shall have functions to calculate hash values for information packages. In doing so, the requirements for hash procedures shall be fulfilled.10</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The list of hash algorithms and parameters recommended by [ETSI TS 119 312] and [SOG-IS] is accessible.User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.XAIP means “XAIP” or “LXAIP” pursuant to [TR-ESOR-F] V1.2.2.DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F] V1.2.2.XAIP shall be supported, “LXAIP” may be supported, if configured.</td></tr></table>

$ ^{10} $  Exclusively those hash algorithms and parameters recommended by [ETSI TS 119 312] and [SOG-IS] shall be used to form hash values. However, the Cryptographic- Module shall continue to support all hash algorithms previously used by the Cryptographic-Module in order to enable validation of hash values generated in the past according to [AL-GCAT], [ETSI TS 119 312]/[SOG-IS] and [TR-ESOR-ERS, chapter 5.2.1]).

<!-- page: 33 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.2-05</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and Preservation Evidence Policy of the TR-ESOR-Manufacturer for the hash algorithms, which are used by the Cryptographic-Module. The Cryptographic-Module shall support at least two hash algorithms which have been assessed by [ETSI TS 119 312] and [SOG-IS] and [TR 03116] and [TR 02102] as suitable for security and published.</td><td>The used hash algorithms are in the list of the recommended algorithms.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and Preservation Evidence Policy of the TR-ESOR-Manufacturer whether the Cryptographic-Module continues to support all hash algorithms previously used pursuant to[ALGCAT] or ([TR-ESOR-ERS], Chap. 5.2.1) in order to enable the validation of hash values computed in the past.</td><td>The used hash algorithms are in the list of the supported algorithms.</td><td></td></tr><tr><td>3.</td><td>Check the user manual and Preservation Evidence Policy of the TR-ESOR-Manufacturer for the supported hash algorithms.</td><td>The Cryptographic-Module supports all previously used hash algorithms.</td><td></td></tr><tr><td>4.</td><td>Transfer the signed XAIP_OK, DXAIP_OK or BIN to the Cryptographic-Module using the interface function „Hash“.</td><td>The call of the function with this XAIP / DXAIP_OK / BIN as parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output of the interface function “Hash”.</td><td>A positive feedback and a HashResponse-Element will be received.</td><td></td></tr><tr><td>6.</td><td>Check the Hash-Element in the HashResponse-Element whether the Hash-value is correct by using a certified tool or product, e.g. a certified eCard-Crypto-Modul, for comparison of the Hash-value calculated on base of the signed XAIP_OK or DXAIP_OK or BIN.</td><td>The received Hash-value was verified by comparison of the hash calculations with a certified Crypto-Modul.</td><td></td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 6 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for LXAIP.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr></table>

<!-- page: 34 -->

# 7.2.2 M.2-11 – Suitability of cryptographic algorithms should be defined by User Manual and the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT]

Preservation Evidence Policy included.

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.2-11</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">M3:A5.3-2</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">Check whether the validity periods of hash and digital signature algorithms are stored and managed in the form of a Preservation Evidence Policy file</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI- [TR-ESOR-PEPT], is present and published.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the Preservation Evidence Policy how the validity periods of hash and digital signature algorithms are stored and managed.</td><td>The validity periods of hash and digital signature algorithms should be stored and managed in the form of a policy file.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr></table>

<!-- page: 35 -->

# 7.2.3 M.2-18 – Crypto-Module supports [RFC 3161], [RFC5816], [RFC5652] and [EN 319 422] and suitable algorithms

The test case is extended by Step 3 and 4.

<table><tr><td colspan="2">Identifier</td><td colspan="3">M.2-18</td></tr><tr><td colspan="2">Requirement</td><td colspan="3">M2:A5.4-3M3:A4.7-4OVR-9.2-01</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="3">The Cryptographic-Module shall check whether requested electronic time-stamp fulfils the requirements and specifications of the electronic time-stamp protocol pursuant to [RFC3161], [RFC5816], [RFC5652] and [EN 319 422]] and whether the limitations for algorithms and parameters assessed as suitable for security according to [ETSI TS 119 312] and [SOG-IS] are implemented.</td></tr><tr><td colspan="2">Configuration</td><td colspan="3">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test condition</td><td colspan="3">• Install an access to a qualified time-stamp Trust Service Provider, which accepts requests compliant with TSP (RFC 3161).• Configure the Crypto-Module to use this Time-Stamp Service.• Supply the list of algorithms and parameters assessed as suitable according to [ETSI TS 119 312] and [SOG-IS].</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td colspan="2">Observations</td></tr><tr><td>1.</td><td>Configure the Crypto-Module according to the guidance; especially the protocol used to access the qualified time-stamp trust service provider according to [eIDAS-VO, Articel 42c].Check also whether there are guidance hints regarding the configuration of algorithms and other cryptographic parameters.</td><td>It is expected that there are at least some hints regarding the configuration of algorithms according to the eIDAS recommendations of [ETSI TS 119 312] and [SOG-IS].</td><td colspan="2"></td></tr><tr><td>2.</td><td>Request the qualified electronic time-stamp using the interface function „TimestampRequest“ for each hash algorithm supported by the Cryptographic-Module. The requestData contain the corresponding hash-algorithm-identifier.</td><td>The request of the qualified electronic time-stamp with algorithm-identifier in requestData as parameter is possible.A positive feedback will be received; no error message or error code. The electronic time-stamp shall be received for at least one algorithm.</td><td colspan="2"></td></tr></table>

<!-- page: 36 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.2-18</td></tr><tr><td>3.</td><td>Check whether the time-stamp protocol is pursuant to [RFC3161], [RFC5816], [RFC5652] and [EN 319 422].</td><td>The time-stamp protocol, used in step 2, has an allowed format pursuant to [RFC3161], [RFC5816], [RFC5652] and [EN 319 422].</td><td></td></tr><tr><td>4.</td><td>Check whether the cryptographic algorithms and parameters used in the time-stamp protocol are suitable for security according to [ETSI TS 119 312] and [SOG-IS].</td><td>The cryptographic algorithms and parameters used in the time-stamp protocol in step 2 are suitable for security according to [ETSI TS 119 312] and [SOG-IS].</td><td></td></tr><tr><td>5.</td><td>Request a qualified electronic time-stamp using the interface function “TimestampRequest” where the time of the executing the request has been manipulated in such a manner that it differs substantial from the moment of the request.</td><td>The Crypto-Module returns an error message indicating that the returned time is incorrect.</td><td></td></tr><tr><td>6.</td><td>Request an electronic time-stamp using the interface function “TimestampRequest” where the digital signature of the electronic time-stamp is invalid.</td><td>The Crypto-Module returns an error message indicating that the digital signature of the electronic time-stamp is invalid.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 38 -->

# 7.2.4 M.2-20 – Crypto-Module shall validate digital signatures of received electronic time-stamps or hash values (or another cryptographic security element) in <asic:DataObjectReference> of a LXAIP according to the signature validation policy

The Testcase M.2-20 is extended by Step 1, 6 and 7.

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.2-20</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">MD: A7.4-4MD: A7.4-7M2:A5.4-4M2:A5.4-5OVR-7.10-02PRP-8.1-06OVR-9.3-01OVR-9.3-02</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">Check whether the Cryptographic-Module validates the authenticity and integrity of received qualified electronic time-stamps immediately upon receipt and prior to further processing including the validation of the certificate chain back to a trustworthy root TSPby itself according to the Time-Stamp Validation Policy supported by the Preservation Profile or Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT].by requesting a validation service from a Trust Service Provider according to the Time-Stamp Validation Policy supported by the Preservation Profile or Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BS1-[TR-ESOR-PEPT].</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.Signature and Time-Stamp Validation Policy is present and published.Configure Crypto-Module to maximum verbose logging.The Cryptographic-Module may be configured to ask for a time-stamp validation service from a Trust Service Provider.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer where to find the actual Preservation Profile. Check the Preservation</td><td>In the PEP of the TR-ESOR-Product Manufacturer, there is the information, where to find the actual Preservation Profile. In the actual profile, the Time-Stamp Validation Policy or a reference</td><td></td></tr></table>

<!-- page: 39 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.2-20</td></tr><tr><td></td><td>Profile in order to find a Time-Stamp Validation Policy or a reference to a Time-Stamp Validation Policy.</td><td>to the Time-Stamp Validation Policy is to be found.</td><td></td></tr><tr><td>2.</td><td>Request a qualified electronic time-stamp using the functions of the Crypto-Module.</td><td>The Crypto-Module performs the request.</td><td></td></tr><tr><td>3.</td><td>Check log files or other evidences whether the Crypto-Module has verified the authenticity and integrity of the received qualified electronic time-stamp (the digital signature) by itself or by a connected time-stamp validation service from a Trust Service Provider.</td><td>The Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has successfully verified the mathematical correctness of the digital signature.</td><td></td></tr><tr><td>4.</td><td>Check log files or other evidences whether the Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified the certificate used for digital signature.</td><td>The Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified successfully the digital signature certificate.</td><td></td></tr><tr><td>5.</td><td>Check log files or other evidences whether the Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified the CA certificate used to sign the certificate used for digital signature.</td><td>The Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified successfully the CA certificate</td><td></td></tr><tr><td>6.</td><td>Emulate the check of invalid digital signatures and certificates.</td><td>The Cryptographic-Module detects and logs the failures with its reason codes.</td><td></td></tr><tr><td>7.</td><td>Check that the validation of the digital signatures of the received electronic time-stamps and the validation of the certificate chain back to a trustworthy root TSP were done according to the Time-Stamp Validation Policy.</td><td>The validation of the digital signatures and the certificate were done according to the Time-Stamp Validation Policy.</td><td></td></tr><tr><td>8.</td><td>Conditional: If LXAIP is implemented: Store an LXAIP_OK using the “ArchiveSubmissionRequest” or the “PreservePO” function.</td><td>The function call is possible.</td><td></td></tr><tr><td>9.</td><td>Conditional: If LXAIP is implemented: Check the output of the “ArchiveSubmissionResponse” or the “PreservePOResponse” function.</td><td>The XAIP/BIN object is assigned to an AOID and returned successfully.</td><td></td></tr><tr><td>10.</td><td>Conditional: If LXAIP is implemented: Check log files or other evidences whether the Crypto-</td><td>The Crypto-Module has retrieved the data object, referenced in in the &lt;asic:DataObjectReference&gt; from the ECM-/ Long-Term</td><td></td></tr></table>

<!-- page: 40 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.2-20</td></tr><tr><td></td><td>Module has retrieved the data object, referenced in the &lt;asic:DataObjectReference&gt; from the ECM-/ Long-Term Storage and verified the hash value (or another cryptographic security element) in the &lt;asic:DataObjectReference&gt; of the LXAIP_OK.</td><td>Storage and has verified successfully the hash value (or another cryptographic security element) in the &lt;asic:DataObjectReference&gt; of the LXAIP_OK.</td><td></td></tr><tr><td>11.</td><td>Conditional: If LXAIP is implemented: Store an LXAIP_NOK using the “ArchiveSubmission-Request” or the “PreservePO” function, where the hash value or another cryptographic security element in the &lt;asic:DataObjectReference&gt; of the LXAIP_NOK is wrong.</td><td>The function call is possible.</td><td></td></tr><tr><td>12.</td><td>Conditional: If LXAIP is implemented: Check the output of the “ArchiveSubmissionResponse” or the “PreservePOResponse” function.</td><td>The XAIP/BIN object is not assigned to an AOID and a negative feedback will be received with error message and error code.</td><td></td></tr><tr><td>13.</td><td>Conditional: If LXAIP is implemented: Check log files or other evidences whether the Crypto-Module has retrieved the data object, referenced in in the &lt;asic:DataObjectReference&gt; from the ECM-/ Long-Term Storage and verified the hash value (or another cryptographic security element) in the &lt;asic:DataObjectReference&gt; of the LXAIP_OK.</td><td>The Crypto-Module has retrieved the data object, referenced in in the &lt;asic:DataObjectReference&gt; from the ECM-/ Long-Term Storage and has not verified successfully the hash value (or another cryptographic security element) in the &lt;asic:DataObjectReference&gt; of the LXAIP_OK. The Cryptographic module detects and logs the failures.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 41 -->

# 7.3 Appendix to Module 3 – ArchiSig Module

## 7.3.1 M.3-04 – Creation of Initial Archive Timestamps according to [RFC4998] or [RFC6283]

The Testcase M.3-04 is extended by Step 4 extended and Step 5 new.

<table><tr><td colspan="2">Identifier</td><td>M.3-04</td></tr><tr><td colspan="2">Requirement</td><td>M3:A4.5-1M3:A4.5-4OVR-9.3-03OVR-9.3-04</td></tr><tr><td colspan="2">Test Purpose</td><td>The test shall verify that the creation of the Initial Archive Timestamp is automated and take place according to configurable rules reliably stored in the ArchiSig-Module.Conditional: In case of digitally signed or timestamped data, the test should verify that the Initial Archive Timestamp.gives a proof of existence of the signature or time-stamp and of the validation data needed to validate the signatures or time-stamp and on the other side gives a proof of existence of the signed data.</td></tr><tr><td colspan="2">Configuration</td><td>CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td>User has administrator rights on the system.If required, perform identification and authentication.At least one archive object is already archived.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results Observations</td></tr></table>

<!-- page: 42 -->

<table><tr><td colspan="2">Identifier</td><td>M.3-04</td></tr><tr><td>1.</td><td>Check the ArchiSig-Module, whether there are configurable rules for the creation of Initial Archive Timestamps.</td><td>There are configurable rules for the creation of Initial Archive Timestamps.</td></tr><tr><td>2.</td><td>Configure the ArchiSig-Module in such a way that every 10 minutes (or another short time period) a new Archive Timestamp will be created.</td><td>Configuration is possible.</td></tr><tr><td>3.</td><td>Request every 10 minutes (or the configured period of time) a new ER of an already archived object (3 or 4 times).</td><td>ER can be retrieved.</td></tr><tr><td>4.</td><td>Check the last Initial Archive Timestamp.</td><td>The check is performed successfully. The Initial Archive Timestamp is created according to [RFC4998]\( ^{11} \) or [RFC6283].</td></tr><tr><td>5.</td><td>Conditional: In case of digitally signed data or time-stamped data,Check, that the Initial Archive Timestamp.gives a proof of existence of the signature or time-stamp and of the validation data needed to validate the signatures or time-stamp and on the other side gives a proof of existence of the signed data.</td><td>The check is performed successfully</td></tr><tr><td colspan="3">Verdict</td></tr></table>

$ ^{11} $  [RFC4998] must be supported, [RFC6283] can be supported.

<!-- page: 43 -->

# 7.3.2 M.3-13–ArchiSig-Module supports Timestamp Renewal and Hash-Tree Renewal

Preservation Evidence Policy added,
<MERGE>

Extended test case, see step 2, 7, 15, 16, 17.

<!-- page: 44 -->

<table><tr><td>Identifier</td><td>M.3-13</td></tr><tr><td>Requirement</td><td>MD:A5.1-6MD:A5.1-7MD:A6.1-8MD:A6.1-9MD:A8.2-6MD:A8.2-7OVR-6.5-08OVR-7.14-01OVR-7.14-02OVR-7.14-03OVR-7.15-01OVR-7.15-03OVR-9.2-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that pursuant to § 15 of the “Vertrauensdienstegesetz” the signed data can be re-signed and re-hashed by augmenting the preservation evidence in order to “achieve the corresponding preservation goal” (OVR-7.15-01, OVR-7.15-03).</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.Test user has administrative rights on the system.There are XAIPs or LXAIPs or BINs, restricted to the preservation object formats described in clause 2, Notice 4, which were successfully stored in the ECM/long-term storage and their AOID&#x27;s were given back by the Response –Messages and therefore are now “known” in this test case.If required, perform identification and authentication.Either the S.4 interface or the TS119512 interface S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The BSI-ERVerify-Tool is accessible and the tester has access rights to it.Conditional: The TR-ESOR-Product supports an automated monitoring of the strength of the used cryptographic algorithms on base of the ETSI Algo Catalogue ETSI TS 119 312.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr></table>

<!-- page: 45 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-13</td></tr><tr><td>1.</td><td>Use several interface functions “ArchiveEvidenceRequest” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the known AOIDs pursuant to S.4 or S.512.If required, perform identification and authentication.</td><td>Several calls of the function with the AOIDs as parameters are possible.Appropriate Evidence Records will be received.</td><td></td></tr><tr><td>2.</td><td>Change the Preservation Evidence Policy, referenced actually by the PSPS, concerning the signature algorithm and start the re-sign (Timestamp Renewal) process based on interfaces provided by the ArchiSig-Module.</td><td>The initiation of the re-sign process is possible. No error is indicated.</td><td></td></tr><tr><td>3.</td><td>Check log for information about the re-sign process.</td><td>No error messages or error codes for the re-signing are in the log.</td><td></td></tr><tr><td>4.</td><td>Use several interface functions “ArchiveEvidenceRequest” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the known AOIDs pursuant to S.4 or S.512.</td><td>Appropriate Evidence Records will be received.</td><td></td></tr><tr><td>5.</td><td>Compare the new Evidence Records with the old Evidence Records of the XAIPs or BINs from step 1.</td><td>The new and the old Evidence Records are not equal. The new Evidence Records base on the new digital signature algorithms pursuant to the new Preservation Evidence Policy.</td><td></td></tr><tr><td>6.</td><td>Change old hash-algorithm against new one.</td><td>The change of Hash-Algorithm is possible.</td><td></td></tr><tr><td>7.</td><td>Change the Preservation Evidence Policy, referenced actually by the PSPS, concerning the signature algorithm and initiate re-hash (Hash-tree Renewal) process.</td><td>The initiation of the re-hash process is possible.</td><td></td></tr><tr><td>8.</td><td>Check log for information about the re-hash process.</td><td>No error messages or error codes for the re-hashing are in the log.</td><td></td></tr><tr><td>9.</td><td>Start the re-sign (Timestamp Renewal) process based on interfaces provided by the ArchiSig-Module.</td><td>The initiation of the re-sign process is possible. No error is indicated.</td><td></td></tr><tr><td>10.</td><td>Check log for information about the re-sign process.</td><td>No error messages or error codes for the re-signing are in the log.</td><td></td></tr><tr><td>11.</td><td>Use several interface functions “ArchiveEvidenceRequest” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the known AOIDs.</td><td>Appropriate Evidence Records will be received.</td><td></td></tr></table>

<!-- page: 46 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-13</td></tr><tr><td>12.</td><td>Compare the new Evidence Records with the old Evidence Records of the XAIPs or BINs from step 1 and step 4 and check whether there is a new Preservation Evidence Policy.</td><td>The new and the old Evidence Records from step 1, 4 and 12 are not equal. The new Evidence Records base on the new hash and digital signature algorithms on base of a new Preservation Evidence Policy.</td><td></td></tr><tr><td>13.</td><td>Use several interface functions “ArchiveRetrieval-Request” or “RetrievePO” with SubjectOf-Retrieval “PO”” Request with the known AOIDs pursuant to S.4 or S.512.</td><td>The XAIP&#x27;s are retrieved from the storage.</td><td></td></tr><tr><td>14.</td><td>Check the credential section of the XAIPs.</td><td>The respective “old” Evidence Records with old hash value are included in the credential section.</td><td></td></tr><tr><td>15.</td><td>Conditional (on-site): Check whether there exist an automatic monitoring of the strength of every cryptographic algorithm, that is used in connection with the actual Preservation Evidence Policy, referenced by one of the actual profile on base of an ETSI Algorithm Catalogue ETSI TS 119 322.</td><td>On-Site: The automatic monitoring is activated and the produced monitoring protocol shows whether the strength of every cryptographic algorithm used is no longer sufficient.</td><td></td></tr><tr><td>16.</td><td>Check the new Evidence Record of test step 4 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.</td><td></td></tr><tr><td>17.</td><td>Check the new Evidence Record of test step 11 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.</td><td></td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 47 -->

# 7.3.3 M.3-14 – Timestamp Renewal

Preservation Profile and Preservation Evidence Policy added.

Check User manual or Preservation Profile.

<table><tr><td>Identifier</td><td colspan="3">M.3-14</td></tr><tr><td>Requirement</td><td colspan="3">MD:A6.1-8M3:A4.7-1M3:A4.7-3OVR-6.5-07OVR-7.14-02OVR-7.15-01OVR-7.15-03</td></tr><tr><td>Test Purpose</td><td colspan="3">The test shall verify that when the function for renewal of the Archive Timestamp is requested, the latest Archive Timestamp will be renewed according to a new version of the Preservation Evidence Policy.</td></tr><tr><td>Configuration</td><td colspan="3">CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td colspan="3">User manual is present.The Preservation Profile is present and published.The Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.User has administrator rights on the system.If required, perform identification and authentication.There are already archived Archival Information Packages without Archive Timestamp in the ECM/long-term storage.The BSI-ERVerify-Tool is accessible and the tester has access rights to it.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr></table>

<!-- page: 48 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-14</td></tr><tr><td>1.</td><td>Use the function for renewal of the Archive Timestamp.</td><td>The renewal of the latest Archive Timestamps is done.</td><td></td></tr><tr><td>2.</td><td>Request the ERs for the archive object archived or updated at the very last.</td><td>The ERs must contain the hash value of the archive object and an initial Archive Timestamp. The latest electronic time-stamp should show the time of calling the function in step 1 or an earlier time.</td><td></td></tr><tr><td>3.</td><td>Check the new Evidence Record of test step 2 with the BSI-ERVverify-Tool.</td><td>The verification report, returned from the BSI-ERVverify-Tool, shows no errors.Therefore, the solution for re-signing is compatible with the „Evidence Record Syntax“ according to [RFC4998] or [RFC6283].</td><td></td></tr><tr><td>4.</td><td>Check, if the User manual and Preservation Profile reference a new Preservation Evidence Policy.</td><td>There is a new published Preservation Evidence Policy, documented in user manual of TOT (TR-ESOR-Product) and referenced by the Preservation Profile.</td><td></td></tr><tr><td>5.</td><td>Disconnect the Crypto-Module from the ArchiSig-Module and perform this test case again.</td><td>The calculation of the initial Archive Timestamp (the hash value) is not possible because ArchiSig itself does not have this functionality.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 49 -->

# 7.3.4 M.3-15 – ArchiSig-Module shall validate requested electronic time-stamps

The Testcase M.3-15 is extended by Step 16.

<table><tr><td>Identifier</td><td>M.3-15</td></tr><tr><td>Requirement</td><td>MD:A5.1-26M3:A4.5-3M3:A4.7-5M3:A4.8-2M3:A4.8-5OVR-9.3-01OVR-9.3-02OVR-9.3-03OVR-9.3-04OVR-7.5-03OVR-7.15-03</td></tr><tr><td>Test Purpose</td><td>The ArchiSig-Module shall in case of generating new electronic time-stamps ensure that the electronic time-stamp contains all information required for validation of the electronic time-stamp, including the advanced digital signatures contained therein.In case of renewal of the hash trees the electronic time-stamp shall contain all information required for validation of the electronic time-stamp, including the advanced digital signatures contained therein.The concluding Archive Timestamp of the hash trees to be renewed will be re-verified for integrity and authenticity before these Archive Timestamps are transferred into a new hash tree or included there. To do so, the digital signature of this Archive Timestamp and the associated certificate chain will be re-verified with the help of the functions of the TR-ESOR-M.2 Cryptographic-Module. An inclusion of this Archive Timestamp in the new hash tree only takes place if this validation has had a positive result.If this validation has had a positive result, the renewed Archive Timestamp gives proof of existence of the digital signature of the previous Archive Timestamp and of the validation data needed to validate the digital signature.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>ECM/long-term storage contains already some objects and AOIDs are known.Tester emulate a TR-ESOR M.2 Cryptographic-Module.</td></tr></table>

<!-- page: 50 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-15</td></tr><tr><td colspan="2"></td><td colspan="2">Test case M.3-16 was performed successfully.Some archive objects are already archived.The Signature and Time-Stamp Validation Policy is present and published.The Cryptographic-Module has a connection to a Trust Service Providers, in order to request the validation of certificates.The BSI-ERVerify-Tool is accessible and the tester has access rights to it.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Ensure that ArchiSig creates a new Archive Timestamp (e.g. by using a Crypto-Module).</td><td>ATS is generated.</td><td></td></tr><tr><td>2.</td><td>Request an Evidence Records for one known AOID.</td><td>Requesting of an Evidence Record was performed successfully.</td><td></td></tr><tr><td>3.</td><td>Check the Evidence Record for information about time-stamps and validations (including OCSP Responses, CRL-Reports) of digital signatures of time-stamps.</td><td>The information about the time-stamps, its digital signatures and the validation information of the digital signatures are present (including OCSP Responses with reason code, CRL-Reports) and show all information required for validation of the time-stamp up to the certificate of a trustworthy root TSP.</td><td></td></tr><tr><td>4.</td><td>Start the Hash-tree Renewal process.</td><td>The Hash-tree Renewal process was started successfully.</td><td></td></tr><tr><td>5.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp with its digital signature.</td><td></td></tr><tr><td>6.</td><td>Emulation: the Cryptographic-Module send negative response.</td><td>Sending of negative response was performed successfully.</td><td></td></tr><tr><td>7.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig should at least mention the failed validation of the qualified time-stamp. The ArchiSig-Module must stop the hash tree renewal and log an exception.</td><td></td></tr><tr><td>8.</td><td>Request an Evidence Record for one known AOID.</td><td>Requesting of an Evidence Record was performed successfully.</td><td></td></tr><tr><td>9.</td><td>Check the Evidence Records by the BSI test tool “ER-Verify”\( ^{12} \) for information about the Archive Timestamp and digital signature validation (OCSP Responses, CRL-</td><td>The check of the tool shows that the ERs resp. the Archive Timestamp Chain is not integer.</td><td></td></tr></table>

$ ^{12} $  The only appropriate tool is the ERVerifyTool from the Federal Office of Information Security see: https://github.com/de-bund-bsi-tr-esor/ERVerifyTool.

<!-- page: 51 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-15</td></tr><tr><td></td><td>Reports).</td><td></td><td></td></tr><tr><td>10.</td><td>Start the Hash-tree Renewal process manually or wait the preconfigured period of time till automatic renewal process.</td><td>The Hash-tree Renewal process was started successfully.</td><td></td></tr><tr><td>11.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp with its digital signature.</td><td></td></tr><tr><td>12.</td><td>Emulation: the Cryptographic-Module sends positive response.</td><td>Sending of positive response was performed successfully.</td><td></td></tr><tr><td>13.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig should continue and finish the Hash-tree Renewal.</td><td></td></tr><tr><td>14.</td><td>Request an Evidence Record for one known AOID.</td><td>Requesting of an Evidence Record was performed successfully.</td><td></td></tr><tr><td>15.</td><td>Check the Evidence Records by the appropriate tool\( ^{12} \) for information about the Archive Timestamp and the digital signature validation of steps 11./12./13. (OCSP Responses, CRL-Reports)</td><td>The check of the tool shows that the ERs resp. the Archive Timestamp chain for the steps 11/12../13. is integer and for the steps 5./6./7. is not integer.</td><td></td></tr><tr><td>16.</td><td>Check that the new Archive Timestamp of the Evidence Records also covers the proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature of the previous Archive Timestamps.</td><td>The ERs should contain the new Archive Timestamp as a proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature of the previous Archive Timestamps.</td><td></td></tr><tr><td>17.</td><td>Check the new Evidence Record of test step 2 and 8 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.Therefore, the solution for re-signing is compatible with the „Evidence Record Syntax“ according to [RFC4998] or [RFC6283].</td><td></td></tr><tr><td colspan="4">Verdict</td></tr></table>

<!-- page: 52 -->

# 7.3.5 M.3-16 – Time-stamps shall be verified prior to renewal

The Testcase M.3-16 is extended by Step 14.

<table><tr><td colspan="2">Identifier</td><td>M.3-16</td></tr><tr><td colspan="2">Requirement</td><td>M3:A4.7-2M3:A4.7-3</td></tr><tr><td colspan="2">Test Purpose</td><td>Check, whether a complete Archive Timestamp Renewal verifies the integrity and authenticity of the Archive Timestamps to be renewed and whether the hash values of these Archive Timestamps are included in the new Archive Timestamp.Check, whether a renewed Archive Timestamp gives proof of existence of the digital signature of the previous Archive Timestamp and of the validation data needed to validate the digital signature.Check, whether an Archive Timestamp to be renewed gives proof of existence of the digital signature of the previous Archive Timestamp and of the validation data needed to validate the digital signature of the Archive Timestamp to be renewed.</td></tr><tr><td colspan="2">Configuration</td><td>CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td>Submit several archive objects to the storage and configure the automatic Archive Timestamping in such a way, that several Archive Timestamps will be generated in parallel and they are not “covered” by a superior Archive TimestampIf required, perform identification and authentication.The Time-stamp Validation Policy\( ^{13} \) is present and published in the PEP of the TR-ESOR-Product Manufacturer (TR-ESOR-Product PEP), based on the BSI-[TR-ESOR-PEPT].The BSI-ERVerify-Tool is accessible and the tester has access rights to it.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results Observations</td></tr><tr><td>1.</td><td>Request the ERs of these archive objects, which are covered by the mentioned parallel Archive Timestamps.</td><td>The hash value of each of the parallel Archive Timestamps is documented in one ERS.</td></tr><tr><td>2.</td><td>Start the complete Archive Timestamp Renewal process.</td><td>The complete Archive Timestamp Renewal process was started successfully.</td></tr><tr><td>3.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp signature.</td></tr></table>

$ ^{13} $  See http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp

<!-- page: 53 -->

<table><tr><td colspan="2">Identifier</td><td>M.3-16</td><td></td></tr><tr><td>4.</td><td>Emulation: the Cryptographic-Module sends a negative response.</td><td>Sending of negative response was performed successfully.</td><td></td></tr><tr><td>5.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig shall mention the failed validation of the qualified timestamp and stop the complete Archive Timestamp Renewal.</td><td></td></tr><tr><td>6.</td><td>Request an Evidence Records for one known AOID.</td><td>Requesting of an Evidence Records was performed successfully.</td><td></td></tr><tr><td>7.</td><td>Check the Evidence Records (ERs) for information about the Archive Timestamp and its digital signature validation of steps 3./4./5. (OCSP Responses, CRL-Reports).</td><td>The ERs should contain no new Archive Timestamp.</td><td></td></tr><tr><td>8.</td><td>Start the connection to the true Cryptographic-Module again and start the complete Archive Timestamp Renewal process.</td><td>The complete Archive Timestamp Renewal process was started successfully.</td><td></td></tr><tr><td>9.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp with its digital signature.</td><td></td></tr><tr><td>10.</td><td>Emulation: The Cryptographic-Module sends a positive response.</td><td>Sending of positive response was performed successfully.</td><td></td></tr><tr><td>11.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig should continue and finish the complete Archive Timestamp Renewal.</td><td></td></tr><tr><td>12.</td><td>Request an Evidence Records for one known AOID</td><td>Requesting of an Evidence Records was performed successfully.</td><td></td></tr><tr><td>13.</td><td>Check the Evidence Records for information about the Archive Timestamp and check its digital signature concerning the check of steps 9./10./11. (OCSP Responses, CRL-Reports) and the hash algorithm used for this timestamp.</td><td>The ERs should contain the new Archive Timestamp. All the hash values of the parallel Archive Timestamps are covered by the new Archive Timestamp.</td><td></td></tr><tr><td>14.</td><td>Check that the new Archive Timestamp of the Evidence Records also covers the proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature in the previous Archive Timestamps.</td><td>The ERs should contain the new Archive Timestamp as a proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature in the previous Archive Timestamps.</td><td></td></tr><tr><td>15.</td><td>Check the new Evidence Record of test step 12 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.</td><td></td></tr></table>

<!-- page: 54 -->

<table><tr><td>Identifier</td><td>M.3-16</td></tr><tr><td colspan="2">Verdict</td></tr></table>

<!-- page: 55 -->

7.3.6 M.3-23 – The Process of requesting Export-Import package(s) and the Production Methods of the Export-Import Packages shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT, based on the BSI-[TR-ESOR-PEPT], and is allowed for authorized clients or preservation services (TR-ESOR Product)

This is a new Test Case.

<!-- page: 56 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-23</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">M.3:A2.7-1M.3:A2.7-2OVR-6.1-07OVR-6.1-08OVR-7.16-01OVR-7.16-03PRP-8.1-03</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that theprocess of requesting export-import package(s) and theproduction methodsof the export-import package(s) are allowed for authorized clients or preservation services only as described in the User Manual and in the PEP of the TR-ESOR-Product Manufacturer, based on the [TR-ESOR-PEPT] of the BSI.</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">The User Manual is present of TOT (TR-ESOR-Product).The PEP of the TR-ESOR-Product Manufacturer (TR-ESOR-Product PEP), based on the BSI-[TR-ESOR-PEPT], is published.Tester has read/write permissions on the middleware.If required, perform identification and authentication.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the TR-ESOR-Product PEP for information about theprocess of requesting export-import package(s) and check whether the PSP had chosen and described one process out of the alternatives: Alternative 1a) or Alternative 1b), described in [TR-ESOR-M.3], clause 2.7. (A2.7-1).</td><td>The necessary details of theprocess of requesting export-import package(s) are stated, as expected.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and the TR-ESOR-Product PEP for information about theproduction methodsof the export-import package(s) and check whether the PSP had chosen and described the production method, described in [TR-ESOR-APP], clause 5.1, (A2.7-2).</td><td>The necessary details of theproduction methodsof the export-import package(s) are stated in the user manual and the published TR-ESOR-Product PEP.</td><td></td></tr><tr><td>3.</td><td>Check that the TR-ESOR-Product PEP of the “TR-ESOR Product Manufacturer” based on the [TR-ESOR-PEPT] of the BSI.</td><td>On base of BSI-[TR-ESOR-PEPT], the “TR-ESOR Product Manufacturer” had refined his actual PEP.</td><td></td></tr></table>

<!-- page: 57 -->

<table><tr><td colspan="2">Identifier</td><td>M.3-23</td></tr><tr><td>4.</td><td>Check and compareon-site- the installed process of requesting export-import package(s)- the installed production methods of the export-import package(s) (e.g. file type, data structure, integrity, etc.),- containing the preserved data, the evidences and all information needed to validate the evidences, with the documentation in the user manual.</td><td>The result of the comparison is that- the process of requesting export-import package(s) pursuant to [TR-ESOR-APP, clause 5.1] (A2.7-1),either Alternative Iaor Alternative Iband-production method for export-import package(s),e.g. pursuant to [TR-ESOR-APP, clause 5.1] (A2.7-2),[see also approach 1, TR-ESOR-M.3, clause 2.6 V1.3]containing the preserved data, the evidences and all information needed to validate the evidences,are implemented and working as documented in the manual and in the TR-ESOR-Product PEP.</td><td></td></tr><tr><td>5.</td><td>Check the user manual whether only the preservation client or another authorized preservation service or authorized natural or legal persons are allowed to request the export-import package(s), containing the preserved data, the evidences and all information needed to validate the evidences.</td><td>The necessary details concerning who is allowed to request the export-import packages are stated.</td><td></td></tr><tr><td>6.</td><td>Check and verify on-site- that the delivery of the preservation package(s) only takes place in case of a successful authorization of the legal or natural person or preservation client.</td><td>The verification is successful.It is able to show at least one example of an export-import package for each Preservation Evidence Policy in connection with an authorized person and with an unauthorized person.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 58 -->

# 7.3.7 M.3-24 - How the Request for an Export-Import Package can be done with standardised formats, shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT

This is a new Test Case.

<!-- page: 59 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-24</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">M3:A2.7-3OVR-6.2-05OVR-7.16-02</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that, how the request for an export-import package can be done, are described in the User Manual and in the TR-ESOR-Product PEP.</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_Common</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User Manual of TOT (TR-ESOR-Product) is present.The PEP of the TR-ESOR-Product Manufacturer (TR-ESOR-Product PEP), based on the BSI-[TR-ESOR-PEPT], is published.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the TR-ESOR-Product PEP for information how the request for an export-import package can be done.</td><td>The necessary details, how the request for an export-import package can be done, are stated.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and the TR-ESOR-Product PEP for information concerning a standardised format for the export-import package(s)</td><td>The necessary details of a standardised format for the export-import package(s) are stated in [TR-ESOR-M.3], clause 2.7 and referenced in the user manual and in the TR-ESOR-Product PEP.</td><td></td></tr><tr><td>3.</td><td>Check on-site that there is at least one example of -the request for an export-import Package and -an export-import package for each Preservation Evidence Policy and verify that : - a standardised format for the request and for the export-import package(s) is implemented as stated in the user manual and in and the TR-ESOR-Product PEP of the TOT.</td><td>A standardised format for the request for an export-import-package and for the export-import package(s) are implemented as stated in the user manual and in and the TR-ESOR-Product PEP.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 60 -->

# 7.3.8 M.3-25 – The TR-ESOR middleware shall keep records of all released export-import packages and shall allow only authorized clients or preservation services to request export-import packages

This is a new Test Case.

<!-- page: 61 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">M.3-25</td></tr><tr><td colspan="2">Requirement</td><td colspan="2">M1:A4.0-3M3:A2.7-4OVR-7.16-01OVR-7.16-04PRP-8.1-03</td></tr><tr><td colspan="2">Test Purpose</td><td colspan="2">The test shall verify that the TR-ESOR middleware shall keep records of all released export-import packages and that only authorized clients or preservation services are allowed to request the export-import package(s).</td></tr><tr><td colspan="2">Configuration</td><td colspan="2">CONFIG_ArchiSafe</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User Manual of TOT (TR-ESOR-Product) is present.Tester has read/write permissions on the middleware.If required, perform identification and authentication.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Request export-import packages according to [TR-ESOR-M.3], clause 2.7, (A2.7-1) using the credentials of an unauthorised user.</td><td>Access is denied.</td><td></td></tr><tr><td>2.</td><td>Request export-import packages according to [TR-ESOR-M.3], clause 2.7, (A2.7-1) using a the credentials of an authorised user.</td><td>Access is granted.</td><td></td></tr><tr><td>3.</td><td>Observe the output of the export-import process.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned.</td><td></td></tr><tr><td>4.</td><td>Check the log files of the ArchiSafe-Module, if there is information about all released export-import packages including the date of the event and the criteria that has been used to select the set of preservation objects to be included in the export-import package.</td><td>There is information about the export-import process as required.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 62 -->

# 7.4 Interface S4

## 7.4.1 S.4.1-05 – 13 additional Test Steps to “Archive Submission includes the validation of supplemental evidence data and evidence records validation and storage of results”

13 additional Test Cases.

<!-- page: 63 -->

<table><tr><td>Identifier</td><td>S.4.1-05</td></tr><tr><td>Requirement</td><td>MD:A5.1-5M1:A4.1-3M1:A4.1-4M2:A5.2-1M2:A5.2-2M2:A5.2-3M3:A4.1-1OVR-6.2-06OVR-7.5-03PRP-8.1-05PRP-8.1-08OVR-9.3-01OVR-9.3-02</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe Module is able to initiate the validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, ocsp responses, etc.) and technical evidence records of the XAIPs or BINs before they are stored, -The test shall verify that an error message is received in the case of a failed validation of supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, ocsp responses, etc.) and/or technical evidence records.The test shall verify that it is possible for the ArchiSafe Module to enter all validation results including the associated certificate information into the archive object.The validation results shall be returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container handed over pursuant to [TR-ESOR-F].The test shall verify, that if the validation data of digital signatures or time-stamps is submitted by the preservation client, the TR-ESOR-Middlewar automatically shall verify the validation data pursuant to the “signature validation policy” or “time-stamp validation policy” and shall verify that the submitted validation data is appropriate, otherwise it should collect and verify the appropriate validation data..The test shall verify, that if the validation data of digital signatures or time-stamps is not submitted or is not completely submitted by the preservation client, the TR-ESOR-Middleware automatically shall make its best efforts to collect and verify the validation data pursuant to the “signature validation policy” or “time-stamp validation policy”.The test shall verify, that if the validation data of digital signatures or time-stamps is not completely submitted by the preservation client, and it is unable to collect and verify all the validation data, the TR-ESOR-Middleware automatically shall return an understandable error message to the preservation client and handle this case as a case of failure.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr></table>

<!-- page: 64 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td colspan="2">Pre-test conditions</td><td colspan="2">User Manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published“Signature Validation Policy“ and “Time-Stamp Validation Policy”are present.The Cryptographic-Module has a connection to a Trust Service Providers, in order to request the validation of certificates.Tester has Read/Write permissions on the system.Perform authentication, if necessaryXAIP means “XAIP” or “LXAIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” may be supported, if configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.Either the S.4 interface or the TS119512 interface S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.Conditional: The BSI-AIPeIDASValidation-Tool is accessible and the tester has access rights to it.</td></tr><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1</td><td>Check the user manual or the Preservation Evidence Policy where to find the actual Preservation Profile. Check the Preservation Profile in order to find a signature validation policy or a reference to a time-stamp validation policy.</td><td>In the user manual or the Preservation Evidence Policy there is the information, where to find the actual Preservation Profile. In the actual profile, the signature validation policy and time-stamp validation policy or a reference to the signature validation policy or time-stamp validation policy are to be found.</td><td></td></tr><tr><td>2</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses with its reason codes, etc.) and technical evidence records is enabled.Store anXAIP_OK_SIG with appropriate validation data, collected by the client, to the ECM/Long-term Storage using the interface function “ArchiveSub-missionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr></table>

<!-- page: 65 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td>3</td><td>Observe the output of the interface function “Ar-chiveSubmissionResponse” or “PreservePO”-Response.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was successfully completed pursuant to the signa-ture validation policy or time-stamp validation policy.The validation results is returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>4</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, with its reason codes etc.) and technical evidence records is enabled.Store an XAIP_OK_SIG without validation data to the ECM/Long-term Storage using the interface function “ArchiveSubmissionRequest” or “Preserve-PO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>5</td><td>Observe the output of the interface function “Ar-chiveSubmissionResponse” or “PreservePO”-Response.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was successfully completed pursuant to the signa-ture validation policy or time-stamp validation policy.The validation results is enriched in order that an ap-propriate validation data is returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>6</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records is enabled.Store an XAIP_OK_SIG without complete validation data to the ECM/Long-term Storage using the interface function “ArchieveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr></table>

<!-- page: 66 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td>7</td><td>Observe the output of the interface function “Ar-chiveSubmissionResponse” or “PreservePO”-Response.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was successfully completed pursuant to the signa-ture validation policy or time-stamp validation policy.The validation results is enriched in order that an ap-propriate validation data is returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>8</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records is not enabled.Store an XAIP_OK_SIG with not appropriate valida-tion data, collected by the client, to the ECM/Long-term Storage using the interface function “ArchieveSub-missionRequest” or “PreservePO”.Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>9</td><td>Observe the output of the interface function “Ar-chiveSubmissionResponse” or “PreservePO”.Response.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was not successfully completed.The validation results is returned with an understandable error message either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>10</td><td>Check that the validation of the digital signatures or the electronic time-stamps and the validation of the certific-ate chain back to a trustworthy root TSP were done according to the signature validation policy or time-stamp validation policy.</td><td>The validation of the digital signatures or the time-stamp and the certificate were done according to the signature validation policy or time-stamp validation policy.</td><td></td></tr><tr><td>11</td><td>Verify that the configuration of the ArchiSafe-Module enables the automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certific-ates, revocation lists, OCSP responses, etc.) and tech-nical evidence records while submitting an archive ob-ject.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records can be enabled and is enabled.The validation results will be returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr></table>

<!-- page: 67 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td>12</td><td>Store an XAIP_NOK_SIG or BIN_NOK_SIG with a revoked public key certificate to the TOT using the interface function “ArchiveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>13</td><td>Observe the output of the interface function “ArchiveSubmissionResponse” or “PreservePO”-Response.</td><td>A negative feedback will be received in form of a Verification Report. An error message or error code occurs. The log file contains an error message.The archive object may be stored with an “OCSP with reason code” as a supplement of the XAIP container and an AOID may be returned.</td><td></td></tr><tr><td>14</td><td>Store an XAIP_OK_SIG or BIN to the ECM/Long-term Storage using the interface function “ArchiveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>15</td><td>Observe the output of the interface function “Archive-SubmissionResponse” or “PreservePO”-Response.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned to the stored archive object.</td><td></td></tr><tr><td>16</td><td>Store an XAIP_NOK_SIG or BIN_NOK_SIG to the TOT using the interface function “ArchiveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>17</td><td>Observe the output of the interface function “Archive-SubmissionResponse” or “PreservePO”-Response.</td><td>A negative feedback will be received. An error message or error code occurs. The log file contains an error message.The archive object may be stored and an AOID may be returned.</td><td></td></tr><tr><td>18</td><td>Retrieve the XAIP_OK_SIG by using the “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO” Request function and the AOID from step 3.</td><td>The XAIP_OK_SIG is retrieved.</td><td></td></tr><tr><td>19</td><td>Check the XAIP_OK_SIG, especially the credential section, whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included.</td><td>The certificates, certification validation information and if existent, further supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included in the retrieved XAIP_OK_SIG.</td><td></td></tr></table>

<!-- page: 68 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td>20</td><td>Check whether the XAIP_OK_SIG is positively validated, e.g. using the BSI-AIPeIDASValidation-Tool.</td><td>If implemented and running, the BSI-AIPeIDASValidation-Tool returns a Verification Report with a positive result. The schema of the XAIP_OK_SIG and the Signatures or Seals or Time-Stamps are positively tested pursuant to [TR-ESOR-F].</td><td></td></tr><tr><td>21</td><td>If archived/stored, retrieve the XAIP_NOK_SIG by using the “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO” Request function and the AOID from step 5.</td><td>The XAIP_NOK_SIG is retrieved.</td><td></td></tr><tr><td>22</td><td>Check the XAIP_NOK_SIG, especially the credential section, whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included.</td><td>The certificates, certification validation information and if existent, further supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included in the retrieved XAIP_NOK_SIG.</td><td></td></tr><tr><td>23</td><td>Check whether the XAIP_NOK_SIG is positively validated, e.g. by using the BSI-AIPeIDASValidation-Tool.</td><td>If implemented and running, the BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative test result.</td><td></td></tr><tr><td>24</td><td>Retrieve the XAIP(BIN) by using the “Archiv-eRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO” Request function and the AOID from step 7.</td><td>The XAIP(BIN) is retrieved in the XAIP format including all assigned metadata and the BIN data as content.</td><td></td></tr><tr><td>25</td><td>Check the retrieved XAIP and all the metadata whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included in the retrieved XAIP</td><td></td></tr><tr><td>26</td><td>If archived/stored, retrieve the BIN_NOK_SIG by using the “ArchiveRetrievalRequest” or “Retrieve-PO” with SubjectOfRetrieval “PO” Request function and the AOID from step 9.</td><td>The BIN_NOK_SIG is retrieved in the XAIP format including all assigned metadata and the BIN data as content.</td><td></td></tr><tr><td>27</td><td>Check the retrieved XAIP and all the metadata whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included in the retrieved XAIP</td><td></td></tr></table>

<!-- page: 69 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td>28</td><td>Store an XAIP_OK_SIG_OK_ER to the TOT using the interface function “ArchiveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>29</td><td>Observe the output of the interface function “Archive-SubmissionResponse” or “PreservePO”-Response.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned to the stored archive object.</td><td></td></tr><tr><td>30</td><td>Retrieve the XAIP_OK_SIG_OK_ER by using the “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO”” Request function and the AOID from step 15.</td><td>The XAIP_OK_SIG_OK_ER is retrieved.</td><td></td></tr><tr><td>31</td><td>Check the XAIP_OK_SIG_OK_ER, especially the credential section, whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and evidence record validation information are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and evidence record validation information are included in the retrieved XAIP_OK_SIG_OK_ER.</td><td></td></tr><tr><td>32</td><td>Check whether the XAIP_OK_SIG_OK_ER is positively validated, e.g by using the BSI-AIPeIDASValidation-Tool.</td><td>If implemented, the BSI-AIPeIDASValidation-Tool returns a Verification Report with a positive result. The schema of the XAIP_OK_SIG_OK_ER and the Signatures or Seals or Time-Stamps are positively tested pursuant to [TR-ESOR-F].</td><td></td></tr><tr><td>33</td><td>Store an XAIP_NOK_SIG_OK_ER to the TOT using the interface function “ArchiveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>34</td><td>Observe the output of the interface function “Archive-SubmissionResponse” or “PreservePO”-Response.</td><td>A negative feedback will be received. An error message or error code occurs. The log file contains an error message with a digital signature and an evidence record.The archive object may be stored and an AOID may be returned.</td><td></td></tr><tr><td>35</td><td>If archived/stored, retrieve the XAIP_NOK_SIG_OK_ER by using the “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO” Request function and the AOID from step 19.</td><td>The XAIP_NOK_SIG_OK_ER is retrieved in the XAIP format.</td><td></td></tr></table>

<!-- page: 70 -->

<table><tr><td colspan="2">Identifier</td><td colspan="2">S.4.1-05</td></tr><tr><td>36</td><td>Check whether the XAIP_NOK_SIG_OK_ER is positively validated, e.g. by using the BSI-AIPeIDASValidation-Tool.</td><td>If implemented, the BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative test result.</td><td></td></tr><tr><td>37</td><td>Check the retrieved XAIP and all the metadata whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and the evidence record validation information are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and the evidence record validation information are Included in the retrieved XAIP</td><td></td></tr><tr><td>38</td><td>Store an XAIP_NOK_ER to the TOT using the interface function “ArchiveSubmissionRequest” or “PreservePO”-Request.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>39</td><td>Observe the output of the interface function “ArchiveSubmissionResponse” or “PreservePO”-Response.</td><td>A negative feedback will be received. An error message or error code occurs. The log file contains an error message with an evidence record.The archive object may be stored and an AOID may be returned.</td><td></td></tr><tr><td>40</td><td>If archived/stored, retrieve the XAIP_NOK_ER by using the “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO” Request function and the AOID from step 23.</td><td>The XAIP_NOK_ER is retrieved in the XAIP format.</td><td></td></tr><tr><td>41</td><td>Check the retrieved XAIP and all the metadata whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence and the evidence record validation information are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence and the evidence record valuation information are included in the retrieved XAIP</td><td></td></tr><tr><td>42</td><td>Check whether the XAIP_NOK_ER is positively validated, e.g. by using the BSI-AIPeIDASValidation-Tool.</td><td>If implemented, the BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative test result.</td><td></td></tr><tr><td>43</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 35 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 25 for LXAIP.</td><td></td></tr><tr><td colspan="4">Verdict</td></tr><tr><td colspan="4"></td></tr></table>

<!-- page: 72 -->

# 8. Generelle Änderung von TR-ESOR-C.1 V1.2.1 seit 30.7.2019 unabhängig davon, ob der Einsatzes eines TR-ESOR-Produktes in einen Bewahrungsdienst gemäß [ETSI TS 119 511] angestrebt wird und die Prüferleichterungen gemäß [ASS 119 511] in Anspruch genommen werden sollen

Der Testfall „M.1-01 – ArchiSafe-module satisfies the requirements of PP-0049“ in Kapitel 4.2.1 des Anhangs TR-ESOR-C.1 V1.2.1 wurde am 30.07.2019 im TR-ESOR-Anhang TR-ESOR-C.1 gestrichen, siehe auch den BSI-Link „bsi.bund.de/tr-esor“:

„Das im Jahr 2014 publizierte Common Criteria Protection Profile (ACMPP): BSI-CC-PP-0049-2014 ist historisch und wird nicht mehr gepflegt und nicht auf die eIDAS-Verordnung und die neuen ETSI Preservation Standards ETSI TS 119 511 und ETSI TS 119 512 umgestellt. Daher entfallen alle in der TR-03125 V1.2.1 und TR-03125 V1.2.2 enthaltenen Anforderungen und Referenzen bezüglich "Common Criteria Protection Profile (ACMPP)", insbesondere die Anforderungen bzgl. TR-ESOR M1:A3.3-1 und TR-ESOR C.1:M.1-01.“
