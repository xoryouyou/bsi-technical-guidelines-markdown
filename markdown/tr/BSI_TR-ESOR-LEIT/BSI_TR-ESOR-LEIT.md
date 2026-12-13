---
source: "tr/BSI_TR-ESOR-LEIT.pdf"
doc: "BSI_TR-ESOR-LEIT"
pages: 41
sha256: "0a6bfcf6060f52a605a0ac073c0f11771bd3a16bef35ee0bf7090eab21212126"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 14
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [BSI TR-03125 TR-ESOR](#bsi-tr-03125-tr-esor)
- [Inhalt](#inhalt)
- [1. Grundlagen beweiswerterhaltende Aufbewahrung......5](#1-grundlagen-beweiswerterhaltende-aufbewahrung-5)
- [2 Die BSI TR-03125 TR-ESOR....10](#2-die-bsi-tr-03125-tr-esor-10)
- [2.4 Kernmodule der TR-ESOR....15](#2-4-kernmodule-der-tr-esor-15)
- [2.5 Die Prozesse der TR-ESOR....18](#2-5-die-prozesse-der-tr-esor-18)
- [2.6 Formate und Schnittstellen....23](#2-6-formate-und-schnittstellen-23)
- [2.7. Zertifizierung....29](#2-7-zertifizierung-29)
- [2.8. Anwendungshinweise....31](#2-8-anwendungshinweise-31)
- [Abbildungsverzeichnis](#abbildungsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [1. Grundlagen beweiswerterhaltende Aufbewahrung](#1-grundlagen-beweiswerterhaltende-aufbewahrung)
- [1.1 Einführung](#1-1-einf-hrung)
- [1.2 eIDAS-Verordnung](#1-2-eidas-verordnung)
- [1.2.1 Einführung](#1-2-1-einf-hrung)
- [1.2.2 Vertrauensliste mit qualifizierten Vertrauensdiensteanbietern und Vertrauensdiensten](#1-2-2-vertrauensliste-mit-qualifizierten-vertrauensdiensteanbietern-und-vertrauensdiensten)
- [1.3 Relevante Standards](#1-3-relevante-standards)
- [2.1 Zielgruppen der Dokumente](#2-1-zielgruppen-der-dokumente)
- [2.3.2 Welche Komponenten zählen nicht zur TR-ESOR-Middleware?](#2-3-2-welche-komponenten-z-hlen-nicht-zur-tr-esor-middleware)
- [2.4 Kernmodule der TR-ESOR](#2-4-kernmodule-der-tr-esor)
- [2.4.1 M.1: ArchiSafe Modul](#2-4-1-m-1-archisafe-modul)
- [2.4.2 M.2: Krypto Modul](#2-4-2-m-2-krypto-modul)
- [2.4.3 M.3: ArchiSig Modul](#2-4-3-m-3-archisig-modul)
- [2.4.7 Optionaler AIP-eIDAS-Signatur-Validator](#2-4-7-optionaler-aip-eidas-signatur-validator)
- [2.5 Die Prozesse der TR-ESOR](#2-5-die-prozesse-der-tr-esor)
- [2.5.1 Bewahrung – Funktionstyp: ArchiveSubmission](#2-5-1-bewahrung-funktionstyp-archivesubmission)
- [2.5.1.1. Upload](#2-5-1-1-upload)
- [2.5.1.2. Download](#2-5-1-2-download)
- [2.5.2 Aktualisierung bereits archivierter Daten – Funktionstyp: ArchiveUpdate](#2-5-2-aktualisierung-bereits-archivierter-daten-funktionstyp-archiveupdate)
- [2.5.3 Abfrage archivierter Daten – Funktionstyp: ArchiveRetrieval- / ArchiveData](#2-5-3-abfrage-archivierter-daten-funktionstyp-archiveretrieval-archivedata)
- [2.5.3.1. ArchiveRetrieval](#2-5-3-1-archiveretrieval)
- [2.5.3.2. ArchiveData](#2-5-3-2-archivedata)
- [2.5.3.3. Sonstige lesende Zugriffe](#2-5-3-3-sonstige-lesende-zugriffe)
- [2.5.6 Prüfen von Archivdatencontainern samt der enthaltenen oder zusätzlich übergebenen beweisrelevanten Daten und technischen Beweisdaten – Funktionstyp Verify](#2-5-6-pr-fen-von-archivdatencontainern-samt-der-enthaltenen-oder-zus-tzlich-bergebenen-beweisrelevanten-daten-und-technischen-beweisdaten-funktionstyp-verify)
- [2.6 Formate und Schnittstellen](#2-6-formate-und-schnittstellen)
- [2.6.1 Formate und Datencontainer](#2-6-1-formate-und-datencontainer)
- [2.6.1.1. Grundsatz](#2-6-1-1-grundsatz)
- [2.6.1.2. Aufbau (L)XAIP](#2-6-1-2-aufbau-l-xaip)
- [2.6.2 Ablage von elektronischen Signaturen, Siegeln, Zeitstempeln und technischen Beweisdaten (Evidence Record)](#2-6-2-ablage-von-elektronischen-signaturen-siegeln-zeitstempeln-und-technischen-beweisdaten-evidence-record)
- [2.6.3 Konkretisierung der Schnittstellen](#2-6-3-konkretisierung-der-schnittstellen)
- [2.6.4 Evidence Record gem. RFC4998 oder RFC6283 als Technischer Beweisdatensatz](#2-6-4-evidence-record-gem-rfc4998-oder-rfc6283-als-technischer-beweisdatensatz)
- [2.6.5 Prüfberichte](#2-6-5-pr-fberichte)
- [2.7. Zertifizierung](#2-7-zertifizierung)
- [2.8.1. Grundsatz](#2-8-1-grundsatz)
- [2.8.2. Lösungsempfehlung](#2-8-2-l-sungsempfehlung)

<!-- page: 0 -->

# Leitlinie für die beweiswerterhaltende Aufbewahrung gemäß

## BSI TR-03125 TR-ESOR

### – Eine Handlungshilfe für Behörden und Unternehmen –

Kürzel BSI TR-ESOR-LEIT

Version: v1.2.1 und v1.2.2

Datum: 09.04.2021

![Figure](images/image_000000_6749ca855671d980.png)

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 228 99 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2021

<!-- page: 2 -->

## Inhalt

## 1. Grundlagen beweiswerterhaltende Aufbewahrung......5

1.1 Einführung....5

1.2 eIDAS-Verordnung....6

1.2.1 Einführung....6

1.2.2 Vertrauensliste mit qualifizierten Vertrauensdiensteanbietern und Vertrauensdiensten....7

1.3 Relevante Standards 8

## 2 Die BSI TR-03125 TR-ESOR....10

2.1 Zielgruppen der Dokumente....10

2.2 Hauptdokument....11

2.3 Die IT-Referenzarchitektur ....13

2.3.1 Module der Referenzarchitektur....14

2.3.2 Welche Komponenten zählen nicht zur TR-ESOR-Middleware?......15

## 2.4 Kernmodule der TR-ESOR....15

2.4.1 M.1: ArchiSafe Modul....15

2.4.2 M.2: Krypto Modul....15

2.4.3 M.3: ArchiSig Modul....15

2.4.4 Optionales Upload-/Download-Modul....17

2.4.5 Optionaler XML-Adapter....17

2.4.6 Optionaler „ETSI TS119512 TR-ESOR Transformator“......17

2.4.7 Optionaler AIP-eIDAS-Signatur-Validator 18

## 2.5 Die Prozesse der TR-ESOR....18

2.5.1 Bewahrung – Funktionstyp: ArchiveSubmission....20

2.5.2 Aktualisierung bereits archivierter Daten – Funktionstyp: ArchiveUpdate......20

2.5.3 Abfrage archivierter Daten – Funktionstyp: ArchiveRetrieval- / ArchiveData......21

2.5.4 Rückgabe technischer Beweisdaten – Funktionstyp: ArchiveEvidenceRequest......22

2.5.5 Löschen von Archivdaten – Funktionstyp: ArchiveDeletion ......22

2.5.6 Prüfen von Archivdatencontainern samt der enthaltenen oder zusätzlich übergebenen beweisrelevanten Daten und technischen Beweisdaten – Funktionstyp Verify......23

## 2.6 Formate und Schnittstellen....23

2.6.1 Formate und Datencontainer....23

2.6.2 Ablage von elektronischen Signaturen, Siegeln, Zeitstempeln und technischen Beweisdaten (Evidence Record)....26

2.6.3 Konkretisierung der Schnittstellen....27

2.6.4 Evidence Record gem. RFC4998 oder RFC6283 als Technischer Beweisdatensatz....28

2.6.5 Prüfberichte....29

## 2.7. Zertifizierung....29

## 2.8. Anwendungshinweise....31

<!-- page: 3 -->

Abkürzungsverzeichnis....36

Bibliographie....37

## Abbildungsverzeichnis

Abbildung 1: Standards und Normen für die Informationserhaltung und Beweiswerterhaltung......8

Abbildung 2: Die Dokumente der TR-ESOR V1.2.2....10

Abbildung 3: Referenzarchitektur der TR-ESOR mit der TR-ESOR-Eingangsschnittstelle TR-S.4....13

Abbildung 4: Referenzarchitektur der TR-ESOR mit der TR-ESOR-Eingangsschnittstelle TR-S.512....13

Abbildung 5: Hashbaum nach TR-ESOR auf Basis von RFC4998 bzw. RFC6283....16

Abbildung 6: Die Schnittstellen und Funktionen der TR-ESOR IT-Referenzarchitektur auf Basis des eCard-API-Frameworks [TR-eCARD]....19

Abbildung 7: Die Schnittstellen und Funktionen der TR-ESOR IT-Referenzarchitektur auf Basis [ETSI TS 119 512]....19

Abbildung 8: Grundstruktur (L)XAIP 24

Abbildung 9: XAIP mit einer Version und den mittels des Evidence Record geschützten Daten D1 und C1 sowie den ungeschützten Daten M1....26

Abbildung 10: Aufbewahrung digitaler Signaturtechniken in (L)XAIP....27

Abbildung 11: Zusammenspiel zwischen den Zertifizierungsverfahren von (Q)PSP und TR-ESOR-Produkten.....30

Abbildung 12: Funktionsumfang der E-Akte bei verspäteter Beweiswerterhaltung im TR-ESOR-System......33

Abbildung 13: Beispiel des Ausgestalten des ECM-/Langzeitspeichers einer TR-ESOR-Architektur ....35

## Tabellenverzeichnis

Tabelle 1: Zielgruppen der Dokumente der TR-ESOR....11

Tabelle 2: Anlagen zur TR-ESOR....12

Tabelle 3: Tools zur TR-ESOR....12

Tabelle 4: Aufbau (L)XAIP 25

Tabelle 5: Optionen zur Datenhaltung ....34

Tabelle 6: Abkürzungsverzeichnis ....36

<!-- page: 4 -->

## 1. Grundlagen beweiswerterhaltende Aufbewahrung

## 1.1 Einführung

Die Nutzung der Informationstechnologie für Abwicklungen von Geschäftsprozessen ist in Behörden und Unternehmen allgemein etabliert. Geschäftsrelevante Dokumente/Daten liegen zunehmend ausschließlich elektronisch vor. Elektronische Dokumente können jedoch aus sich heraus weder wahrgenommen noch gelesen werden. Sie liefern aus sich heraus auch keine Hinweise für ihre Integrität und Authentizität sowie die Ordnungsmäßigkeit im elektronischen Rechts- und Geschäftsverkehr. Gleichzeitig bestehen jedoch umfassende Dokumentations- und Aufbewahrungspflichten, deren Dauer zwischen zwei und 110 Jahre oder dauernd umfasst.

Innerhalb dieser Zeit ist der eindeutige wie verlustfreie Nachweis von Authentizität, Integrität und Nachvollziehbarkeit der Unterlagen gegenüber Prüfbehörden, Gerichten, Dritten zu erbringen. Teilweise beginnen diese Fristen erst zu einem Zeitpunkt in der Zukunft, so z.B., wenn das Produkt, auf das sich die Unterlagen beziehen, vom Markt genommen wird, wie dies im Bereich europäischer Zulassungsverfahren in Luftfahrt, Pharma oder Pflanzenschutzmittel der Fall ist. Um die erforderlichen Nachweise führen zu können, sind die Unterlagen inklusive Meta- und Prozessdaten dem Gericht resp. der Prüfbehörde vorzulegen, was deren Verkehrsfähigkeit erfordert. Die zum Nachweis notwendigen Informationen, also deren Beweiswert, sind inhärente Bestandteile der Unterlagen selbst.

Darüber hinaus ist die Verfügbarkeit, also Lesbarkeit der Aufzeichnungen zu gewährleisten. Branchenspezifisch kommen, neben der reinen, originären Visualisierung der Daten, spezifische technische Vorgaben hinzu wie deren maschinelle Auswertbarkeit oder die Reproduzierung in den Unterlagen dokumentierter Analyseergebnisse etc. Der Einsatz kryptographischer Mittel wie fortgeschrittener bzw. qualifizierter elektronischer Signaturen, Siegel sowie qualifizierter Zeitstempel (QZS) ermöglicht nach aktueller Rechtslage die Erhaltung des Beweiswerts geschäftsrelevanter digitaler Unterlagen, der für die Nachweisführung notwendig ist. Die Signaturen, Siegel und Zeitstempel werden direkt an den Unterlagen angebracht oder fälschungssicher damit verknüpft und zusammen mit den so kryptographisch signierten Dokumenten bewahrt, um so die Beweiswerterhaltung in verkehrsfähiger Form zu gewährleisten.

Mit der TR-03125 TR-ESOR des BSI [TR-ESOR] liegt ein Standard vor, der eine beweiswerterhaltende Bewahrung geschäftsrelevanter elektronischer Daten, Dokumente bzw. Akten unter Verwendung beliebiger stabiler Datenformate (z.B. PDF, Binärdaten, XML-Formate (z.B. XDOMEA, XRechnung, etc.) sowie Archivinformationspaket -Formate,(L)XAIP $ ^{1} $ , ASiC-AIP $ ^{1} $ ) bis zum Ablauf der Aufbewahrungsfristen nach dem Stand der Technik sicherstellt und so den verlustfreien Nachweis von Authentizität, Integrität und Nachvollziehbarkeit der Geschäfts-Unterlagen und -Prozesse ermöglicht. Die TR-ESOR beschreibt eine IT-Referenzarchitektur mit den dazu gehörigen Modulen, Funktionen, Prozessen, Formaten, Schnittstellen als „TR-

$ ^{1} $  Siehe [ETSI TS119512].

<!-- page: 5 -->

ESOR-Middleware“ sowie Anforderungen an die technische Interoperabilität und Zertifizierung konkreter „TR-ESOR-Middleware-Produkte zur Beweiswerterhaltung.

„Eine derartige Komponente umfasst weder die Fachanwendungen noch die eigentlichen ECM/Langzeitspeicher $ ^{2} $ , sondern bündelt die notwendigen Funktionen zur kryptographischen Beweiswerterhaltung. Eine zu dieser Richtlinie konforme TR-ESOR-Middleware ist imstande, den beweisrechtlichen Wert signierter und unsignierter elektronischer Daten. Dokumente oder Akten über die gesamte Dauer des Aufbewahrungszeitraumes zu erhalten.“ $ ^{3} $

Die TR-03125 gilt insbesondere als Stand der Technik zur Beweiswerterhaltung gemäß [VDG].

Was ist die aktuelle Fassung?

Die aktuelle Fassung ist die TR-ESOR v1.2.2, siehe Abschnitt „Die Dokumente der BSI TR-03125 Version 1.2.2“ unter den folgenden Kurzlinks:

• deutsch: https://www.bsi.bund.de/tr-esor,

• englisch: https://www.bsi.bund.de/EN/tr-esor,

## 1.2 eIDAS-Verordnung

## 1.2.1 Einführung

„Seit dem 1. Juli 2016 wird der rechtliche Rahmen der elektronischen Signatur, des elektronischen Siegels sowie des elektronischen Zeitstempels durch die Verordnung (EU Nr.) 910/2014 über elektronische Identifizierung und Vertrauensdienste für elektronische Transaktionen im Binnenmarkt und zur Aufhebung der Richtlinie 1999/93/EG (kurz eIDAS-VO) bestimmt. Die Verordnung sowie die hierauf basierenden Durchführungsrechtsakte dienen unter anderem der Harmonisierung des Binnenmarkts für elektronische Signaturen, Siegel, Zeitstempel und der darauf basierenden Vertrauensdienste in der Europäischen Union (EU) und in der Europäischen Freihandelszone (EFTA).

Demgemäß sind ab 01.07.2016 neben elektronischen Signaturen für natürliche Personen sowie elektronischen Zeitstempeln auch elektronische Siegel für juristische Personen verfügbar. Das Siegel ist insofern eine Erweiterung zur bisherigen Rechtslage in Deutschland. Weiterhin sind gemäß der eIDAS-VO nun auch "qualifizierte Fernsignaturen" und entsprechende "qualifizierte Fernsiegel" möglich, bei denen ein Vertrauensdiensteanbieter die privaten Schlüssel in einer dafür geeigneten, auf einem Hardware-Sicherheitsmodul basierenden qualifizierten Signatur- oder Siegelerstellungseinheit aufbewahrt, so dass die Erstellung von qualifizierten elektronischen Signaturen und Siegeln zum Beispiel mit mobilen Endgeräten ausgelöst werden kann. Darüber hinaus legt die eIDAS-VO einen Rechtsrahmen für Vertrauensdienste für die Zustellung elektronischer Einschreiben, für Zertifizierungsdienste für die Website-Authentifizierung sowie für die Bewahrung des Beweiswerts von elektronischen Signaturen und Siegeln durch (qualifizierte) Bewahrungsdienste fest.

$ ^{2} $  Die TR-ESOR-Komponente ist sowohl von den Fachanwendungen als auch dem ECM/Langzeitspeicher entkoppelt.

$ ^{3} $  Siehe [TR-ESOR], Kap. 3.2

<!-- page: 6 -->

Während die Europäische Richtlinie 1999/93/EG sowie das darauf basierende Signaturgesetz (SigG) und die Signaturverordnung (SigV) weitgehend technologieneutral waren, schreibt die Europäische Verordnung (EU Nr.) 910/2014 (eIDAS-VO) mit dem Ziel der europaweiten Interoperabilität in bestimmten Durchführungsrechtsakten bisweilen den Einsatz von konkreten technischen Standards vor. Dies umfasst beispielsweise:

(EU) 2015/806 – über die Form des EU-Vertrauensiegels für qualifizierte Vertrauensdienste,

(EU) 2015/1505 – über technische Spezifikationen und Formate in Bezug auf Vertrauenslisten,

(EU) 2015/1506 – zur Festlegung von Spezifikationen für Formate fortgeschrittener elektronischer Signaturen und fortgeschrittener Siegel, die von öffentlichen Stellen für elektronische Transaktionen im Binnenmarkt anerkannt werden müssen,

(EU) 2016/650 – zur Festlegung von Normen für die Sicherheitsbewertung qualifizierter Signatur- und Siegelerstellungseinheiten.

Die TR-03125 des BSI definiert keine eigenen Signaturformate, sondern setzt bezüglich der Signatur-Formate auf den entsprechenden ETSI-Standards auf, die sowohl in Anhang F der TR-ESOR als auch im Durchführungsrechtsakt (EU) 2015/1506 zur "Festlegung von Spezifikationen für Formate fortgeschrittener elektronischer Signaturen und fortgeschrittener Siegel" vorgeschrieben werden.

Ab dem 01.07.2016 sind im Rahmen von TR-ESOR auch eIDAS-konforme, von qualifizierten Vertrauensdiensteanbietern erzeugte qualifizierte Zeitstempel (siehe Artikel 41 und 42 der eIDAS-VO) für den Erhalt des Beweiswerts kryptographisch signierter Dokumente einsetzbar. Auf dieser Basis können seit dem Inkrafttreten des Vertrauensdienstegesetzes auf Basis der TR-ESOR qualifizierte Bewahrungsdienste für qualifizierte elektronische Signaturen beziehungsweise Siegel gemäß Artikel 34 bzw. 40 der eIDAS-VO für den Erhalt des Beweiswerts von elektronischen Signaturen oder elektronischen Siegeln über den Zeitraum ihrer technologischen Geltung hinaus genutzt werden. ..."⁴

Details zur elektronischen Signatur, Siegel, Zeitstempel finden sich auf der Website der Bundesnetzagentur: https://www.bundesnetzagentur.de/EVD/DE/Verbraucher/Vertrauensdienste/Vertrauensdienste-start.html.

## 1.2.2 Vertrauensliste mit qualifizierten Vertrauensdiensteanbietern und Vertrauensdiensten

„Gemäß Artikel 22 (1) eIDAS-VO⁵ müssen von jedem Mitgliedstaat so genannte Vertrauenslisten bereitgestellt werden, die Angaben zu den qualifizierten Vertrauensdiensteanbietern im jeweiligen Mitgliedsstaat sowie zu den von diesen erbrachten Vertrauensdiensten machen. Die Veröffentlichung muss auf einer gesicherten Weise in einer elektronisch unterzeichneten bzw. besiegelten Form erfolgen, die für eine automatisierte Verarbeitung geeignet ist (vgl. Artikel 22 (2) eIDAS-VO). Die Informationen über die erstellenden nationalen Stellen werden gemäß Artikel 22 (3) eIDAS-VO an die Kommission übermittelt. Die Kommission dagegen publiziert eine

⁴ Siehe BSI-Webseite „bsi.bund.de/tr-esor“

⁵ Vgl. https://eur-lex.europa.eu/legal-content/DE/TXT/PDF/?uri=CELEX:32014R0910&from=EN

<!-- page: 7 -->

Vertrauensliste mit der Zusammenstellung der Eingaben über die einzelnen nationalen Stellen, zumindest den Ort der Herausgabe sowie die zur Unterzeichnung oder Besiegelung verwendeten Zertifikate (vgl. Artikel 22 (4) eIDAS-VO).

Für Deutschland verantwortlicher Herausgeber ist die Bundesnetzagentur für Elektrizität, Gas, Telekommunikation, Post und Eisenbahnen (BNetzA) und die korrespondierende Vertrauensliste wird hier veröffentlicht:

https://www.bundesnetzagentur.de/EVD/DE/Fachkreis/DeutscheVertrauensliste/DeutscheVertrauensliste.html

Die entsprechende Vertrauensliste der Europäischen Kommission, die auf die nationalen Vertrauenslisten verweist, ist unter folgendem Link zu beziehen:“⁶

https://digital-strategy.ec.europa.eu/en/policies/eu-trusted-lists,

bzw. https://www.eid.as/tsp-map/#/.

Detaillierte Informationen zu Vertrauensdiensten finden sich auf der Website der Bundesnetzagentur.

## 1.3 Relevante Standards

Eine grundlegende Übersicht über die generell im Kontext der beweiswerthaltenden Aufbewahrung relevanten Standards zeigt nachstehende Abbildung

![Figure](images/image_000001_8cdfaf157d6ba06f.png)

⁶ Siehe BSI-Webseite BSI-Webseite „bsi.bund.de/tr-esor“

<!-- page: 8 -->

„Die abgebildeten Normen und Standards decken vollständig den Life-Cycle der elektronischen Signaturen und Siegel sowie die Beweiswerterhaltung kryptographisch signierter Dokumente ab.

ISO 14721, ISO 16363 zusammen mit DIN 31644 bis DIN 31646 beschäftigen sich mit den Aspekten der Informationserhaltung der elektronischen Dokumente. Die korrespondierenden europäischen Normen (EN) sowie ETSI Spezifikationen gehen auf die Aspekte der technischen Ausgestaltung der Signaturen und Siegel.

RFC4998 und RFC6283 spezifizieren die Syntax von Evidence Records und die dazugehörigen Prozesse zur Bewahrung der Integrität, Authentizität und „Proof of Existence“ für ein oder mehrere Dokumente.

Der ISO-Standard 14533 besteht aus vier Teilen:

- Part 1: Long term signature profile for CMS-Advanced Electronic Signatures (CAdES),

- Part 2: Long term signature profile for XML-Advanced Electronic Signatures (XAdES),

- Part 3: Long term signature profiles for PDF Advanced Electronic Signatures (PAdES),

- Part 4: Attributes pointing to (external) Proof of Existence objects used in Long term signature formats (PoEAttributes).

Das Ziel dieses Standards ISO-14533 ist es, die Elemente zu spezifizieren, die eine Verifikation von elektronischen Signaturen über einen langen Zeitraum, basiert auf CAdES/XAdES/PAdES and Evidence Records, ermöglichen.

Die DIN 31647:2015 sowie die technische Richtlinie des BSI TR-03125 (TR-ESOR) als eine Ausprägung der DIN 31647 beschreiben Maßnahmen auf Basis von RFC4998 und RFC6283, die für die Beweiswerterhaltung der kryptographisch geschützten Daten notwendig sind. Bzgl. der Signatur- und Zeitstempel-Formate setzt die TR 03125 TR-ESOR des BSI auf dem aktuellen „DURCHFÜHRUNGSBESCHLUSS (EU) 2015/1506 DER KOMMISSION vom 8. September 2015“ zur Festlegung von Spezifikationen für Formate fortgeschrittener elektronischer Signaturen und fortgeschrittener Siegel“ gemäß eIDAS auf“7.

Als Weiterentwicklung der im Durchführungsbeschluss 2015/1506 aufgeführten ETSI-Standards wurden die ETSI-Standards EN 319 122, 319 132, 319 142 und 319 162 von ETSI veröffentlicht.

Die Technische Spezifikation ETSI TS 119 511 definiert die Anforderungen an einen (qualifizierte) Bewahrungsdienstanbieter und die Technische Spezifikation ETSI TS 119 512 ein Schnittstellenprotokoll und normierte Bewahrungsobjekt-Formate für die Langzeit-Bewahrung kryptographischer Signaturen, Siegel und Zeitstempel sowie für signierte und nicht signierte Daten unter Verwendung digitaler Signaturtechnikengem. [eIDAS-VO].

$ ^{7} $  Siehe https://www.bsi.bund.de/DE/Themen/Oeffentliche-Verwaltung/Moderner-Staat/ElektronischeSignatur/Standards/standards_node.html

<!-- page: 9 -->

# 2 Die BSI TR-03125 TR-ESOR

Die TR-ESOR V1.2.2 gliedert sich in die folgenden Dokumente

![Figure](images/image_000002_1d02bf0de7f37d89.png)

Die Technische Richtlinie besteht aus

- einem Hauptdokument,

- drei Anhängen, die die wesentlichen Komponenten der TR-ESOR-IT-Referenzarchitektur in Form von Modulen beschreiben und

- fünf Anhängen, die die technischen Spezifikationen für die Interoperabilität (z.B. Formate, Schnittstellen, Prüfbericht (Verifikationsreport), Profilierung des Beweisdatensatzes (Evidence Record), Profilierung des Bewahrungs-Objekt-Formates XAIP) spezifizieren.

## 2.1 Zielgruppen der Dokumente

Die TR-ESOR Dokumente richten sich an Entscheider, Projektleiter, Fachexperten, IT-Abteilungen und weitere Organisationsabteilungen sowie Anwender. Je nach Rolle kann sich die Detailtiefe der Lektüre ändern. Die Dokumente richten sich primär an Personen, die eine TR-ESOR Middleware oder vergleichbare Lösung entwickeln wollen. Aufgrund des komplexen Sachverhaltes und der Verwendung von Fachbegriffen kann die Technische Richtlinie insbesondere bzgl. der technischen Spezifikationen für Anwender und Fachfremde zunächst schwer verständlich sein.

<table><tr><td>Dokument</td><td>Zielgruppe</td></tr><tr><td>Hauptdokument</td><td>EntscheiderIT-EntwicklerProduktanbieter, Service Provider</td></tr></table>

<!-- page: 10 -->

<table><tr><td>Dokument</td><td>Zielgruppe</td></tr><tr><td></td><td>Fachanwender</td></tr><tr><td>Module M1-M3</td><td>ITProduktanbieter, Service Provider</td></tr><tr><td>Anhänge E, VR, ERS, F</td><td>ITProduktanbieter, Service Provider</td></tr></table>

Tabelle 1: Zielgruppen der Dokumente der TR-ESOR

# 2.2 Hauptdokument

Das Hauptdokument der Technischen Richtlinie beschreibt:

- Ziele der TR,

- Grundlegende regulatorische Anforderungen an eine beweiswerterhaltende Aufbewahrung,

• Fachlich-technischen Rahmen der Technischen Richtlinie

- Funktionen einer Middleware zum Beweiswerterhalt,

- Organisatorische Anforderungen,

- Technische Anforderungen, u.a.

■ Daten- und Dokumentenformate,

■ Austausch- und Speicherformate,

• Empfohlene Referenzarchitektur,

- Basisanforderungen an Module und Prozesse incl. XML-Adapter,

• Grundlegende Sicherheitsanforderungen und

• Zertifizierungsverfahren der TR-03125 (TR-ESOR).

Die Anlagen dienen als Ergänzung und Vertiefung zum Hauptdokument hinsichtlich Modulen, Formaten, Schnittstellen, Prüfberichten, Technischen Beweisdaten oder Zertifizierung.

Nähere Informationen zum Hauptdokument finden Sie hier:

https://www.bsi.bund.de/tr-esor/ → „Die Dokumente der BSI TR-03125 Version 1.2.2“ (Direktlink: BSI TR-03125) bzw.

https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_V1_2_2.pdf.

<!-- page: 11 -->

Aus dem Hauptdokument leiten sich die einzelnen Anlagen ab:

<table><tr><td>Themenschwerpunkt</td><td>Dokument</td></tr><tr><td>Module</td><td>TR-ESOR M1: ArchiSafe-ModulTR-ESOR M2: Krypto-ModulTR-ESOR M3: ArchiSig-Modul</td></tr><tr><td>Interoperabilität: u.a.Formate und Schnittstellen</td><td>TR-ESOR F: Formate einschl. der SchemadateienTR-ESOR E: Konkretisierung der Schnittstellen auf Basis des eCard- API-Frameworks [TR-eCARD]TR-ESOR ERS: Profilierung der Evidence Records auf Basis von RFC 4998 und 6273TR-ESOR TRANS: Grobkonzept ETSI TS119512 TR-ESOR (Transformatorkonzept zur Übersetzung der Preservation API-Schnittstelle aus [ETSI TS 119 512] auf die TR-ESOR-Eingangsschnittstelle TR-S.4</td></tr><tr><td>Prüfbericht</td><td>TR-ESOR VR: Verifikationsreport für ausgewählte Datenstrukturen</td></tr><tr><td>Zertifizierung</td><td>TR-ESOR C.1: Functional Conformity Test Specification</td></tr></table>

Tabelle 2: Anlagen zur TR-ESOR

Darüber hinaus stellt das BSI für die Umsetzung der TR-ESOR verschiedene OpenSouce-Tools bereit.

<table><tr><td>Tool</td><td>Fokus</td></tr><tr><td>ERS-Prüfwerkzeug: „ERVerify“</td><td>Prüfung der Konformität technischer Beweisdaten (Evidence Records) gegen RFC4998/6283 bzw. TR-ESOR ERS zum Zweck der Interoperabilität</td></tr><tr><td>Transformer: „ETSI TS119512 TR-ESOR-Transformer“</td><td>Transformation der Preservation API-Schnittstelle TR-S.512 aus [ETSI TS 119 512] auf die TR-ESOR-Eingangsschnittstelle TR-S.4</td></tr><tr><td>(L)XAIP-Prüfwerkzeug: „AIP-eIDAS-Signatur-Validator“</td><td>Validierung von (L)XAIP incl. der darin enthaltenen Signaturen, Siegeln und Zeitstempeln zum Zweck der Korrektheit und Interoperabilität</td></tr></table>

Tabelle 3: Tools zur TR-ESOR

<!-- page: 12 -->

# 2.3 Die IT-Referenzarchitektur

Ein Herzstück der TR-ESOR ist die empfohlene modulare und skalierbare IT-Referenzarchitektur für die Middleware, die in Abbildung 3 und Abbildung 4 dargestellt ist. Die Ausführungen in den Dokumenten der Technischen Richtlinie fokussieren auf eine Umsetzung dieser IT-Architektur. Die IT-Architektur bleibt dabei anwendungs-, hersteller- und produktunabhängig und kann so als Basis für eine TR-ESOR Implementierung dienen.

![Figure](images/image_000003_0cd3f343e718c977.png)

![Abbildung 3: Referenzarchitektur der TR-ESOR mit der TR-ESOR-Eingangsschnittstelle TR-S.4](images/image_000004_009ddcfd9d30c51f.png)

*Abbildung 3: Referenzarchitektur der TR-ESOR mit der TR-ESOR-Eingangsschnittstelle TR-S.4*

<!-- page: 13 -->

# 2.3.1 Module der Referenzarchitektur

Die in der TR-ESOR beschriebene Middleware umfasst drei Kernmodule:

- ArchiSafe-Modul,

- Krypto-Modul,

- ArchiSig-Modul,

- Optionales Upload-/Downloadmodul.

Die Middleware ist von den Geschäftsanwendungen entkoppelt und ebenso vom ECM/Langzeitspeicher zu trennen.

<!-- page: 14 -->

## 2.3.2 Welche Komponenten zählen nicht zur TR-ESOR-Middleware?

Nicht Teil der Middleware sind:

- Geschäftsanwendung (z.B. E-Akte, ERP, eRechnung, Fachverfahren etc.),

- XML-Adapter,

• ECM/Langzeitspeicher (z.B. Speichersysteme, Datenbank),

- Vertrauensdiensteanbieter zur Erzeugung oder Verifizierung qualifizierter elektronischer Signaturen, Siegel und/oder Zeitstempel.

## 2.4 Kernmodule der TR-ESOR

## 2.4.1 M.1: ArchiSafe Modul

Beschreibt das zentrale Modul der Referenzarchitektur, das den Informationsfluss regelt, Sicherheitsanforderungen an die Schnittstellen zu den IT-Anwendungen umsetzt und für eine Entkopplung von Anwendungssystemen und ECM/Langzeitspeicher sorgt.

Das Dokument erläutert Aufbau und Abgrenzung des Moduls und beschreibt funktionale Anforderungen und Sicherheitsanforderungen, die an dieses Modul gestellt werden.

Die Details zum ArchiSafe-Module finden in [TR-ESOR-M1].

## 2.4.2 M.2: Krypto Modul

Das Krypto-Modul deckt im Wesentlichen die kryptographischen Funktionen zur Hashwert-(Prüfsummen-) Berechnung über vorgelegte elektronische Dokumente, Prüfung von elektronischen Signaturen (elektronische Unterschrift), Siegeln (elektronische Bestätigung), Zeitstempeln (Nachweis, dass Daten zu einem bestimmten Zeitpunkt vorlagen) und Zertifikate sowie zur Einholung von qualifizierten Zeitstempeln. Dabei ist seit Version 1.2.1 zu beachten, dass das Modul bei der Signatur-/ Siegelvalidierung mindestens beide gängigen Validierungsmodelle, Kettenmodell und Schalenmodell, beinhalten muss. Die Erzeugung/Einholung qualifizierter elektronischer Signaturen ist optional.

Die Details zum Krypto-Modul finden sich in [TR-ESOR-M2].

## 2.4.3 M.3: ArchiSig Modul

Das ArchiSig Modul stellt die Funktionen für die Beweiswerterhaltung signierter wie unsignierter Dokumente auf Basis von Merkle Hashbäumen bereit, so dass Authentizität und Integrität der auf wirtschaftliche Weise erhalten bleiben. Für diesen Zweck spezifiziert der ERS-Standard RFC4998 und RFC6283 einen „reduzierten Hashbaum“, der alle Daten aus dem Hashbaum enthält, die für die Verifikation der Authentizität, Integrität und Existenz eines solchen Archivdatenobjekts erforderlich sind und als verkehrsfähige technische Beweisdaten gegenüber Dritten dienen können. Daneben kann das ArchiSig-Modul die eindeutige ArchivObjektID (AOID) je Archivdatenobjekt resp. VersionsID je Version eines Archivdatenobjekts erzeugen.

<!-- page: 15 -->

- Wenn nur der eingesetzte Signaturalgorithmus absehbar seine Sicherheitseignung verliert, aber der eingesetzte Hashalgorithmus beibehalten werden kann, ist es ausreichend, eine Zeitstempelerneuerung durchzuführen. Für diesen Zweck wird vor Eintritt dieses Zustandes ein neuer Zeitstempel über dem zuletzt erzeugten Zeitstempel erzeugt. Auf Basis dieses Prozesses entsteht mit der Zeit eine Folge von Archivzeitstempel, die in einer „ArchiveTimeStampChain“ enthalten sind.

- Falls der eingesetzte Hash-Algorithmus in absehbarer Zeit seine Sicherheitseigenschaften verliert, muss eine Hashbaum-Erneuerung durchgeführt werden. Hierzu werden für alle Archivdatenobjekte neue Hashwerte berechnet und mit einem neu erzeugten Archivzeitstempel versehen.

- Darüber hinaus unterstützt das ArchiSig-Modul u.a. auch die Erzeugung, den Abruf und Prüfung technischer Beweisdaten für den Nachweis der Integrität und Authentizität eines gespeicherten elektronischen Dokumentes und dessen Existenz zu einer bestimmten Zeit mittels der im Anhang TR-ESOR-ERS auf Basis von [RFC 4998] bzw. [RFC 6283] profilierten oder gemäß [RFC 4998] bzw. [RFC 6283] standardisierten, wie interoperablen technischen Beweisdaten (engl. Evidence Record). Bei der Erzeugung eines Evidence Records wird aus dem gesamten Hashbaum der reduzierter Hashbaum (siehe [RFC4998], [RFC6283]) und Abbildung 5 für das entsprechende Archivdatenobjekt oder die entsprechende Archivdatenobjekt-Gruppe gewonnen und in einen reduzierten Hash-Baum integriert. Das Ergebnis wird als „Evidence Record“ bezeichnet.

Das freie BSI-Prüfwerkzeug für Evidence Records unter einer Open Source Lizenz ist unter dem Link https://github.com/de-bund-bsi-tr-esor/ERVerifyTool
<MERGE>

zu finden. Das nachstehende Bild (Abbildung 5) verdeutlicht das Prinzip.

![Figure](images/image_000005_603835bacfb0357d.png)

Das Dokument M3 beschreibt die funktionale und technische Anforderungen des ArchiSig-Moduls.

Die Details zum ArchiSig-Modul finden sich in [TR-ESOR-M3].

<!-- page: 16 -->

# 2.4.4 Optionales Upload-/Download-Modul

Das optionale Upload-/Download-Modul wird nur benötigt, sofern für große Datenmengen ein logischer Archvidatencontainer (LXAIP s. Anhang F, Kap. 3.2) verwendet wird. In dem Fall ermöglicht es das optionale Upload-Modul, dass die Geschäftsanwendung oder der XML-Adapter (siehe Hauptdokument Kap. 7.4.6) die zu einem LXAIP zugehörigen Inhaltsdaten über dieses Upload-/Download-Modul extern in den ECM/Langzeitspeicher hochladen (speichern) resp. downloaden können.

Die Module sind im Hauptdokument der TR-ESOR im Kap. 7.4.4 bzw. 7.4.5 beschrieben.

# 2.4.5 Optionaler XML-Adapter

Der XML-Adapter ist eine optionale Komponente, die der Anbindung von Geschäftsanwendungen an die TR-ESOR Middleware dient und eine Archivierungsschnittstelle zwischen den Anwendungen der Applikationsschicht und dem ArchiSafe-Modul darstellt.

Es gibt u.a. die folgenden möglichen Funktionen des XML-Adapters:

• Erzeugung des (L)XAIP-Containers gem. TR-ESOR F,

- Konvertierung von Inhaltsdaten in langzeitaufbewahrungsfähige Formate,

- Anbindung der Geschäftsanwendung unter Kapselung der eigentlichen Middleware,

- Mapping der Identifier der TR-ESOR-Middlware (AOID/Versions-ID) auf Identifier der Geschäftsanwendungen.

Sofern ein XML-Adapter besteht, muss dieser die standardisierte Kommunikation zum ArchiSafe-Modul (Konnektor) übernehmen.

Der XML-Adapter ist typischerweise mandantenfähig kann wie folgt implementiert sein:

• als (fester) Bestandteil der Anwendung, d. h. als anwendungsintegrierte Archivierungsschnittstelle,

- als eigenständiger Dienst, der Datenstrukturen und Kommunikationsprotokoll in die standardisierten Formate des elektronischen Archivs überführt.

Der XML-Adapter ist der Konnektor zwischen Applikation und Middleware (sofern implementiert). Dieser XML-Adapter ist bei der Ablage oder der Änderung elektronischer Unterlagen beteiligt. Dabei erzeugt er aus den Anwendungsdaten einen (L)-XAIP-Container und meldet der Anwendung die, vorzugsweise von der Middleware erzeugte, AOID oder die Versions ID zurück.

# 2.4.6 Optionaler „ETSI TS119512 TR-ESOR Transformator“

„Das Open-Source-Werkzeug “ETSI TS119512 TR-ESOR Transformator” ist in der Lage, im Rahmen eines Bewahrungsproduktes bzw. Bewahrungsdienstes gemäß eIDAS eingehende Nachrichten im ETSI TS 119 512 - Schnittstellenformat auf das TR-ESOR S4 - Nachrichtenformat zu transformieren und an ein angeschlossenes TR-ESOR- System weiter zu leiten. So kann ein TR-ESOR konformes System mit der ETSI TS 119512 - Schnittstelle

<!-- page: 17 -->

in Europa genutzt werden, ohne dass vorher Änderung an dem TR-ESOR- System vorgenommen werden müssen.“ $ ^{8} $

Das Grobkonzept zu „ETSI TS119512 TR-ESOR Transformator“ findet sich hier:

https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI

TR 03125 Anlage E V1 2 2-Appendix.pdf

und das freie BSI-Tool „ETSI TS 119512 TR-ESOR Transformator unter einer Open Source Lizenz“ liegt hier:

https://github.com/de-bund-bsi-tr-esor/tresor-ETSITS119512-transformator.

## 2.4.7 Optionaler AIP-eIDAS-Signatur-Validator

Das Open-Source-Werkzeug AIP-eIDAS-Signatur-Validator ist in der Lage zum einen die Syntax von (L)XAIP-Container gegen die Vorgaben von TR-ESOR Anhang F zu prüfen sowie die enthaltenen elektronischen Signaturen, Siegel und Zeitstempel zu validieren und einen interoperablen Prüfbericht auszugeben.

## 2.5 Die Prozesse der TR-ESOR

Die Fach-Anwendungen bzw. der XML-Adapter bzw. der „ETSI TS119512 TR-ESOR Transformator“ rufen eine abstrakte, möglichst einfache Anwendungsschnittstelle, um eine der folgenden Prozesse auszuführen:

1) Bewahrung von kryptographisch signierten oder nicht signierten Daten,

a. Upload,

b. Download,

2) Änderung von bereits gespeicherten (L)XAIP-Containern,

3) Abruf ganzer (L)XAIP-Container oder Teile davon,

4) Löschen von (L)XAIP-Containern,

5) Abruf von technischen Beweisdaten (Evidence Records),

6) Prüfen einer (L)XAIP inkl. den darin enthaltenen oder separat übergebenen beweisrelevanten Daten (elektronische Signaturen, Siegel, Zeitstempel, etc.) oder technischen Beweisdaten.

Alle Schnittstellen sind als Web-Service realisiert, basierend auf [TR-ESOR-E] bzw. [ETSI TS119512] sowie auf den in [TR-ESOR-F] definierten Datentypen.

Diese einfachen Anwendungsschnittstellen werden im folgenden Text näher dargestellt.

$ ^{8} $  Siehe [TR-ESOR], V1.3

<!-- page: 18 -->

![Figure](images/image_000006_69f725a01c1d9c78.png)

![Abbildung 6: Die Schnittstellen und Funktionen der TR-ESOR IT-Referenzarchitektur auf Basis des eCard-API-Frameworks (TR-eCARD)](images/image_000007_85e633b011738e13.png)

*Abbildung 6: Die Schnittstellen und Funktionen der TR-ESOR IT-Referenzarchitektur auf Basis des eCard-API-Frameworks [TR-eCARD]*

<!-- page: 19 -->

## 2.5.1 Bewahrung – Funktionstyp: ArchiveSubmission

Der Bewahrungsprozess, der mit dem Funktionstyp ArchiveSubmission aufgerufen wird, ermöglicht die beweiswerterhaltende Einlagerung aufzubewahrender Daten als (L)XAIP-Archivdatencontainern in der TR-ESOR-Middleware.

Im Wesentlichen wird dabei ein (L)XAIP übergeben. Zurück erhält man im Erfolgsfall eine eindeutige Bezeichnung des (L)XAIP, genannt AOID (engl. Archive Object Identifier) (siehe [TR-ESOR-E, Kap. 3.1]).

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf PreservePO gemäß Abschnitt 5.3.3 gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.3] verwendet werden.

Mit dem AOID kann man später das dadurch eindeutig bezeichnete (L)XAIP wieder auslesen (vgl. Abschnitt 2.5.3), ändern (vgl. Abschnitt 2.5.2), . löschen (vgl. Abschnitt 2.5.5) oder zugehörige technischen Beweisdaten dazu (vgl. Abschnitt 2.5.4) anfordern kann.

Wenn das übergebene (L)XAIP elektronische Signaturen, Siegel oder Zeitstempel enthält, werden diese unter Verwendung der Verify-Funktion gemäß Teil 2 des eCard-API-Frameworks [TR-eCARD] vor der Archivierung geprüft (vgl. Abschnitt 2.5.6).

## 2.5.1.1. Upload

„Im Fall eines logischen XAIP (LXAIP) gemäß ([TR-ESOR-F], Kap. 3.2) ermöglicht es das optionale Upload-Modul, dass die IT-Anwendung oder der XML-Adapter die zu einem LXAIP zugehörigen Archivdatenobjekte über dieses Upload-Modul extern in den ECM/Langzeitspeicher hochladen (speichern) können.“9

## 2.5.1.2. Download

„Das optionale Download-Modul ermöglicht es, dass die IT-Anwendung oder der XML-Adapter im Fall eines logischen XAIP (LXAIP) gemäß ([TR-ESOR-F], Kap. 3.2) die zu einem LXAIP zugehörigen extern im ECM/Langzeitspeicher abgelegten Datenobjekte über das Download-Modul abrufen können.“ $ ^{10} $

## 2.5.2 Aktualisierung bereits archivierter Daten – Funktionstyp: ArchiveUpdate

Die TR-ESOR Middleware bietet auch die Möglichkeit der Aktualisierung des (L)XAIP-Containers, indem eine neue Version des (L)XAIP erzeugt wird, die die ursprünglich enthaltenen Objekte und zusätzlich die zusätzlich übergebenen Datenobjekte enthält.

Der Aufruf ArchiveUpdateRequest muss mindestens die folgenden Sub-Komponenten enthalten:

$ ^{9} $  Siehe [TR-ESOR], Kap. 7.4.4.

$ ^{10} $  Siehe [TR-ESOR], Kap. 8.4.5.

<!-- page: 20 -->

Ein ergänzendes XML-basiertes Delta-XAIP gemäß (ITR-ESOR-F], Abs. 3.1.6) bzw. Delta-LXAIP gemäß (ITR-ESOR-F], Abs. 3.2.2), das u.a. die AOID des (L)XAIP, die Vorgänger-VersionID, Verweise auf unverändert aus dieser übernommene Objekte und die zu ergänzenden Elemente enthält, die in einer neuen Version eines bereits abgelegten (L)XAIP ergänzt werden sollen.

Unter einer Änderung wird in diesem Zusammenhang das Hinzufügen von Daten, Dokumenten, Metadaten und beweisrelevanter Daten, sowie die Änderung von Metadaten verstanden.

Als Antwort auf einen ArchiveUpdateRequest wird ein entsprechendes ArchiveUpdateResponse-Element zurückgegeben, das im Erfolgsfall als Identifikator der neuen Version des (L)XAIPs, der neue Versions-Identifikator VersionID, enthält, bezogen auf die neu erzeugte Version in dem ursprünglich gespeicherten (L)XAIP (TR-ESOR-E, Kap. 3.2)].

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf UpdatePOC gemäß Abschnitt 5.3.3 gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.6] verwendet werden.

Der Änderungsprozess unterstützt vor allem bei der frühzeitigen beweissichernden Speicherung, z.B. beim ersetzenden Scannen nach TR-RESISCAN. So können Dokumente frühzeitig beweiswerterhaltend und sicher aufbewahrt, später entstehende Teile der zugehörigen Akte per Update dem Archivdatencontainer einfach hinzugefügt und daher eine Aufbewahrung im logischen Geschäftszusammenhang sichergestellt werden. Damit wird ein exponentielles Wachstum einzelner Archivdatencontainer mit wenigen Dateien und hiermit verbunden absehbar hohen Migrationsaufwänden und Performanceaufwänden vermieden. Ähnliche Fragen stellen sich bspw. bei elektronischen Rechnungen oder Vorgängen, deren eigentliche Aufbewahrungsfrist erst bspw. zu einem späteren Zeitpunkt (z.B. 01.01. des Folgejahres nach Rechnungsausgleich) oder nach Jahrzehnten beginnt, diese aus Nachweis-/Sicherheitsgründen oder aufgrund ersetzenden Scannens jedoch frühzeitig beweissicher abgelegt werden sollen.

## 2.5.3 Abfrage archivierter Daten – Funktionstyp: ArchiveRetrieval- / ArchiveData

## 2.5.3.1. ArchiveRetrieval

Um ein Lesen bereits archivierter (L)XAIPs möglich zu machen, bietet die TR-ESOR Middleware Prozesse zur Abfrage von archivierten (L)XAIPs oder (optional) einzelner Datenobjekte davon an.

Mit dem Funktionseingabeparameter ArchiveRetrievalRequest wird das zu einer übergebenen AOID und VersionID gehörende physische XAIP-Archivdatenobjekt gemäß [TR-ESOR-F] (Abs. 3.1), das logische XAIP gemäß [TR-ESOR-F] (Abs. 3.2) über die TR-ESOR-Middleware aus dem ECM-/Langzeitspeichersystem ausgelesen. Dabei kann eine Folge von Versions-Identifikatoren VersionID oder alle Versionen angefordert werden.

Sofern das VersionID-Element nicht angegeben ist, werden die zur letzten Version gehörigen Datenobjekte und Verwaltungsinformationen eines XAIPs bzw. LXAIPs zurückgeliefert.

<!-- page: 21 -->

Durch die Angabe von all (optionaler Parameter des Funktionsaufrufs ArchiveRetrievalRequest) werden alle existierenden Versionen eines Archivdatenobjektes zurückgeliefert.“ (siehe [TR-ESOR-E, Kap. 3.3]).

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf RetrievePO gemäß Abschnitt 5.3.3 gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.4] verwendet werden.

## 2.5.3.2. ArchiveData

Die Funktion ArchiveDataRequest ermöglicht lesenden Zugriff auf einzelne diskrete Datenelemente aus einem im zuvor abgelegten (L)XAIP ohne Rücklieferung des gesamten (L)XAIP (siehe [TR-ESOR-E, Kap. 3.6]).

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf Search gemäß Abschnitt 5.3.3 gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.9] verwendet werden.

## 2.5.3.3. Sonstige lesende Zugriffe

Daneben lässt es die TR-ESOR zu, von den Geschäftsanwendungen lesend auch direkt auf die im Speicher abgelegten Daten zuzugreifen, ohne die Middleware zu nutzen. Dies ist jedoch nur für lesenden Zugriff möglich – erleichtert jedoch den Abruf einzelner Datenobjekte.

# 2.5.4 Rückgabe technischer Beweisdaten – Funktionstyp: ArchiveEvidenceRequest

Die TR-ESOR Middleware ermöglicht es, dass bei Bedarf mittels des Aufrufs ArchiveEvidenceRequest für ein durch den Aufruf ArchiveSubmissionRequest (vgl. Abschnitt 2.5.1) gespeichertes (L)XAIP (siehe Abschnitt 2.6.1) ein entsprechender technische Beweisdatendatz „EvidenceRecord“ gemäß [RFC 4998] bzw. [RFC 6283] angefordert werden kann, durch den die Integrität und Authentizität des (L)XAIPs langfristig gewahrt und somit die Beweiskraft erhalten werden kann.

Die Rückgabe der technischen Belege auf Echtheit und Unverfälschtheit (Authentizität und Integrität) als „Evidence Records“ erfolgt mittels des ArchiveEvidenceResponse. (siehe [TR-ESOR-E, Kap. 3.4]).

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf RetrievePO gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.4] verwendet werden.

# 2.5.5 Löschen von Archivdaten – Funktionstyp: ArchiveDeletion

Zum endgültigen Entfernen der aufbewahrten Archivdatencontainer bietet die TR-ESOR Middleware die Funktion ArchiveDeletion zur Löschung des (L)XAIPs und der referenzierten Nutzdaten an.

Beim Löschen werden sämtliche Informations- und Metadaten sowie alle Versionen des Archivdatenobjektes und referenzierte Nutzdaten gelöscht. Da es sich hierbei um einen sehr kritischen Prozess handelt, kann dieser nur durch löschberechtigte Nutzer angestoßen werden. Es wird ein 4-Augen-Prinzip empfohlen.

<!-- page: 22 -->

Es kann jedoch auch eine Automatisierung des Prozesses für Archivdatenobjekte, deren gesetzliche Mindestaufbewahrungsfrist abgelaufen ist, implementiert werden.

Vor Ablauf der gesetzlichen Mindestaufbewahrungsfrist kann eine Löschung nur durch organisatorisch autorisierte Nutzer erfolgen und nur mit Angabe einer Begründung im Löschauftrag. Zur Nachvollziehbarkeit werden alle Löschvorgänge protokolliert. Die Löschung vor Ablauf der Mindestaufbewahrungsfrist kann zum Beispiel nötig werden, wenn es sich um personenbezogene Daten handelt und die betreffende Person der Speicherung der Daten nicht (oder nicht mehr) zustimmt. (DSGVO Konformität!).

Nach Übergabe des AOIDs und ggf. einer entsprechenden Begründung inklusive der Authentisierungs-informationen des Aufrufers für das Löschen wird das entsprechende (L)XAIP im Langzeitspeicher gelöscht.

Die Bestimmung der zur Löschung autorisierten Personen muss durch Sicherheitsmerkmale in der vorgelagerten Geschäftsanwendung erwirkt werden und ist nicht Aufgabe der TR-ESOR-Middleware.

(siehe [TR-ESOR-E, Kap. 3.5])

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf DeletePO gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.5] verwendet werden.

## 2.5.6 Prüfen von Archivdatencontainern samt der enthaltenen oder zusätzlich übergebenen beweisrelevanten Daten und technischen Beweisdaten – Funktionstyp Verify

Zur Prüfung eines (L)XAIP und darin enthaltener oder zusätzlich übergebener beweisrelevanter Daten (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrlisten, OCSP-Responses) sowie technischer Beweisdaten (Evidence Record) bietet die TR-ESOR Middleware die Funktion Verify (siehe [TR-ESOR-E, Kap. 3.7]).

Alternativ kann ab [TR-ESOR-E V1.3, Kap. 4] auch der Aufruf ValidateEvidence gemäß Abschnitt 5.3.3 gemäß dem Europäischen ETSI-Standard [ETSI TS 119 512, Kap. 5.3.8] verwendet werden.

## 2.6 Formate und Schnittstellen

Die TR-ESOR spezifiziert zum einen dezidierte Formate für Archivdatenobjekte und zum anderen eine Konkretisierung der Schnittstellen, so insbesondere die zentralen Eingangsschnittstelle TR-S.4 auf Basis des eCard-API-Frameworks $ ^{11} $ (siehe Abbildung 3) bzw. die [ETSI TS 119 512]-Schnittstelle TR-S.512 in der Profilierung [TR-ESOR-TRANS] (siehe Abbildung 4) mit dem Ziel der technischen Interoperabilität.

## 2.6.1 Formate und Datencontainer

## 2.6.1.1. Grundsatz

Anhang F spezifiziert vor allem die verbindlichen Datencontainer als Austauschformate zur beweiswerterhaltenden Aufbewahrung sowohl signierter als auch unsignierter Dokumente in Form

$ ^{11} $  Siehe https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/Technische-Richtlinien/TR-nach-Thema-sortiert/tr03112/TR-03112_node.html

<!-- page: 23 -->

selbsttragender Archivinformationspakete. Ziel ist es, alle zur Nachweisführung entsprechend den geltenden Aufbewahrungspflichten notwendigen Daten in einem Datencontainer in standardisierter wie herstellerneutraler Form verkehrsfähig aufzubewahren und so deren langfristigen Nachweis wie Nutzbarkeit zu ermöglichen.

Gemäß TR-ESOR sind folgende Containerformate möglich (Import und Export)

- Physischer XML-basierter „Archive Information Package(AIP)“$ ^{12} $ -Container XAIP,

- Logisches (L)XAIP.

Das ZIP-basierte Containerformat ASiC-AIP ist informativ beschrieben und für einen zukünftigen Einsatz angekündigt.

Die Umsetzung der Containerformate ist eine Voraussetzung zur technischen Interoperabilität der TR-ESOR-Middleware und für die TR-ESOR-Produkt Zertifizierung ab TR-ESOR V1.3.

Darüber hinaus beinhaltet die TR-ESOR F Empfehlungen für langfristig verfügbare und verkehrsfähige Datenformate für Informations- und Metadaten, z.B. ASCII, TIFF, PDF/A und XML, etc. Sie beschreibt detailliert Strukturen, Formate und Algorithmen für die Erzeugung und Interpretation kryptographischer Daten.

## 2.6.1.2. Aufbau (L)XAIP

Die nachstehende Grafik zeigt den Aufbau des (L)XAIP. Der Unterschied zwischen physischem XAIP und logischem Container (L)XAIP besteht darin, dass beim logischen Container in der DataObjectsSection nur Links auf die außerhalb des Containers abgelegten Inhaltsdaten enthalten sind.

Mit (L)XAIP wird XAIP oder LXAIP bezeichnet.

![Figure](images/image_000008_acfd5217e12329cb.png)

Den Aufbau des (L)XAIP zeigt folgende Tabelle im Überblick:

$ ^{12} $  Siehe [ISO14533-3]

<!-- page: 24 -->

<table><tr><td>Sektion</td><td>Kerninhalt</td></tr><tr><td>Package Header</td><td>generelle Informationen zum Archivdatenobjekt und zum Beispiel die Beschreibung der logischen Struktur des Objektes. Weiterer wichtiger Inhalt dieses Teils sind die AOID und das Versions-Manifest, das ein Protokoll der Versionswechsel darstellt.</td></tr><tr><td>MetaDataSection</td><td>Hier finden sich Folgen von Daten, die der Beschreibung des Geschäftskontextes oder des Archivierungskontextes dienen. Die Metadaten können verschiedenen Typen, Klassen und Kategorien zugehören. Es wird auch definiert, auf welches Nutzdatenobjekt sich die Metadateninformationen beziehen.</td></tr><tr><td>DataObjectionsSection</td><td>beinhaltet die Binärdaten und/oder XML-Daten des Archivdatenobjekts. Die hier vorhandenen Daten können durch die Informationen im Metadatenabschnitt genauer beschrieben werden. In diesem Abschnitt könnten zum Beispiel Inhaltsdaten in verschieden Datenformaten und auch ganze Akten unterschiedlicher Dokumente gespeichert werden.</td></tr><tr><td>CredentialSection</td><td>enthalten beweisrelevante Daten verschiedener Formen (z.B. elektronische Signaturen, Siegel, Zeitstempel, Zertifikate, Prüferergebnisse und -berichte) und technische Beweisdaten (Evidence Record) enthalten. Hier werden zum Beispiel auch die Prüfergebnisse und Protokolle abgelegt, die das Krypto-Modul bei Validierung der beweisrelevanten Daten oder technischen Beweisdaten erzeugt.</td></tr></table>

Tabelle 4: Aufbau (L)XAIP

Über sog. Protected Pointer im Package Header kann definiert werden, welche Teile (sog. Evidence Record relevant Objects [ERO] und Non-Evidence-Records-Relevant-Objects [NERO]) des (L)XAIP in die Hashberechnung zur Beweiswerterhaltung einbezogen werden.

Eine nähere Darstellung des XAIP zeigt folgende Abbildung 9 (Copyright: [ETSI TS119512, Anhang E).

<!-- page: 25 -->

![Figure](images/image_000009_43d206069a8c30cd.png)

Die Details finden sich in Anhang F zur TR-ESOR.

## 2.6.2 Ablage von elektronischen Signaturen, Siegeln, Zeitstempeln und technischen Beweisdaten (Evidence Record)

Aufgrund des Durchführungsbeschluss 2015/1506 [(EU) 2015/1506] sind die folgenden elektronischen Signatur- und Siegel-Formate zu unterstützen:

• CAdES, gem. CAdES Baseline Profile (ETSI TS 103173 v2.2.1),

• XAdES, gem. XAdES Baseline Profile (ETSI TS 103171 v.2.1.1),

• PAdES, gem. PAdES Baseline Profile (ETSI TS 103172 v.2.2.2),

• ASiC, gem. ASiC Baseline Profile (ETSI TS 103174 v.2.2.1). $ ^{13} $

Dabei können neben den o.g. elektronischen Signaturen/Siegel können auch weitere beweisrelevante kryptographische Artefakte innerhalb eines (L)XAIP abgelegt werden. Dazu gehören:

• Zeitstempel, gem. RFC3161

• Evidence Records, gem. RFC4998 oder RFC6283 als Technischer Beweisdatensatz.

$ ^{13} $  Siehe auch [LeitLieSig].

<!-- page: 26 -->

Hinweis $ ^{14} $ : Grundsätzlich wird bei der Ablage der signierten Daten und Signaturen innerhalb von XAIP folgende Grundregel stets angewandt:

- Handelt sich dabei um die abgesetzte (detached) Signatur, so werden die signierten Daten innerhalb der Dataobjects-Section und die Signatur innerhalb der Credential-Section abgelegt.

- Im Falle von verbundenen (attached, embedding, embedded) Signaturen werden die Daten in Abhängigkeit dessen, ob die Signatur oder die signierten Daten die äußere Hülle bilden abgelegt. Bilden die signierten Daten die äußere Hülle, so werden die Daten (hier Daten zusammen mit Signatur) innerhalb Dataobjects-Section abgelegt, andererseits (die Signatur bildet die äußere Hülle) sind die Daten innerhalb der Credential-Section abzulegen.

Die folgende Abbildung gibt einen Überblick der Ablage der möglichen Signatur- und Siegel-Varianten.

Selbsttragende Archivcontainer nach TR-ESOR ermöglichen eine herstellerunabhängig beweiswerterhaltende Aufbewahrung – langfristig und vertrauenswürdig *

![Figure](images/image_000010_a511f22d3ce91ac7.png)

## 2.6.3 Konkretisierung der Schnittstellen

Anhang E spezifiziert die [TR-ESOR]-Eingangs-Schnittstelle TR-S.4 (Kap. 3) oder die [ETSI TS119512]-Schnittstelle TR-S.512 (Kap. 4) sowie die inneren Schnittstellen zwischen den in der IT-Referenzarchitektur beschriebenen Modulen gemäß Kap. 2.3.1 und gewährleistet so die technische Interoperabilität der Middleware.

Die Umsetzung der TR-ESOR E ist eine wesentliche Voraussetzung zur technischen Interoperabilität einer TR-ESOR-Middleware und für die TR-ESOR-Produkt Zertifizierung ab TR-ESOR V1.3.

$ ^{14} $  Siehe [TR-ESOR-F], V1.3, Kap. 6.

<!-- page: 27 -->

Die Details finden sich in Anhang E zur TR-ESOR.

## 2.6.4 Evidence Record gem. RFC4998 oder RFC6283 als Technischer Beweisdatensatz

„Vor dem Hintergrund, dass einerseits nicht nur elektronische, sondern auch elektronisch signierte Dokumente aufbewahrt werden müssen und andererseits der Einsatz qualifizierter Signaturen beweis-rechtliche Vorteile mit sich bringen, kommen elektronischen Signaturen als Sicherungsmittel für die Aufbewahrung von Daten eine immer größere Bedeutung zu.“ $ ^{15} $

Dabei können elektronische Signaturen bzw. Siegel bzw. Zeitstempel im Laufe der Zeit einem „technischen Verfall“ unterliegen.

„Das ArchiSig-Modul TR-ESOR-Middleware implementiert für diesen Zweck eine kryptographische Lösung, „die insbesondere sicherstellt, dass das durch § 15 des Vertrauensdienstegesetzes [VDG, § 15]16 normierte Verfahren zur Aufrechterhaltung der Sicherheit und Vertrauenswürdigkeit elektronischer Signaturen, Siegel bzw. Zeitstempel durch geeignete Beweiswerterhaltungsmaßnahmen, z.B. erneuter qualifizierter elektronischer Zeitstempel, zuverlässig und wirtschaftlich, d. h. auch für große Datenmengen, erfüllt werden kann. ...Grundlage des ArchiSig-Moduls ist die informationstechnische Umsetzung des Evidence Record Syntax (kurz: ERS) Standards der IETF ([RFC4998] bzw. [RFC6283]). ERS definiert im Detail, wie geeignete Beweiserhaltungsmaßnahmen für große Dokumentenmengen automatisch durchgeführt werden können. Darüber hinaus legt der Standard die Datenformate fest, in denen die technischen Beweisdaten über einen unbegrenzten Zeitraum bereitgestellt und ausgetauscht werden. Datenschutz-technische Aspekte werden ebenso berücksichtigt, da mit dem ERS-Standard auch Teile aus dem Dokumentenbestand gelöscht werden können, ohne die Beweiskraft der übrigen Teile zu beeinträchtigen.“ $ ^{17} $

Weitere Details sind auch dem Kap. 2.4.3 zu entnehmen.

Die Details zum Evidence Record finden sich in [RFC 4998] bzw. [RFC6283] und in Anlage TR-ESOR-ERS: Profilierung der Evidence Records gemäß RFC4998 und RFC6283.

Das freie BSI-Prüfwerkzeug für Evidence Records unter einer Open Source Lizenz ist unter dem Link https://github.com/de-bund-bsi-tr-esor/ERVerifyTool zu finden.

$ ^{15} $  Siehe [FiKoHü09].

$ ^{16} $  Siehe auch [ETSI SR 019 510], [ETSI TS 119 511] und [ETSI TS 119 512].

$ ^{17} $  Siehe [TR-ESOR], Kap. 10.3.

<!-- page: 28 -->

## 2.6.5 Prüfberichte

Die englischsprachige Anlage VR spezifiziert die Prüfberichte (engl. Verification Reports) auf Basis von [OASIS] bei der Prüfung von Signaturen, der im (L)XAIP einschließlich der enthaltenen beweisrelevanten Daten (Signaturen, Siegel, Zeitstempel etc.) sowie der technischen Beweisdaten (Evidence Records) zur Gewährleistung der technischen Interoperabilität.

Anhang ERS spezifiziert die technischen Beweisdaten (Evidence Records) nach [TFC4998] und [RFC6283] näher und ermöglicht so die system- und plattformunabhängige Interpretierbarkeit der Daten sowie Interoperabilität.

Die Details finden sich im Anhang VR zur TR-ESOR.

## 2.7. Zertifizierung

„Aktuell wurden von ETSI auf Basis von [eIDAS-VO] die zwei Standards für qualifizierte und nicht-qualifizierte Bewahrungsdienste (engl: „Preservation Trust Service“) veröffentlicht:

- ETSI TS 119 511 Policy and security requirements for trust service providers providing long-term preservation of digital signatures or general data using digital signature techniques [ETSI TS 119 511],

- ETSI TS 119 512 Protocols for trust service providers providing long-term data preservation services [ETSI TS 119 512].

[eIDAS-VO] und die ETSI-Standards unterscheiden dabei zwischen zwei Vertrauens-Leveln bzgl. Vertrauensdienste und Vertrauensdienstbetreiber:

• normaler Vertrauensdienst und Vertrauensdienstbetreiber (TSP) und

- qualifizierter Vertrauensdienst und Vertrauensdienstbetreiber (QTSP), der zusätzliche gesetzliche Vorgaben erfüllen muss und der Gegenstand von sich periodisch wiederholenden „independent third party conformity assessments by accredited conformity assessment bodies (CAB)“ [ASS 119 511, Anhang 1] ist.

(Q)TSP bezeichnet TSP oder QTSP. (Qualifizierte oder nicht qualifizierte) Bewahrungs-Vertrauensdienstbetreiber (engl.: preservation service providers) werden mit (Q)PSP abgekürzt.

Die Zertifizierungsverfahren von (Q)PSP und TR-ESOR-Produkten in Deutschland greifen unmittelbar ineinander – ein TR-ESOR-zertifiziertes Produkt und dessen Einsatz nach dem Stand der Technik ist eine wesentliche technische Grundlage zur Zertifizierung des (Q)TSP.

<!-- page: 29 -->

Die folgende Abbildung 11 zeigt das Zusammenspiel zwischen den Zertifizierungsverfahren von Bewahrungs-Vertrauensdienstbetreiber (Q)PSP und TR-ESOR-Produkten.

![Figure](images/image_000011_b18a64c83ea09651.png)

Dabei wird die Zertifizierung von (qualifizierten) Bewahrungsdiensteanbietern durch nationale Konformitätsbewertungsstellen unter der Aufsicht der Bundesnetzagentur durchgeführt (siehe [ETSI EN 319 403] und [eIDAS-VO]. Für diese Zertifizierung wurden vom BSI in Abstimmung mit der Bundesnetzagentur die folgenden Prüfkriterien erstellt:

- BSI Criteria for Assessing: Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 1: Assessment Criteria for all TSP - ETSI EN 319 401 ([ASS 319 401]) sowie

- BSI Criteria for Assessing: Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 2: Assessment Criteria providing long-term preservation of digital signatures or general data using digital signature techniques - ETSI TS 119 511 ([ASS 119 511]).

Nähere Angaben zum Zusammenspiel zwischen den Zertifizierungsverfahren von (Q)TSP und TR-ESOR-Produkten im Detail sind im Assessment-Handbuch [ASS 119 511] zu finden. Das Zertifizierungsverfahren von TR-ESOR-Produkten wird im folgenden Text dargestellt.

# Hinweis:

Falls ein (qualifizierter) Bewahrungsdienst ein TR-ESOR zertifiziertes Produkt

- ab V1.2.1 oder V1.2.1 gemäß [TR-ESOR-C.1] und [TR-ESOR-APP] oder

- ab V1.3

einsetzt, entfallen die Assessment-Testschritte in [ASS 119 511], die äquivalent zu entsprechenden TR-ESOR-Testschritten sind, unter den folgenden Bedingungen:

a) Es liegt der Konformitätsbewertungsstelle der Prüfbericht der Zertifizierung des TR-ESOR-Produktes sowie im Bedarfsfall auch das zugehörige Prüfprotokoll nach Anfrage vor.

<!-- page: 30 -->

b) Anhand eines Vergleichs der digitalen „Fingerabdrücke (engl. Fingerprints)“ der relevanten Programme des TR-ESOR-Produkts in Produktion mit denen der TR-ESOR-Zertifizierung (siehe auch Kapitel 8.1) kann die Konformitätsbewertungsstelle prüfen, dass das zertifizierte TR-ESOR-Produkt tatsächlich in Produktion eingesetzt ist.“ $ ^{18} $

Weitere Details zur TR-ESOR-Konformitätsprüfung TR-ESOR V1.2.2, sowie TR-ESOR V1.3 bzw. zur Zertifizierung von Bewahrungsdiensten gemäß [eIDAS-VO], [ETSI TS 119 511] sowie [TR-ESOR] sind in den folgenden Dokumenten und Links zu finden:

• TR-ESOR V1.2.1:

○ [TR-ESOR-C.1] BSI TR 03125: Preservation of Evidence of Cryptographically Signed Documents: Annex TR-ESOR-C.1: Conformity Test Specification (Level 1 - Functional Conformity), V1.2.1

• TR-ESOR V1.2.2:

○ [TR-ESOR-C.1] BSI TR 03125: Preservation of Evidence of Cryptographically Signed Documents: Annex TR-ESOR-C.1: Conformity Test Specification (Level 1 - Functional Conformity), V1.2.2

○ [TR-ESOR-APP] BSI TR 03125: Profilierungen im Rahmen der BSI Technischen Richtlinie 03125: Beweiswerterhaltung kryptographisch signierter Dokumente, Anlage TR-ESOR-Profile-APP: Appendix für TR-ESOR V1.2.1 und TR-ESOR V1.2.2 – Profilierung einiger Assessment-Kriterien auf Basis von ETSI TS 119 511, V1.2.1 und V1.2.2

- Bewahrungsdienste gemäß [eIDAS-VO], [ ETSI TS 119 401] und [ETSI TS 119 511]

○ [ASS 319 401] BSI, Criteria for Assessing: Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 1: Assessment Criteria for all TSP - ETSI EN 319 401, 2020.

○ [ASS 119 511] BSI, Criteria for Assessing: Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 2: Assessment Criteria providing long-term preservation of digital signatures or general data using digital signature techniques - ETSI TS 119 511, 2020.

# 2.8. Anwendungshinweise

## 2.8.1. Grundsatz

Maßnahmen zur Beweiswerterhaltung (gem. (61) und Art. 34 [eIDAS-VO] sowie gemäß des relevanten ETSI-Standards [ETSI TS 119 511], der auch in die [TR-ESOR] eingeflossen ist) sind notwendig, bevor eines der folgenden Kriterien für Signatur/Siegel/Zeitstempel eintritt.

• Die Sicherheitseignung der zugrundeliegenden Algorithmen ist nicht mehr gegeben.

• Die Gültigkeit der zugrundeliegenden Zertifikate läuft aus.

• Die elektronischen Signaturen, Siegel bzw. Zeitstempel sind nicht mehr prüfbar.

$ ^{18} $  Auszug aus [TR-ESOR], V1.3, Kap. 9

<!-- page: 31 -->

Wenn das kryptographisch signierter Dokumente erst kurz vor Ablauf der Sicherheitseignung der Signatur- bzw. Hash-Algorithmen in ein TR-ESOR-System abgelegt wird und vorher in der E-Akte verwaltet wird, kann der Signatur-Zeitpunkt nicht mehr bewiesen werden und überhaupt ein „Proof of Existence“ des signierten Dokumentes für den vorgegebenen damaligen Signaturzeitpunkt nicht vorgelegt werden, wenn nicht vorher zusätzliche Maßnahmen ergriffen werden.

Ansonsten ist eine nachträgliche erfolgreiche Validierung der (qualifizierten) Signatur somit unter diesen Umständen nicht mehr möglich.

# Daher gilt:

Sollte die Umsetzung der Ablage in ein TR-ESOR-System erst kurz vor Ablauf der Sicherheitseignung der kryptographischen Algorithmen bzw. der Zertifikats-Gültigkeit erfolgen, so muss die E-Akte-Anwendung in Hinblick auf die Notwendigkeit des „Beweis der Existenz und Gültigkeit“ in jedem Fall

- nach Erzeugung einer elektronischen Signatur, Siegel bzw. Zeitstempel jeweils die digitalen Signaturtechniken auf Ihre Gültigkeit prüfen lassen und einen Zeitstempel erstellen lassen und die Validierungsdaten und den Zeitstempel mit abspeichern,

um die Voraussetzung für die Fähigkeiten zur

- Prüfung der eingesetzten digitalen Signaturen,

- Bewahrung des Gültigkeitsstatus der digitalen Signaturen

- Erzeugung des „Beweis der Existenz und Gültigkeit“ der signierten Daten zum Zeitpunkt der Signaturerstellung

zu erhalten.

Daher wären, neben dem aus gesetzlichen Gründen ohnehin notwendigen TR-ESOR-System, folgende zusätzliche Investitionen in das E-Akte-System erforderlich, wie in der folgenden Abbildung 12 dargestellt:

- Anbindung an einen (qualifizierten) Vertrauensdienst zur Erzeugung von qualifizierten Zeitstempeln oder grundsätzliche Erzeugung einer AdES-T-Signatur wie dies auch die Leitlinie von BSI und BNetzA ausführt $ ^{19} $

- Anbindung an einen (qualifizierten) Vertrauensdienst zur Prüfung von Signaturen, Siegeln und (qualifizierten) Zeitstempeln

$ ^{19} $  BSI:
https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Leitlinie_fuer_digitale_Signatur-Siegel-Zeitstempelformate.pdf und
BNetzA:

https://www.elektronische-vertrauensdienste.de/EVD/SharedDocuments/Downloads/QES/BSI_TR_03125.pdf

<!-- page: 32 -->

- Anbindung einer Signaturprüfsoftware (z.B. Krypto-Modul in TR-ESOR) incl. Abruf der Zertifikatsstatusinformationen (z.B. Sperrlisten, OCSP) bei den (qualifizierten) Vertrauensdiensten zur Prüfung des Status der Zertifikate der jeweiligen qualifizierten elektronischen Signatur/Siegel

- Betrieb einer Komponente zur Überwachung und Erneuerung der Algorithmen

![E-Akte bei verspäteter Ablage in TR-ESOR-System](images/image_000012_400dd389c2210832.png)

*E-Akte bei verspäteter Ablage in TR-ESOR-System*

Da zum einen nicht vorhersehbar ist, wann die Sicherheitseignung der verwandten Signaturtechnologien ausläuft, birgt die Aufbewahrung kryptographisch signierter Dokumente ohne Beweiswerterhaltung ein hohes Risiko bzgl.

a) des Verlustes des Beweiswerts oder

b) eines sehr hohen Aufwands, bei kurzfristigem Ablauf der Sicherheitseignung.

Fazit: Da eine E-Akte-Anwendung die Funktionen zur Beweiswerterhaltung nicht beinhaltet, ist auch aus diesem Grund die frühzeitige Ablage kryptographisch signierte Dokumente über ein TR-ESOR-System empfehlenswert.

## 2.8.2. Lösungsempfehlung

<!-- page: 33 -->

Der in TR-ESOR für Behörden verbindlich vorgesehene (L-)XAIP-Container ermöglicht die Ablage der Dokumente im Aktenzusammenhang. Über den Update-Prozess können dem (L-)XAIP-Container einer Akte/eines Vorgangs, über die gesamte Lebensdauer der Akte/dem Vorgang weitere Dokumente hinzugefügt werden. Der Zugriff auf die beweiswerterhaltend aufbewahrten Dokumente erfolgt in jedem Fall durch das E-Akte-System. Für den Nutzer im E-Akte-System ändert sich insofern an der Arbeit mit der E-Akte erfahrungsgemäß nichts, da der Zugriff weiterhin über die E-Akte erfolgen kann.

# Aus der Praxis empfiehlt sich folgende Lösungssoption

Frühzeitige beweissichere Ablage aller:

• signierten/gesiegelten/zeitgestempelten Dokumente,

• abgeschlossenen Dokumente.

im Aktenzusammenhang im (L-)XAIP:

Je Akte/Vorgang wird 1 (L-)XAIP gebildet. Die Dokumente einer Akte/eines Vorgangs finden sich immer in einem (L-)XAIP). Die Dokumente werden mit einem Minimalset an Metadaten im zugehörigen (L-)XAIP abgelegt. Sobald ein neues Dokument zum entsprechenden (L-)XAIP hinzukommt, wird eine neue Version angelegt, so dass die quasi archivierte Akte bzw. der Vorgang sukzessive wächst. Sobald die Akte/der Vorgang abgeschlossen, also z.d.A-verfügt wurde, können die übrigen Dokumente einschl. Metadaten ebenso dem zugehörigen (L-)XAIP hinzugefügt werden.

Als Beispiel kann hier ersetzendes Scannen nach TR-RESISCAN gelten, dabei würde das gescannte Dokument zunächst über [TR-ESOR] abgelegt und der E-Akte ein Link oder, je nach Leistungsfähigkeit der Infrastruktur, eine Kopie des Dokuments übergeben. Alle weiteren Dokumente des Vorgangs können sukzessive durch Update dem zugehörigen (L-)XAIP über [TR-ESOR] hinzugefügt werden.

Hinsichtlich der Datenhaltung bestehen dabei zwei Alternativen, jeweils abhängig von der vorhandenen Infrastruktur:

<table><tr><td>Hohe Performance</td><td>Begrenzte Performance</td></tr><tr><td>Keine Datenredundanz, daher archivierte Dokumente werden nur in [TR-ESOR] aufbewahrt, ohne zusätzliche Kopie in E-Akte</td><td>Kopie der archivierten Dokumente in der E-Akte</td></tr></table>

Tabelle 5: Optionen zur Datenhaltung

Hinsichtlich der doppelten Datenhaltung ist zu beachten, dass die [TR-ESOR] keine Vorgaben an den ECM/Langzeitspeicher enthält. Wie in Abbildung 13 dargestellt, ist der Anwender hinsichtlich der Ausgestaltung des ECM/Langzeitspeicher also frei. Dabei kann es sich z.B. um:

• Datenbank der E-Akte,

- Drittspeichersystem,

- Cloud,

• etc.

<!-- page: 34 -->

handeln. Es ist lediglich zu beachten:

- Schreibende/ändernde/löschende Zugriffe auf (L-)XAIP bzw. Dokumente, die via [TR-ESOR] abgelegt wurden sowie zur Beweiswerterhaltung (Neusignierung/Neuverhashung) nur über [TR-ESOR],

- Lesende Zugriffe auf (L-)XAIP bzw. Dokumente, auch direkt, ohne [TR-ESOR] möglich.

![Figure](images/image_000013_0f253cf2ed728aaf.png)

<!-- page: 35 -->

Abkürzungsverzeichnis

<table><tr><td>Abkürzung</td><td>Bedeutung</td></tr><tr><td>AOID</td><td>Archivobjekt ID</td></tr><tr><td>CRM</td><td>Customer Relationship Management</td></tr><tr><td>ECM</td><td>Enterprise Content Management</td></tr><tr><td>ERO</td><td>Evidence Record relevant Objects</td></tr><tr><td>ERS</td><td>Evidence Record Syntax</td></tr><tr><td>LXAIP</td><td>Logisches XML-formatiertes Archivinformationspaket</td></tr><tr><td>NERO</td><td>Non Evidence Record relevant Objects</td></tr><tr><td>QES</td><td>Qualifizierte elektronische Signatur</td></tr><tr><td>QESI</td><td>Qualifiziertes elektronisches Siegel</td></tr><tr><td>QZS</td><td>Qualifizierter elektronischer Zeitstempel</td></tr><tr><td>TR</td><td>Technische Richtlinie</td></tr><tr><td>VDG</td><td>Vertrauensdienstegesetz</td></tr><tr><td>VDV</td><td>Vertrauensdiensteverordnung</td></tr><tr><td>VO</td><td>Verordnung</td></tr><tr><td>XAIP</td><td>XML-formatiertes Archivinformationspaket</td></tr></table>

Tabelle 6: Abkürzungsverzeichnis

<!-- page: 36 -->

Bibliographie

<table><tr><td>[2015/1506/EU]</td><td>DURCHFÜHRUNGSBESCHLUSS (EU) 2015/1506 DER KOMMISSION zur Festlegung von Spezifikationen für Formate fortgeschrittener elektronischer Signaturen und fortgeschrittener Siegel, die von öffentlichen Stellen gemäß Artikel 27 Absatz 5 und Artikel 37 Absatz 5 der Verordnung (EU) Nr. 910/2014 des Europäischen Parlaments und des Rates über elektronische Identifizierung und Vertrauensdienste für elektronische Transaktionen im Binnenmarkt anerkannt werden, 8. September 2015</td></tr><tr><td>[Ahm18]</td><td>Ahmad, J.; Korte, U.; Schumacher: Sicherheitsrelevante Module der eAkte: TR-RESISCAN und TR-ESOR in der praktischen Umsetzung, 2018</td></tr><tr><td>[AhKo18]</td><td>Ahmad, J.; Korte, Dr. U. Vertrauenswürdige E-Akte auf Basis von TR-RESISCAN &amp; TR-ESOR, 2018.</td></tr><tr><td>[Ahmad19]</td><td>Ahmad, J.; Schwalm, S. Sicherheitsrelevante Module der E-Akte: TR-RESISCAN und TR-ESOR in der Umsetzung, 2019</td></tr><tr><td>[Ass 319 401]</td><td>BSI, Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 1: Assessment Criteria for all TSP - ETSI EN 319 401</td></tr><tr><td>[Ass 119 511]</td><td>BSI, Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 2: Assessment Criteria providing long-term preservation of digital signatures or general data using digital signature techniques - ETSI TS 119 511</td></tr><tr><td>[BMI12]</td><td>Bundesministerium des Innern (Hrsg): Organisationskonzept elektronische Verwaltungsarbeit. Baustein E-Akte., Berlin 2012.https://www.verwaltunginnovativ.de/DE/Verwaltungsdigitalisierung/orgkonzept_verwaltung/orgkonzept_verwaltung_node.html</td></tr><tr><td>[BNetzA-TSP]</td><td>Bundesnetzagentur (BNetzA): Elektronische Vertrauensdienste.https://www.bundesnetzagentur.de/EVD/DE/Verbraucher/Vertrauensdienste/Vertrauensdienste-start.html</td></tr><tr><td>[BSI-GSK]</td><td>Bundesamt für Sicherheit in der Informationstechnik (BSI): IT-Grundschutz-Kompendium,https://www.bsi.bund.de/DE/Themen/ITGrundschutz/ITGrundschutzKompendium/itgrundschutzKompendium_node.html</td></tr><tr><td>[BSIRilieSig]</td><td>Bundesamt für Sicherheit in der Informationstechnik (BSI): Leitlinie für digitale Signatur-/Siegel-, Zeitstempelformate sowie technische Beweisdaten (Evidence Record)https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Leitlinie_fuer_digitale_Signatur-Siegel-Zeitstempelformate.pdf</td></tr><tr><td>[DIN31644]</td><td>DIN 31644:2012 Information und Dokumentation – Kriterien für vertrauenswürdige digitale Langzeitarchive. 2012</td></tr><tr><td>[DIN31647]</td><td>DIN 31647:2015 Beweiswerterhalt kryptografisch signierter Dokumente, 201</td></tr><tr><td>[(EU) 2015/1506]</td><td>Durchführungsbeschluss (EU) 2015/1506 der Kommission vom 8. September 2015 zur Festlegung von Spezifikationen für Formate fortgeschrittener elektronischer Signaturen und fortgeschrittener Siegel, die von öffentlichen Stellen gemäß Artikel 27 Absatz 5 und Artikel 37 Absatz 5 der Verordnung (EU) Nr. 910/2014 des Europäischen Parlaments und des Rates über elektronische Identifizierung und Vertrauensdienste für elektronische Transaktionen im Binnenmarkt anerkannt werden.</td></tr><tr><td>[EGovG]</td><td>Gesetz zur Förderung der elektronischen Verwaltung (E-Government-Gesetz - EGovG) vom 25.07.2013</td></tr><tr><td>[eIDAS-VO]</td><td>Verordnung (EU) Nr. 910/2014 des Europäischen Parlaments und des Rates über elektronische Identifizierung und Vertrauensdienste für elektronische Transaktionen im Binnenmarkt und zur Aufhebung der Richtlinie 1999/93/EG“ vom 23.07.2014</td></tr></table>

<!-- page: 37 -->

[eIDAS-DG] Gesetz zur Durchführung der Verordnung (EU) Nr. 910/2014 des Europäischen Parlaments und des Rates vom 23. Juli 2014 über elektronische Identifizierung und Vertrauensdienste für elektronische Transaktionen im Binnenmarkt und zur Aufhebung der Richtlinie 1999/93/EG. Bundesgesetzblatt Jahrgang 2017 Teil I Nr. 52, ausgegeben zu Bonn am 28. Juli 2017

[ETSI EN 319 102-1] ETSI EN 319 102 – 1, Electronic Signatures and Infrastructures (ESI); Procedures for Creation and Validation of AdES Digital Signatures; Part 1: Creation and Validation, v1.1.1, (2016-05), siehe unter http://www.etsi.org/deliver/etsi_en/319100_319199/31910201/01.01.01_60/en_31910201v010101p.pdf

[ETSI EN 319 122-1] ETSI EN 319 122 – 1, Electronic Signatures and Infrastructures (ESI); CAdES digital signatures, Part 1: Building blocks and CAdES baseline signatures, v1.1.1, (2016-04), siehe unter http://www.etsi.org/deliver/etsi_en/319100_319199/31912201/01.01.01_60/en_31912201v010101p.pdf

[ETSI EN 319 132-1] ETSI EN 319 132 – 1, Electronic Signatures and Infrastructures (ESI); XAdES digital signatures, Part 1: Building blocks and XAdES baseline signatures, v1.1.1, (2016-04), siehe unter http://www.etsi.org/deliver/etsi_en/319100_319199/31913201/01.01.01_60/en_31913201v010101p.pdf

[ETSI EN 319 142-1] ETSI EN 319 142 – 1, Electronic Signatures and Infrastructures (ESI); PAdES digital Signatures, Part 1: Building blocks and PAdES baseline signatures, v1.1.1 (2016-04), siehe unter http://www.etsi.org/deliver/etsi_en/319100_319199/31914201/01.01.01_60/en_31914201v010101p.pdf

[ETSI EN 319 162-1] ETSI EN 319 162 – 1, Electronic Signatures and Infrastructures (ESI); Associated Signature Containers (ASiC), Part 1: Building blocks and ASiC baseline containers, v1.1.1 (2016-04), siehe unter http://www.etsi.org/deliver/etsi_en/319100_319199/31916201/01.01.01_60/en_31916201v010101p.pdf

[ETSI EN 319 401] ETSI EN 319 401, Electronic Signatures and Infrastructures (ESI); General Policy Requirements for Trust Service Providers. ETSI v2.2.1 (2018-04)

[ETSI TS 103 171] ETSI TS 103 173, Electronic Signatures and Infrastructures (ESI); XAdES Baseline Profile, v.2.1.1 (2012-03), http://www.etsi.org/deliver/etsi_ts/103100_103199/103171/02.01.01_60/ts_103171v020101p.pdf

[ETSI TS 103 172] ETSI TS 103 172, Electronic Signatures and Infrastructures (ESI); PAdES Baseline Profile, v.2.2.2 (2013-04), https://www.etsi.org/deliver/etsi_ts/103100_103199/103172/02.02.02_60/ts_10312v020202p.pdf

[ETSI TS 103 173] ETSI TS 103 173, Electronic Signatures and Infrastructures (ESI); CAdES Baseline Profile, v.2.2.1 (2013-04), http://www.etsi.org/deliver/etsi_ts/103100_103199/103173/02.02.01_60/ts_10317v020201p.pdf

[ETSI TS 103 174] ETSI TS 103 174, Electronic Signatures and Infrastructures (ESI); ASiC Baseline Profile, v.2.2.1 (2013-06), https://www.etsi.org/deliver/etsi_ts/103100_103199/103174/02.02.01_60/ts_10314v020201p.pdf

[ETSI TS 119 511] ETSI TS 119 511, Electronic Signatures and Infrastructures (ESI); Policy and security requirements for trust service providers providing long-term preservation of digital signatures or general data using digital signature techniques, V1.1.1 (2019-06)

<!-- page: 38 -->

<table><tr><td></td><td>https://www.etsi.org/deliver/etsi_ts/119500_119599/119511/01.01.01_60/ts_119511v01010l.pdf</td></tr><tr><td>[ETSI TS 119 512]</td><td>ETSI TS 119 512, Electronic Signatures and Infrastructures (ESI); Protocols for trust service providers providing long-term data preservation services, V1.1.1 (2020-01),https://www.etsi.org/deliver/etsi_ts/119500_119599/119512/01.01.01_60/ts_119512v0101010l.pdf</td></tr><tr><td>[F06]</td><td>S. Fischer-Dieskau: Das elektronisch signierte Dokument als Mittel zur Beweissicherung, Baden-Baden, 2006.</td></tr><tr><td>[Gia11]</td><td>David Giaretta: Advanced digital preservation. London 2011</td></tr><tr><td>[Hue18]</td><td>D. Hühnlein; J. Ahmad, U. Korte: Vertrauenswürdige Digitalisierung auf Basis von TR-RESISCAN und TR-ESOR, DACH-Security 2018. Gelsenkirchen 2018</td></tr><tr><td>[Hue19]</td><td>D. Hühnlein; J. Ahmad, U. Korte: Sichere Digitalisierung mit TR-RESISCAN und TR-ESOR - Auf dem Weg zur digitalen Bundesverwaltung, DUD 4/2019</td></tr><tr><td>[IETF RFC2119]</td><td>IETF RFC 2119, Key words for use in RFCs to Indicate Requirement Levels, https://www.ietf.org/rfc/rfc2119.txt</td></tr><tr><td>[IETF RFC3161]</td><td>IETF RFC 3161, Time-Stamp Protocol (TSP), https://www.ietf.org/rfc/rfc3161.txt</td></tr><tr><td>[IETF RFC4998]</td><td>IETF RFC 4998, Evidence Record Syntax (ERS), https://www.ietf.org/rfc/rfc4998.txt</td></tr><tr><td>[IETF RFC5816]</td><td>IETF RFC 5816, ESSCertIDv2 Update for RFC 3161, https://www.ietf.org/rfc/rfc5816.txt</td></tr><tr><td>[IETF RFC6283]</td><td>IETF RFC 6283, Extensible Markup Language Evidence Record Syntax (XMLERS), https://www.ietf.org/rfc/rfc6283.txt</td></tr><tr><td>[ISO13527]</td><td>ISO 13527:2010, Space data and information transfer systems -- XML formatted data unit (XFDU) structure and construction rules, 2010</td></tr><tr><td>[ISO15489]</td><td>ISO 15489-1:2016: Information and documentation - Records management - Part 1: Concepts and principles. 2016</td></tr><tr><td>[ISO14533-1]</td><td>ISO 14533-1:2014, Processes, data elements and documents in commerce, industry and administration -- Long term signature profiles -- Part 1: Long term signature profiles for CMS Advanced Electronic Signatures (CAdES)</td></tr><tr><td>[ISO14533-2]</td><td>ISO 14533-2:2012 Processes, data elements and documents in commerce, industry and administration -- Long term signature profiles -- Part 2: Long term signature profiles for XML Advanced Electronic Signatures (XAdES)</td></tr><tr><td>[ISO14533-3]</td><td>ISO 14533-3:2017 Processes, data elements and documents in commerce, industry and administration -- Long term signature profiles -- Part 3: Long term signature profiles for PDF Advanced Electronic Signatures (PAdES)</td></tr><tr><td>[ISO14721]</td><td>ISO 14721, Space data and information transfer systems -- Open archival information system (OAIS) -- Reference model, 2012</td></tr><tr><td>[ISO30300]</td><td>ISO 30300:2020. Information and documentation - Management systems for records - Fundamentals and vocabulary</td></tr><tr><td>[Ko13]</td><td>U. Korte, D. Hühnlein, S. Schwalm: Vertrauenswürdige und beweiswerterhaltende elektronische Langzeitspeicherung auf Basis von DIN 31647 und BSI-TR-03125, Informatik 2013, GI-LNI, P220, ISBN 978-3-88579-614-5, S. 550-566, 2013</td></tr><tr><td>[Ko14]</td><td>U. Korte, D. Hühnlein, S. Schwalm: Standards for the preservation of evidence and trust. Proceedings Archiving 2014, Springfield 2014 S. 9-14</td></tr><tr><td>[KoHu14]</td><td>U. Korte, D. Hühnlein, S. Schwalm: Standards und Lösungen zur langfristigen Beweiswerterhaltung. Proceedings DACH-Security 2014. S. 46-58. Frechen 2014</td></tr></table>

<!-- page: 39 -->

<table><tr><td>[Ko15]</td><td>U. Korte, D. Hühnlein, S. Schwalm: Ersetzendes Scannen und Beweiswerterhaltung mit SAP. Proceedings DACH-Security 2015. S. 72-85. Frechen 2015</td></tr><tr><td>[Ko16]</td><td>U. Korte, D. Hühnlein, S. Schwalm, T. Kusber: Beweiswerterhaltung im Kontext eIDAS - eine Case Study. DACH-Security 2016, Frechen 2016 S. 379-392</td></tr><tr><td>[Ko17]</td><td>U. Korte, D. Hühnlein, S. Schwalm, T. Kusber, M. Prechtl, B. Wild: Datenpakete zur Informations- und Beweiswerterhaltung. Ein Vergleich. DACH-Security 2017. Frechen 2017 S. 291-303</td></tr><tr><td>[Ko18]</td><td>U. Korte, T. Kusber, S. Schwalm: Vertrauenswürdiges E-Government – Anforderungen und Lösungen zur beweiswerterhaltenden Langzeitspeicherung. 23. Archivwissenschaftliches Kolloquium. Marburg 2018</td></tr><tr><td>[Ku16]</td><td>T. Kusber, S. Schwalm: Elektronische Langzeitspeicherung als SOA-Dienst – Kernelement eines vertrauenswürdigen Informationsmanagements. INFORMATIK 2016 S. 869-882</td></tr><tr><td>[KuKo19]</td><td>U. Korte, T. Kusber, S. Schwalm: Aktuelle Standards und Normen in Records Management und beweissicherer Langzeitspeicherung. in: 23. Tagung des Arbeitskreises „Archivierung von Unterlagen aus digitalen Systemen. Prag 2019</td></tr><tr><td>[Merk]</td><td>R. Merkle: Protocols for Public Key Cryptosystems, Proceedings of the 1980 IEEE Symposium on Security and Privacy (Oakland, CA, USA), SS. 122-134, 1980</td></tr><tr><td>[MiniKGovG]</td><td>Bundesministerium des Innern, Minikommentar zum Gesetz zur Förderung der elektronischen Verwaltung sowie zur Änderung weiterer Vorschriften, Berlin 2013</td></tr><tr><td>[OASIS VR]</td><td>Hühnlein, D., OASIS DSS v1.0 Profile for Comprehensive Multi-Signature Verification Reports Version 1.0, Committee Specification 01, 12 November 2010, http://docs.oasis-open.org/dss-x/profiles/verificationreport/oasis-dssx-1.0-profiles-vr-cs01.pdf</td></tr><tr><td>[RFC4998]</td><td>IETF, T. Gondrom, R. Brandner, U. Pordesch, Evidence Record Syntax, 2007</td></tr><tr><td>[RFC6283]</td><td>IETF, A. J. Blazic, S. Saljic, T. Gondrom, Extensible Markup Language Evidence Record Syntax (XMLERS), 2011</td></tr><tr><td>[Ro07]</td><td>A. Rossnagel: Langfristige Aufbewahrung elektronischer Dokumente, Anforderungen und Trends, Baden-Baden, 2007</td></tr><tr><td>[Sc17]</td><td>S. Schwalm: A service for the preservation of evidence and data – a key for a trustworthy &amp; sustainable electronic business. Open Identity Summit 2017. Lecture Notes in Informatics (LNI). Proceedings. Bonn 2017 S. 131-144</td></tr><tr><td>[SigG]</td><td>Gesetz über die Rahmenbedingungen für elektronische Signaturen und zur Änderung weiterer Vorschriften (SigG), vom 16.5.2001, BGBl. 2001, Teil I Nr. 22, S. 876 ff., geändert durch Art 1 G v. 4.1.2005 I 2, zuletzt durch Art. 4 G v. 17.07.2009</td></tr><tr><td>[SigV]</td><td>Verordnung zur elektronischen Signatur (Signaturverordnung – SigV), vom 16.11.2001, BGBl. 2001, Teil I Nr. 59, S. 3075 ff., geändert durch Art 2 G v. 4.1.2005 I 2, zuletzt durch Art. 1 ÄndVO v. 15.11.2010</td></tr><tr><td>[SOG-IS]</td><td>SOG-IS Crypto Working Group: SOG-IS Crypto Evaluation Scheme – Agreed Cryptographic Mechanisms, https://www.sogis.org/uk/supporting_doc_en.html</td></tr><tr><td>[TR-eCARD]</td><td>BSI TR 03112-1: eCard-API-Framework - Part 1- Overview and general definitions,</td></tr><tr><td>[TR-ESOR]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente, Hauptdokument, V1.2.1 und höher, https://www.bsi.bund.de/tr-esor</td></tr><tr><td>[TR-ESOR-APP]</td><td>BSI TR 03125: Profilierungen im Rahmen der BSI Technischen Richtlinie 03125: Beweiswerterhaltung kryptographisch signierter Dokumente, Anlage TR-ESOR-Profile-APP: Appendix für TR-ESOR V1.2.1 und TR-ESOR V1.2.2 – Profilierung einiger Assessment-Kriterien auf Basis von ETSI TS 119 511, V1.2.1 und V1.2.2</td></tr><tr><td>[TR-ESOR-C.1]</td><td>BSI TR 03125: Preservation of Evidence of Cryptographically Signed Documents: Annex TR-ESOR-C.1: Conformity Test Specification (Level 1 - Functional Conformity), V1.2.1</td></tr></table>

<!-- page: 40 -->

<table><tr><td>[TR-ESOR-C.1]</td><td>BSI TR 03125: Preservation of Evidence of Cryptographically Signed Documents: Annex TR-ESOR-C.1: Conformity Test Specification (Level 1 - Functional Conformity), V1.2.2</td></tr><tr><td>[TR-ESOR-E]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente: Anlage TR-ESOR-E Konkretisierung der Schnittstelle auf Basis des eCard-API-Frameworks, v 1.2.1 und höher</td></tr><tr><td>[TR-ESOR-ERS]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente: Anlage TR-ESOR-ERS Evidence Record gemäß RFC4998 und RFC6283, v1.2.1 und höher</td></tr><tr><td>[TR-ESOR-E-TRANS]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente, Appendix zu Anlage TR-ESOR-E; Konkretisierung der Schnittstellen auf Basis des eCard-API-Frameworks – Grobkonzept ETSI TS119512 TR-ESOR Transformator, v1.2.1 und v1.2.2,</td></tr><tr><td>[TR-ESOR-F]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente: Anlage TR-ESOR-F Formate und Protokolle, v1.2.1 und höher</td></tr><tr><td>[TR-ESOR-M.1</td><td>[BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente: Anlage TR-ESOR-M.1 ArchiSafe-Modul, v1.2.1 und höher</td></tr><tr><td>[TR-ESOR-M.2]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente: Anlage TR-ESOR-M.2 Krypto-Modul, v1.2.1 und höher</td></tr><tr><td>[TR-ESOR-M.3]</td><td>BSI TR 03125: Beweiswerterhaltung kryptographisch signierter Dokumente: Anlage TR-ESOR-M.3 ArchiSig-Modul, v1.2.1 und höher</td></tr><tr><td>[TR-ESOR-VR]</td><td>BSI TR 03125: Preservation of Evidence of Cryptographically Signed Documents: Annex TR-ESOR-VR: Verification Reports for Selected Data Structures, v1.2.1 und höher</td></tr><tr><td>[XFDU]</td><td>ISO 13527:2010, Space data and information transfer systems – XML formatted data unit (XFDU) structure and construction rules, 2010</td></tr><tr><td>[VDG]</td><td>Vertrauensdienstegesetz vom 18. Juli 2017 (BGBl. I S. 2745), das durch Artikel 2 des Gesetzes vom 18. Juli 2017 (BGBl. I S. 2745) geändert worden ist</td></tr><tr><td>[VDV]</td><td>Verordnung zu Vertrauensdiensten (Vertrauensdiensteverordnung - VDV) vom 15. Februar 2019. (BGBl. I S. 114-115)</td></tr><tr><td>[We18]</td><td>M. Weber, T Vogt, W. Krogel, S. Schwalm c/o DIN NID 15 WG 2: Records Management nach ISO 15489. Einführung und Anleitung. Berlin 2018</td></tr></table>
