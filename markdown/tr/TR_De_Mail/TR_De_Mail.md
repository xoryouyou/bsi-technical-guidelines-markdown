---
source: "tr/TR_De_Mail.pdf"
doc: "TR_De_Mail"
pages: 20
sha256: "936b099c0298c0e791b15e1b47e4ba77d95c290e46c442ab2464c00dc18bee04"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 1
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Inhaltsverzeichnis](#inhaltsverzeichnis)
- [Abbildungsverzeichnis](#abbildungsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [3.1 Postfach- und Versanddienst (PVD)](#3-1-postfach-und-versanddienst-pvd)
- [3.2 Dokumentenablage (DA)](#3-2-dokumentenablage-da)
- [3.3 Identitätsbestätigungsdienst (ID)](#3-3-identit-tsbest-tigungsdienst-id)
- [3.4 Accountmanagement](#3-4-accountmanagement)
- [3.5 IT-Basisinfrastruktur](#3-5-it-basisinfrastruktur)
- [6.1 Funktionsprüfung der De-Mail-Dienste](#6-1-funktionspr-fung-der-de-mail-dienste)
- [6.2 Interoperabilitätsprüfung der De-Mail-Dienste](#6-2-interoperabilit-tspr-fung-der-de-mail-dienste)
- [7.1 Clientseitige Sicherheit](#7-1-clientseitige-sicherheit)
- [7.2 Unterstützung von Standard-Software](#7-2-unterst-tzung-von-standard-software)

<!-- page: 0 -->

# BSI – Technische Richtlinie

Bezeichnung: De-Mail

Anwendungsbereich: De-Mail

Kürzel: BSI TR 01201

Version: 1.8

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 22899 9582-0

E-Mail: de-mail@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2024

<!-- page: 2 -->

## Inhaltsverzeichnis

1 Einleitung......5

2 Aufbau der Technischen Richtlinie De-Mail......6

3 De-Mail-Dienste....7

3.1 Postfach- und Versanddienst (PVD)......7

3.2 Dokumentenablage (DA)......7

3.3 Identitätsbestätigungsdienst (ID)......7

3.4 Accountmanagement....7

3.5 IT-Basisinfrastruktur....7

4 Interoperabilität der De-Mail-Dienste......8

5 Informationssicherheit......9

6 Prüfung der De-Mail-Dienste....10

6.1 Funktionsprüfung der De-Mail-Dienste....10

6.2 Interoperabilitätsprüfung der De-Mail-Dienste....10

7 Rahmenbedingungen....11

7.1 Clientseitige Sicherheit....11

7.2 Unterstützung von Standard-Software....11

7.3 Graphische Benutzeroberflächen....12

7.4 Speicheranforderungen....12

7.5 Allgemeine Verfügbarkeit der Anwendung und Daten....12

8 Abkürzungsverzeichnis....13

9 Übersicht TR-Dokumente....15

10 Literaturverzeichnis....17

## Abbildungsverzeichnis

Abbildung 1: Dokumentenstruktur Technische Richtlinie De-Mail (TR DM) (vgl. Zuordnung der Bezeichnungen und der Modulnummern in Abschnitt 9)....6

## Tabellenverzeichnis

Tabelle 1: Übersicht der Speicheranforderungen....12

Tabelle 2: Abkürzungen....14

Tabelle 3: Übersicht TR-Dokumente....16

Tabelle 4: Literaturverzeichnis....20

<!-- page: 4 -->

# 1 Einleitung

Die Technische Richtlinie (TR) des Bundesamtes für Sicherheit in der Informationstechnik (BSI) mit dem Titel „Technische Richtlinie De-Mail“ stellt das Rahmenwerk der Testierung dar und beschreibt die Anforderungen an die Funktionalität, Interoperabilität und Sicherheit, die die De-Mail-Dienste erfüllen müssen, sowie zur Prüfung dieser Eigenschaften.

Die TR ist modular aufgebaut entsprechend der in De-Mail enthaltenen Dienste und das vorliegende Dokument referenziert auf dienstspezifische Module.

<!-- page: 5 -->

# 2 Aufbau der Technischen Richtlinie De-Mail

Die TR De-Mail des BSI umfasst die Anforderungen an die Funktionalität, Interoperabilität und Sicherheit, die die De-Mail-Diensteanbieter (DMDA) erfüllen müssen, sowie die Anforderungen zur Prüfung dieser Eigenschaften.

![Figure](images/image_000000_cfc288d62ef0b8cd.png)

Die TR De-Mail hat einen modularen Aufbau entsprechend der De-Mail-Dienste, die angeboten werden. Zu jedem De-Mail-Dienst gibt es ein Modul mit der Beschreibung der Anforderungen an die Funktionalität, Interoperabilität (soweit gegeben) und Sicherheit des De-Mail-Dienstes. Die Spezifikationen zur Interoperabilität beschränken sich auf die Kommunikation zwischen den DMDA und die Metadaten der Nachrichten. Bei der Implementierung der Dienste können Mehrwertdienste in den Ablauf der Verarbeitung integriert werden, insofern die Sicherheit und die Funktion nicht beeinträchtigt werden.

Weiterhin enthält jedes Modul Prüffälle (bis auf das Modul Informationssicherheit) zur Funktionalität, sowie teilweise zur Interoperabilität. Für die De-Mail-Dienste, die eine Kommunikation zwischen verschiedenen De-Mail-Diensten umfassen, sind zu verwendende Datenstrukturen und Übertragungsprotokolle definiert.

<!-- page: 6 -->

# 3 De-Mail-Dienste

## 3.1 Postfach- und Versanddienst (PVD)

Der PVD stellt Funktionen für das Erstellen, Versenden, Empfangen und Abrufen von Nachrichten zur Verfügung und wird im Modul [TR DM PVD M] beschrieben.

## 3.2 Dokumentenablage (DA)

Die DA stellt Funktionen für Upload, Download sowie zur Verwaltung und Suche von Dokumenten und Dateien zur Verfügung und wird im Modul [TR DM DA M] beschrieben.

Der Dienst ist optional und muss nicht angeboten werden.

## 3.3 Identitätsbestätigungsdienst (ID)

Der ID stellt Funktionen von der Erstellung eines Ident-Auftrages durch einen Nutzer bis zum Versenden einer Ident-Bestätigung an einen Service Provider über den Postfach- und Versanddienst von De-Mail zur Verfügung. Der Dienst wird im Modul [TR DM ID M] beschrieben.

Der Dienst ist optional und muss nicht angeboten werden.

## 3.4 Accountmanagement

Der zuverlässige Nachweis der Identität ist in der De-Mail-Konzeption unmittelbar mit dem Nutzerkonto verbunden. Das De-Mail-Konto ermöglicht den Zugang zu den De-Mail-Diensten. Sämtliches Handeln eines Nutzers in De-Mail ist unmittelbar mit dem De-Mail-Konto verbunden und lässt sich immer auf ihn zurück führen.

Das Konto Management (ACM) definiert, unter welchen Bedingungen das De-Mail-Konto eines Nutzers vom DMDA neu angelegt, freigeschaltet, gesperrt oder gelöscht werden darf. Weiterhin definiert das Konto Management, unter welchen Rahmenbedingungen ein Nutzer seine im De-Mail-Konto hinterlegten Identitätsdaten ergänzen oder ändern darf. Der Dienst wird im Modul [TR DM ACM M] beschrieben.

## 3.5 IT-Basisinfrastruktur

ÖVD, persönliches Adressbuch sowie IT-Basis-Dienste (Log-Informationen, Nutzung authentischer Zeitquellen und DNS) werden durch die sogenannte IT-Basisinfrastruktur den De-Mail-Diensten zur Verfügung gestellt. Der Dienst wird im Modul [TR DM IT-BInfra M] beschrieben.

<!-- page: 7 -->

# 4 Interoperabilität der De-Mail-Dienste

Die Spezifikation der notwendigen Datenstrukturen, Datenformate und Transportprotokolle erfolgt für die Dienste PVD [TR DM PVD M], ID [TR DM ID M] und IT-Basisinfrastruktur [TR DM IT-BInfra M].

<!-- page: 8 -->

# 5 Informationssicherheit

Ziel des Moduls „Informationssicherheit“ der TR De-Mail [TR DM IS M] ist es, die Basis für eine adäquate Absicherung der Einsatzumgebungen zu schaffen.

<!-- page: 9 -->

# 6 Prüfung der De-Mail-Dienste

## 6.1 Funktionsprüfung der De-Mail-Dienste

Nachfolgend sind Prüffälle spezifiziert, mit denen die Funktionalität von De-Mail geprüft werden kann.

Die Spezifikation der notwendigen Prüffälle erfolgt in den Modulen

• Post- und Versanddienst [TR DM PVD FU-PS],

• Identifizierungsdienst [TR DM ID FU-PS],

• IT-Basisinfrastruktur [TR DM IT-BInfra FU-PS],

• Accountmanagement [TR DM ACM FU-PS],

• Dokumentenablage [TR DM DA FU-PS].

## 6.2 Interoperabilitätsprüfung der De-Mail-Dienste

Die Spezifikation der notwendigen Prüffälle erfolgt in den Modulen

• Post- und Versanddienst [TR DM PVD IO-PS],

• Identifizierungsdienst [TR DM ID IO-PS],

• IT-Basisinfrastruktur [TR DM IT-BInfra IO-PS].

<!-- page: 10 -->

# 7 Rahmenbedingungen

In diesem Kapitel sind die Rahmenbedingungen beschrieben, die für alle Funktionen aller De-Mail-Dienste gelten.

## 7.1 Clientseitige Sicherheit

Im Allgemeinen kann De-Mail nur wenig Einfluss auf die Nutzerumgebung nehmen, da diese nicht im unmittelbaren Einflussbereich von De-Mail liegt. Der DMDA hat jedoch die Aufgabe, den Nutzer durch die folgenden beiden Bereichen zu unterstützen:

- Sensibilisierung und Beratung: Der Nutzer ist über bestehende Cybersicherheitsrisiken zur infomieren und wie diese vermieden werden können. Es sind sowohl technische als auch organisatorische Maßnahmen zu nennen und Hilfestellungen zur Umsetzung anzubieten.

- Technische Produktlösungen: Der DMDA hat für seine Nutzer entsprechende technische Komponenten zu empfehlen. Hierzu wären mindestens folgende Komponenten für eine sichere Client-Lösungen zu betrachten:

- Virenscanner-Produkte,

- Personal-Firewall-Produkte,

- Signaturerstellungs- bzw. -verifikationslösungen,

- Ver-/Entschlüsselungslösungen,

- Hardware-Token,

- Chipkartenlesegeräte.

Die Nutzung der De-Mail-Dienste sollten derart gestaltet sein, dass

- eine Manipulation,

- eine Nutzung durch unberechtigte Personen oder Anwendungen,

- ein Einsehen, Löschen oder Manipulation der Daten durch unberechtigte Personen oder

• das Ausführen von Schadcode über die Anwendung,

auch vom Client des Nutzers aus, möglichst nicht erfolgen oder durch den Nutzer selbst verhindert und bemerkt werden kann.

## 7.2 Unterstützung von Standard-Software

Der Zugriff auf die De-Mail soll für den Nutzer mit Standardsoftware möglich sein. Als Anwendungen bieten sich Web-Browser und E-Mail-Clients für den Postfach- und Versanddienst an. Eine Anbindung mittels einer Standardsoftware muss durch den DMDA unterstützt werden. Die Umsetzung einer Webanwendung muss erfolgen.

<!-- page: 11 -->

# 7.3 Graphische Benutzeroberflächen

Die graphische Oberfläche von De-Mail-Webanwendungen ist so zu gestalten, dass sie sich durch eine einfache Bedienung auszeichnen und die Darstellung der Daten und Funktionen übersichtlich ist. Die Basisfunktionalität muss innerhalb der Darstellung der Anwendung deutlich erkennbar sein.

Die Gestaltung der Web-Oberflächen von De-Mail sollte entsprechend den Gesetzgebungen zur Barrierefreiheit (Verordnung zur Schaffung barrierefreier Informationstechnik nach dem Behindertengleichstellungsgesetz (BITV)) vorgenommen werden.

# 7.4 Speicheranforderungen

Der DMDA hat jedem Nutzer für alle Dienste zusammen einen minimalen Speicherplatz zu gewährleisten. Welche Funktionalität trotz erschöpften Speicherplatzes unterstützt werden muss, ist in [TR DM PVD M] und [TR DM DA M] beschrieben.

<table><tr><td>Konto</td><td>Minimaler Speicherplatz</td></tr><tr><td>Natürliche Personen</td><td>100 MB</td></tr><tr><td>Institutionen</td><td>100 MB</td></tr></table>

Tabelle 1: Übersicht der Speicheranforderungen

# 7.5 Allgemeine Verfügbarkeit der Anwendung und Daten

Es ist ein Regelbetrieb von 7x24 Stunden mit hoher Verfügbarkeit vorzusehen. Die Verfügbarkeit aller Dienste darf den im Rahmen-Sicherheitskonzept (vgl. [TR DM IS M]) festgelegten Wert nicht unterschreiten.

<!-- page: 12 -->

# 8 Abkürzungsverzeichnis

Es wird an dieser Stelle ein zentrales Abkürzungsverzeichnis geführt.

<table><tr><td>Abkürzung</td><td>Beschreibung</td></tr><tr><td>ACM</td><td>Accountmanagement</td></tr><tr><td>ALG</td><td>Application Level Gateway</td></tr><tr><td>BSI</td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr><tr><td>CSP</td><td>Crypto Service Provider</td></tr><tr><td>DA</td><td>Dokumentenablage</td></tr><tr><td>DBMS</td><td>Datenbankmanagementsystem</td></tr><tr><td>DM</td><td>De-Mail</td></tr><tr><td>DMDA</td><td>De-Mail-Diensteanbieter</td></tr><tr><td>DMZ</td><td>Demilitarisierte Zone</td></tr><tr><td>DN</td><td>Distinguished Name</td></tr><tr><td>DNS</td><td>Domain Name Service</td></tr><tr><td>Ende-zu-Ende</td><td>Ende-zu-Ende</td></tr><tr><td>HTTPS</td><td>Hypertext Transfer Protocol Secure</td></tr><tr><td>ID</td><td>Identitätsbestätigungsdienst</td></tr><tr><td>IT</td><td>Informationstechnik</td></tr><tr><td>LDAP</td><td>Lightweight Directory Access Protocol</td></tr><tr><td>MESZ</td><td>Mitteleuropäische Sommerzeit</td></tr><tr><td>MEZ</td><td>Mitteleuropäische Zeit</td></tr><tr><td>nPA</td><td>neuer Personalausweis</td></tr><tr><td>NTP</td><td>Network Time Protocol</td></tr><tr><td>OCSP</td><td>Online Certificate Status Protocol</td></tr><tr><td>ÖVD</td><td>Öffentlicher Verzeichnisdienst des DMDA</td></tr><tr><td>PDF</td><td>Portable Document Format</td></tr><tr><td>PVD</td><td>Postfach- und Versanddienst</td></tr></table>

<!-- page: 13 -->

<table><tr><td>Abkürzung</td><td>Beschreibung</td></tr><tr><td>RZ</td><td>Rechenzentrum</td></tr><tr><td>SAK</td><td>(qualifizierte) Signaturanwendungskomponente</td></tr><tr><td>SMTP</td><td>Simple Mail Transfer Protocol</td></tr><tr><td>SP</td><td>Service Provider</td></tr><tr><td>SSEE</td><td>Sichere Signaturerstellungseinheit</td></tr><tr><td>SSL</td><td>Secure Socket Layer</td></tr><tr><td>TLS</td><td>Transport Layer Security</td></tr><tr><td>TR</td><td>Technische Richtlinie</td></tr><tr><td>URI</td><td>Universal Resource Identifier</td></tr><tr><td>UTC</td><td>Coordinated Universal Time</td></tr><tr><td>W3C</td><td>World Wide Web Consortium</td></tr><tr><td>XML</td><td>eXtensible Markup Language</td></tr></table>

Tabelle 2: Abkürzungen

<!-- page: 14 -->

9 Übersicht TR-Dokumente

<table><tr><td>Nummer</td><td>Bezeichnung</td><td>Titel</td></tr><tr><td>BSI-TR 01201 Teil 1</td><td>TR DM IT-BInfra M</td><td>Technische Richtlinie IT-Basisinfrastruktur Modul</td></tr><tr><td>BSI-TR 01201 Teil 1.1</td><td>TR DM IT-BInfra FU</td><td>Technische Richtlinie IT-Basisinfrastruktur Funktionalitätsspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 1.2</td><td>TR DM IT-BInfra FU-PS</td><td>Technische Richtlinie IT-Basisinfrastruktur Funktionalitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 1.3</td><td>TR DM IT-BInfra Si</td><td>Technische Richtlinie IT-Basisinfrastruktur IT-Sicherheit</td></tr><tr><td>BSI-TR 01201 Teil 1.4</td><td>TR DM IT-BInfra IO</td><td>Technische Richtlinie IT-Basisinfrastruktur Interoperabilitätsspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 1.5</td><td>TR DM IT-BInfra IO-PS</td><td>Technische Richtlinie IT-Basisinfrastruktur Interoperabilitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 2</td><td>TR DM ACM M</td><td>Technische Richtlinie Accountmanagement Modul</td></tr><tr><td>BSI-TR 01201 Teil 2.1</td><td>TR DM ACM FU</td><td>Technische Richtlinie Accountmanagement Funktionalitätsspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 2.2</td><td>TR DM ACM FU-PS</td><td>Technische Richtlinie Accountmanagement Funktionalitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 2.3</td><td>TR DM ACM Si</td><td>Technische Richtlinie Accountmanagement IT-Sicherheit</td></tr><tr><td>BSI-TR 01201 Teil 3</td><td>TR DM PVD M</td><td>Technische Richtlinie Postfach- und Versanddienst Modul</td></tr><tr><td>BSI-TR 01201 Teil 3.1</td><td>TR DM PVD FU</td><td>Technische Richtlinie Postfach- und Versanddienst Funktionalitätspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 3.2</td><td>TR DM PVD FU-PS</td><td>Technische Richtlinie Postfach- und Versanddienst Funktionalitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 3.3</td><td>TR DM PVD Si</td><td>Technische Richtlinie Postfach- und Versanddienst IT-Sicherheit</td></tr><tr><td>BSI-TR 01201 Teil 3.4</td><td>TR DM PVD IO</td><td>Technische Richtlinie Postfach- und Versanddienst Interoperabilitätsspezifikation</td></tr></table>

<!-- page: 15 -->

<table><tr><td>Nummer</td><td>Bezeichnung</td><td>Titel</td></tr><tr><td>BSI-TR 01201 Teil 3.5</td><td>TR DM PVD IO-PS</td><td>Technische Richtlinie Postfach- und VersanddienstInteroperabilitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 4</td><td>TR DM ID M</td><td>Technische RichtlinieIdentitätsbestätigungsdienst Modul</td></tr><tr><td>BSI-TR 01201 Teil 4.1</td><td>TR DM ID FU</td><td>Technische RichtlinieIdentitätsbestätigungsdienstFunktionalitätsspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 4.2</td><td>TR DM ID FU-PS</td><td>Technische RichtlinieIdentitätsbestätigungsdienstFunktionalitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 4.3</td><td>TR DM ID Si</td><td>Technische RichtlinieIdentitätsbestätigungsdienst IT-Sicherheit</td></tr><tr><td>BSI-TR 01201 Teil 4.4</td><td>TR DM ID IO</td><td>Technische RichtlinieIdentitätsbestätigungsdienstInteroperabilitätsspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 4.5</td><td>TR DM ID IO-PS</td><td>Technische RichtlinieIdentitätsbestätigungsdienstInteroperabilitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 5</td><td>TR DM DA M</td><td>Technische Richtlinie DokumentenablageModul</td></tr><tr><td>BSI-TR 01201 Teil 5.1</td><td>TR DM DA FU</td><td>Technische Richtlinie DokumentenablageFunktionalitätsspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 5.2</td><td>TR DM DA FU-PS</td><td>Technische Richtlinie DokumentenablageFunktionalitätsprüfspezifikation</td></tr><tr><td>BSI-TR 01201 Teil 5.3</td><td>TR DM DA Si</td><td>Technische Richtlinie Dokumentenablage IT-Sicherheit</td></tr><tr><td>BSI-TR 01201 Teil 6</td><td>TR DM IS M</td><td>Technische Richtlinie Informationssicherheit</td></tr><tr><td>BSI-TR 01201 Teil 6.1</td><td>TR DM IS GS</td><td>Technische Richtlinie Informationssicherheit nach ISO27001 auf der Basis von IT-Grundschutz</td></tr><tr><td>BSI-TR 01201 Teil 6.2</td><td>TR DM IS 27001</td><td>Technische Richtlinie Informationssicherheit auf Basis von ISO/IEC 27001</td></tr></table>

Tabelle 3: Übersicht TR-Dokumente

<!-- page: 16 -->

# 10 Literaturverzeichnis

Es wird an dieser Stelle ein zentrales Literaturverzeichnis geführt.

<table><tr><td>Bezeichnung</td><td>Titel</td></tr><tr><td>[BSI 100-1]</td><td>BSI-Standard 100-1: Managementsysteme für Informationssicherheit (ISMS)</td></tr><tr><td>[BSI 100-2]</td><td>BSI-Standard 100-2: IT-Grundschutz-Vorgehensweise</td></tr><tr><td>[BSI 100-3]</td><td>BSI-Standard 100-3: Risikoanalyse auf der Basis von IT Grundschutz</td></tr><tr><td>[DSKritKat]</td><td>BfDI, Kriterienkatalog für den Datenschutznachweis, https://www.bfdi.bund.de/DE/Datenschutz/Themen/Brief_Paket/DeMailInfosAnbieterArtikel/KriterienkatalogNachweis.html</td></tr><tr><td>[ETSI TS 102 231]</td><td>Electronic Signatures and Infrastructures (ESI) – Provision of harmonized Trust-service status information (Ref: RTS/ESI-000083)</td></tr><tr><td>[ICAO-MRTD]</td><td>ICAO – Doc 9303 Machine readable Travel Documents- Appendix 2 to Section IV 1 to Section III, Appendix 3 to Section III</td></tr><tr><td>[IS-Rev]</td><td>BSI, Informationssicherheitsrevision – Ein Leitfaden für die IS-Revision auf Basis von IT-Grundschutz,https://www.bsi.bund.de/DE/Themen/Oeffentliche-Verwaltung/Sicherheit spruefungen/ISRevision/Leitfaden/leitfaden.html</td></tr><tr><td>[IT-GS-Kompendium]</td><td>BSI, IT-Grundschutz Katalog-Kompendium,https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/IT-Grundschutz/IT-Grundschutz-Kompendium/it-grundschutz-kompendium_node.html</td></tr><tr><td>[PenTest]</td><td>BSI, Durchführungskonzept für Penetrationstests, Studie, November 2003,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/Studien/Penetrationstest/penetrationstest.html</td></tr><tr><td>[Prog_Personen]</td><td>BSI, Programm zur Kompetenzfeststellung und Zertifizierung von Personen,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Zertifizierung/Prog-Personen.html</td></tr><tr><td>[Prog_Stellen]</td><td>BSI, Programm zur Anerkennung von Prüfstellen und Zertifizierung von IT-Sicherheitsdienstleistern,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Zertifizierung/Prog-Stellen.html</td></tr></table>

<!-- page: 17 -->

<table><tr><td>Bezeichnung</td><td>Titel</td></tr><tr><td>[RFC 1034]</td><td>P. Mockapetris RFC 1034: DOMAIN NAMES - CONCEPTS AND FACILITIES</td></tr><tr><td>[RFC 1035]</td><td>P. Mockapetris RFC 1035: DOMAIN NAMES - IMPLEMENTATION AND SPECIFICATION</td></tr><tr><td>[RFC 2119]</td><td>S. Bradner, Key words for use in RFCs to Indicate Requirement Levels, 1997</td></tr><tr><td>[RFC 2487]</td><td>SMTP Service Extension for Secure SMTP over TLS</td></tr><tr><td>[RFC 2782]</td><td>A. Gulbrandsen, P. Vixie, L. Esibov RFC 2782: A DNS RR for specifying the location of services (DNS SRV)</td></tr><tr><td>[RFC 2822]</td><td>RFC 2822 Internet Message Format</td></tr><tr><td>[RFC 3401]</td><td>M. Mealling RFC 3401: Dynamic Delegation Discovery System (DDDS) Part One: The Comprehensive DDDS</td></tr><tr><td>[RFC 3402]</td><td>M. Mealling RCF 3402: Dynamic Delegation Discovery System (DDDS) Part Two: The Algorithm</td></tr><tr><td>[RFC 3403]</td><td>M. Mealling RFC 3403: Dynamic Delegation Discovery System (DDDS) Part Three: The Domain Name System (DNS) Database</td></tr><tr><td>[RFC 3404]</td><td>M. Mealling RFC 3404: Dynamic Delegation Discovery System (DDDS) Part Four: The Uniform Resource Identifiers (URI) Resolution Application</td></tr><tr><td>[RFC 3405]</td><td>M. Mealling RFC 3405: Dynamic Delegation Discovery System (DDDS) Part Five: URI.ARPA Assignment Procedures</td></tr><tr><td>[RFC 3851]</td><td>Secure/Multipurpose Internet Mail Extensions (S/MIME) Version 3.1, RFC 3851</td></tr><tr><td>[RFC 3958]</td><td>L. Daigle, A. Newton RFC 3958: Domain-Based Application Service Location Using SRV RRs and the Dynamic Delegation Discovery Service (DDDS)</td></tr><tr><td>[RFC 4033]</td><td>DNSSEC Intro RFC (http://tools.ietf.org/html/rfc4033)</td></tr><tr><td>[RFC 4056]</td><td>RFC 4056 „Use of the RSASSA-PSS Signature Algorithm in Cryptographic Message Syntax (CMS)“</td></tr><tr><td>[RFC 4398]</td><td>RFC 4398 „Storing Certificates in the Domain Name System (DNS)“</td></tr></table>

<!-- page: 18 -->

<table><tr><td>Bezeichnung</td><td>Titel</td></tr><tr><td>[RFC 5280]</td><td>Internet X.509 Public Key Infrastructure Certificate and CRL Profile, RFC 5280</td></tr><tr><td>[RFC 5754]</td><td>RFC 5754 „Using SHA2 Algorithms with Cryptographic Message Syntax“</td></tr><tr><td>[RFC 6376]</td><td>RFC 6376 „DomainKeys Identified Mail (DKIM) Signatures“</td></tr><tr><td>[RFC 8551]</td><td>Secure/Multipurpose Internet Mail Extensions (S/MIME) Version 4.0, RFC 8551</td></tr><tr><td>[SAML-CORE20]</td><td>Assertions and Protocols for the OASIS Security Assertion Markup Language (SAML) V2.0, OASIS Standard, 15 March 2005</td></tr><tr><td>[TR 02102]</td><td>BSI TR-02102 Kryptographische Verfahren: Empfehlungen und Schlüssellängen, https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/Technische-Richtlinien/TR-nach-Thema-sortiert/tr02102/tr02102_node.html</td></tr><tr><td>[TR 03116-4]</td><td>Technische Richtlinie BSI TR-03116 Kryptographische Vorgaben für Projekte der Bundesregierung – Teil 4: Kommunikationsverfahren in Anwendungen, https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/Technische-Richtlinien/TR-nach-Thema-sortiert/tr03116/TR-03116_node.html</td></tr><tr><td>[VB_Akkr_De-Mail]</td><td>BSI, Verfahrensbeschreibung zur Akkreditierung von De-Mail-Dienstanbietern,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/De_Mail/Verfahrensbeschreibung-zur-Akkreditierung-De-Mail-Dienstanbieter.html</td></tr><tr><td>[VB_Personen]</td><td>BSI, Verfahrensbeschreibung zur Kompetenzfeststellung und Zertifizierung von Personen,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Zertifizierung/VB-Personen.html</td></tr><tr><td>[VB_Produkte]</td><td>BSI, Verfahrensbeschreibung zur Zertifizierung von Produkten,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Zertifizierung/VB-Produkte.html</td></tr><tr><td>[VB_Stellen]</td><td>BSI, Verfahrensbeschreibung zur Anerkennung von Prüstellen und Zertifizierung von IT-Sicherheitsdienstleistern,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Zertifizierung/VB-Stellen.html</td></tr></table>

<!-- page: 19 -->

<table><tr><td>Bezeichnung</td><td>Titel</td></tr><tr><td>[WebAppSec]</td><td>BSI, Sicherheit von Webanwendungen, Maßnahmenkatalog und Best Practices,https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/Studien/WebSec/WebSec.html</td></tr><tr><td>[XAdES]</td><td>ETSI TS 101 903 XAdES</td></tr><tr><td>[XML Signatur]</td><td>XML-Signature Syntax and Processing, W3C, 2002,http://www.w3.org/TR/2002/REC-xmldsig-core-20020212/ sowie RFC3275</td></tr><tr><td>[Zert ISO 27001]</td><td>Zertifizierung nach ISO 27001 auf der Basis von IT-Grundschutz –Prüfschema für ISO 27001-Audits</td></tr><tr><td>[27001]</td><td>DIN ISO/IEC 27001:2015-03, Informationstechnik - IT-Sicherheitsverfahren - Informationssicherheits-Managementsysteme – Anforderungen, März 2015, DIN</td></tr><tr><td>[27002]</td><td>Entwurf DIN ISO/IEC 27002:2014-02, Informationstechnik - IT-Sicherheitsverfahren - Leitfaden für das Informationssicherheits-Management (ISO/IEC FDIS 27002:2013), Februar 2014, DIN</td></tr></table>

Tabelle 4: Literaturverzeichnis
