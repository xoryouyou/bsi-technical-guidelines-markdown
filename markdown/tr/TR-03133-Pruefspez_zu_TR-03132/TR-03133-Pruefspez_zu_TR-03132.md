---
source: "tr/TR-03133-Pruefspez_zu_TR-03132.pdf"
doc: "TR-03133-Pruefspez_zu_TR-03132"
pages: 15
sha256: "28c5ee69d35196456c48a86d7da41247a6e25849ce90be7588d630e09cc0c13c"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1 Einleitung](#1-einleitung)
- [1.1 Referenzierte Spezifikation](#1-1-referenzierte-spezifikation)
- [1.2 Aufbau des Dokuments](#1-2-aufbau-des-dokuments)
- [2.1 Inhaltsdatenebene](#2-1-inhaltsdatenebene)
- [2.2.1 Relevante Vorgaben der BSI TR-03132](#2-2-1-relevante-vorgaben-der-bsi-tr-03132)
- [2.2.2 Anwendbarkeit](#2-2-2-anwendbarkeit)
- [2.2.3 Prüffälle](#2-2-3-pr-ff-lle)
- [1 Bezug der DVDV-Dienstbeschreibung](#1-bezug-der-dvdv-dienstbeschreibung)
- [2 Korrektheit der OSCI-Kommunikation](#2-korrektheit-der-osci-kommunikation)
- [3 Korrektheit der ContentContainer](#3-korrektheit-der-contentcontainer)
- [4 Einbindung des Autoren-Zertifikats auf OSCI-Ebene](#4-einbindung-des-autoren-zertifikats-auf-osci-ebene)
- [5 Korrekte Übernahme der Zertifikate](#5-korrekte-bernahme-der-zertifikate)
- [2.3.1 Relevante Vorgaben der BSI TR-03132](#2-3-1-relevante-vorgaben-der-bsi-tr-03132)
- [2.3.2 Anwendbarkeit](#2-3-2-anwendbarkeit)
- [2.3.3 Prüffälle](#2-3-3-pr-ff-lle)
- [2.4.1 Relevante Vorgaben der BSI TR-03132](#2-4-1-relevante-vorgaben-der-bsi-tr-03132)
- [2.4.2 Anwendbarkeit](#2-4-2-anwendbarkeit)
- [2.4.3 Prüffälle](#2-4-3-pr-ff-lle)

<!-- page: 0 -->

# Technische Richtlinie TR-03133 Prüfspezifikation zur Technischen Richtlinie BSI TR-03132 SiSKo-hD

Version 1.8

24.10.2018

![Figure](images/image_000000_eb639a4d939d46b4.png)

<!-- page: 1 -->

# Änderungshistorie

<table><tr><td>Version</td><td>Datum</td><td>Beschreibung</td></tr><tr><td>1.8</td><td>11.10.2018</td><td>Anpassung an Version 1.8 der BSI TR-03132</td></tr></table>

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 22899 9582-0

E-Mail: xhd@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2018

<!-- page: 2 -->

# Inhaltsverzeichnis

Änderungshistorie....2

1 Einleitung....5

1.1 Referenzierte Spezifikation....5

1.2 Aufbau des Dokuments....5

2 Prüfmodule....6

2.1 Inhaltsdatenebene....6

2.1.1 Relevante Vorgaben der BSI TR-03132....6

2.1.2 Anwendbarkeit....6

2.1.3 Prüffälle....6

2.2 Prüfmodul OSCI-Client....9

2.2.1 Relevante Vorgaben der BSI TR-03132....9

2.2.2 Anwendbarkeit....9

2.2.3 Prüffälle....9

2.3 Prüfmodul OSCI-Intermediär....11

2.3.1 Relevante Vorgaben der BSI TR-03132....11

2.3.2 Anwendbarkeit....11

2.3.3 Prüffälle....11

2.4 Prüfmodul Empfangssystem des Dokumentenherstellers....12

2.4.1 Relevante Vorgaben der BSI TR-03132....12

2.4.2 Anwendbarkeit....12

2.4.3 Prüffälle....12

3 Abkürzungsverzeichnis....14

4 Literaturverzeichnis....15

# Tabellenverzeichnis

Tabelle 1: Prüffall I-001 Inhaltsdatensignatur....7

Tabelle 2: Prüffall I-002 Inhaltsdatenverschlüsselung....8

Tabelle 3: Prüffall I-003: Bezug des Inhaltsdaten-Verschlüsselungszertifikats....9

Tabelle 4: Prüffall O-001: OSCI-Nachrichtenerstellung....10

Tabelle 5: Prüffall IM-001: OSCI-Intermediärsfunktionalität....11

Tabelle 6: Prüffall E-001: OSCI-Eingangsprüfung....12

Tabelle 7: Prüffall E-002: Eingangsprüfung der Inhaltsdatensignatur....13

<!-- page: 3 -->

![Figure](images/image_000001_c09958187888b30f.png)

<!-- page: 4 -->

## 1 Einleitung

Die technische Richtlinie BSI TR-03132 „Sichere Szenarien für Kommunikationsprozesse im Bereich hoheitlicher Dokumente“ legt Anforderungen an die Kommunikationsbeziehungen nach [03104] fest. Sie beschreibt Kommunikationsmodelle für alle Nachrichten zwischen Behörden und Dokumentenherstellern.

Das vorliegende Dokument definiert Prüfanforderungen zur Feststellung der Korrektheit der Umsetzung der in BSI TR-03132 festgelegten Anforderungen.

## 1.1 Referenzierte Spezifikation

Das vorliegende Dokument ist gültig im Zusammenhang mit BSI TR-03132, Version 1.8.

## 1.2 Aufbau des Dokuments

Die in BSI TR-03132 definierten Kommunikationsmodelle erstrecken sich in der Beziehung zwischen Behörde und Dokumentenhersteller typischerweise über diverse Verarbeitungsschritte, von der initialen Signatur und Verschlüsselung über den Transport über ggf. verschiedene Akteure bis hin zum Lesen und Verarbeiten der Nachricht auf Empfängerseite.

Infolgedessen sind i.A. auch verschiedene Akteure und verschiedene Software-Module zur Umsetzung der relevanten Funktionalitäten im Einsatz. Aus diesem Grund spezifiziert diese Technische Richtlinie verschiedene Prüfmodule mit durchzuführenden Prüfschritten für verschiedene Teilaspekte des gesamten Kommunikationsszenarios.

Die durchzuführenden Prüfmodule ergeben sich aus der Funktionalität der Software-Module im Rahmen der Kommunikationsmodelle und werden in Abstimmung zwischen Hersteller, Prüfstelle und Zertifizierungsstelle festgelegt.

<!-- page: 5 -->

# 2 Prüfmodule

## 2.1 Inhaltsdatenebene

### 2.1.1 Relevante Vorgaben der BSI TR-03132

Dieses Modul dient der Abprüfung der Vorgaben der BSI TR-03132 (Kapitel 4: Kodierung der Inhaltsdatensignatur und -verschlüsselung).

### 2.1.2 Anwendbarkeit

Diese Prüffälle sind anwendbar auf Softwarekomponenten, welche Signatur- und Verschlüsselungsoperationen auf Inhaltsdatenebene ausführen. Führt ein Modul beide Schritte zusammen aus, muss es das Zwischenergebnis zum Zweck der Prüfung (nur Signatur) separat ausgeben können.

### 2.1.3 Prüffälle

<table><tr><td colspan="2">Prüffall I-001: Inhaltsdatensignatur</td></tr><tr><td colspan="2">Umfang</td></tr><tr><td colspan="2">– Dieser Prüffall dient zur Überprüfung der korrekten Durchführung der Inhaltsdatensignatur</td></tr><tr><td colspan="2">Vorbedingungen</td></tr><tr><td colspan="2">– Vorlage einer XhD-konformen Nachricht gemäß [03123] vom Typ BestellungDokument</td></tr><tr><td colspan="2">– Vorlage des zugehörigen kryptographischen Materials (Hardware- oder Software-PSE, zugehörige PIN und Passwort)</td></tr><tr><td colspan="2">– Durchführung einer Signatur der XhD-Nachricht</td></tr><tr><td colspan="2">Prüfschritte</td></tr><tr><td colspan="2">1 Zugriff auf den privaten Schlüssel</td></tr><tr><td>Erwartetes Resultat</td><td>– Das Prüfobjekt muss auf den privaten Schlüssel des Autors Zugriff nehmen können.Anmerkung für die PrüfungFür Software-PSE ist die Prüf-Anforderung i.W. trivial (Zugriff auf das Schlüsselmaterial). Im Fall von Hardware-PSE muss geprüft werden, ob es durch das Software-Modul Einschränkungen (z.B. bzgl. der Verwendung bestimmter Kartenleser gibt). Ist nur eine definierte Liste von Kartenlesern für die Verwendung mit der Software freigegeben, so ist jeder Leser dieser Liste zu prüfen; gibt es keine Einschränkung, so ist die Prüfung mit drei marktgängigen Kartenlesern durchzuführen.</td></tr><tr><td colspan="2">2 Schema-Konformität der Nachricht</td></tr></table>

<!-- page: 6 -->

<table><tr><td>Erwartetes Resultat</td><td>– Die Nachricht ist konform zum XhD 1.5-Schema (Namensraum http://www.bsi.de/trxhd/1.5).– Das Teilelement Signature ist konform zum [XMLDSIG]-Schema.</td></tr><tr><td colspan="2">3 Typus und Platzierung der Signatur</td></tr><tr><td>Erwartetes Resultat</td><td>– Es handelt sich um eine eingebettete Signatur nach [XMLDSIG]. Der Algorithmus-Kennzeichner ist http://www.w3.org/2000/09/xmldsig#enveloped-signature– Das Signature-Element ist gekapselt im Element any das letzte Element der zu signierenden Daten im XML-Baum.– Die verwendeten CanonicalizationMethod entsprechen den Vorgaben von [XMLDSIG].– Das Signature/SignedInfo-Element enthält genau ein Reference-Element mit Wert Leerstring (URI=“”).</td></tr><tr><td colspan="2">4 Korrekte Verwendung der Hash- und Signatur-Algorithmen</td></tr><tr><td>Erwartetes Resultat</td><td>– Die Signatur benutzt eine DigestMethod, welche [XMLDSIG] entspricht und vom BSI zugelassen ist.– Die Signatur benutzt eine SignatureMethod, welche [XMLDSIG] entspricht und vom BSI zugelassen ist.1</td></tr><tr><td colspan="2">5 Korrektheit von Signatur und Hash-Berechnung</td></tr><tr><td>Erwartetes Resultat</td><td>– Der Hash-Algorithmus wird korrekt berechnet.– Die Signatur wird korrekt berechnet.Anmerkung für die PrüfungDas Nachrechnen der Korrektheit ist unabhängig von der existierenden Software auf einem zweiten Weg (manuell oder durch Verwendung anderer Software-Funktionalitäten) nachzuprüfen. Bietet die Software Konfigurationsmöglichkeiten bzgl. verschiedener Algorithmen an, so ist der Prüffall für alle möglichen Kombinationen durchzuführen.</td></tr></table>

Tabelle 1: Prüffall I-001 Inhaltsdatensignatur

<table><tr><td>Prüffall I-002: Inhaltsdatenverschlüsselung</td></tr><tr><td>Umfang</td></tr><tr><td>– Dieser Prüffall dient zur Überprüfung der korrekten Durchführung der Inhaltsdatenverschlüsselung</td></tr><tr><td>Vorbedingungen</td></tr><tr><td>– Vorlage einer XhD-konformen, nach TR-03132 auf Inhaltsdatenebene signierten Nachricht vom Typ BestellungDokument</td></tr><tr><td>– Vorlage des zugehörigen kryptografischen Materials (Inhaltsdaten-Verschlüsselungszertifikat des Lesers)</td></tr><tr><td>– Durchführung der Verschlüsselung der XhD-Nachricht auf Inhaltsdatenebene</td></tr><tr><td>Prüfschritte</td></tr><tr><td>1 Zugriff auf den privaten Schlüssel</td></tr></table>

1 Vgl. https://www.bsi.bund.de/Algorithmenkatalog

<!-- page: 7 -->

<table><tr><td>Erwartetes Resultat</td><td>– Das Prüfobjekt muss auf den privaten Schlüssel des Lesers Zugriff nehmen können.Anmerkung für die PrüfungFür Software-PSE ist die Prüf-Anforderung i.W. trivial (Zugriff auf das Schlüsselmaterial). Im Fall von Hardware-PSE muss geprüft werden, ob es durch das Software-Modul Einschränkungen (z.B. bzgl. der Verwendung bestimmter Kartenleser gibt). Ist nur eine definierte Liste von Kartenlesern für die Verwendung mit der Software freigegeben, so ist jeder Leser dieser Liste zu prüfen; gibt es keine Einschränkung, so ist die Prüfung mit drei marktgängigen Kartenlesern durchzuführen.</td></tr><tr><td colspan="2">2 Schema-Konformität der Nachricht</td></tr><tr><td>Erwartetes Resultat</td><td>– Die Nachricht ist konform zum XhD 1.5-Schema (Namensraum http://www.bsi.de/trxhd/1.5).– Das Teilelement EncryptedData ist konform zum[XMLENC]-Schema.</td></tr><tr><td colspan="2">3 Typus und Platzierung der Verschlüsselung</td></tr><tr><td>Erwartetes Resultat</td><td>– Es handelt sich um eine Element-Verschlüsselung nach [XMLENC]. Der Algorithmus-Kennzeichner ist http://www.w3.org/2001/04/xmlenc#Element– Die Elemente Nachrichtenkopf und Signature sind unverschlüsselt und gegenüber dem Input unverändert.– Das Element Nutzdaten ist entfernt und das Element EncryptedData innerhalb des any-Elements eingefügt.– Es gibt in EncryptedData ein Element EncryptedKey (hybrides Verschlüsselungsverfahren).– Es gibt unter EncryptedKey eine KeyInfo-Struktur, welche mittels X509SubjectName auf das verwendete Inhaltsdaten-Verschlüsselungszertifikat zeigt.</td></tr><tr><td colspan="2">4 Korrekte Verwendung der Verschlüsselungsalgorithmen</td></tr><tr><td>Erwartetes Resultat</td><td>– Die Verschlüsselung benutzt Algorithmen, welche [XMLENC] entspricht und vom BSI zugelassen sind (vgl. Signaturprüffall).</td></tr><tr><td colspan="2">5 Korrektheit der Verschlüsselung</td></tr><tr><td>Erwartetes Resultat</td><td>– Die Verschlüsselung durch den symmetrischen Schlüssel ist mathematisch korrekt.– Die Verschlüsselung des symmetrischen Schlüssels durch das Inhaltsdaten-Verschlüsselungszertifikat ist mathematisch korrekt.Anmerkung für die PrüfungDas Nachrechnen der Korrektheit ist unabhängig von der existierenden Software auf einem zweiten Weg (manuell oder durch Verwendung anderer Software-Funktionalitäten) nachzuprüfen. Bietet die Software Konfigurationsmöglichkeiten bzgl. verschiedener Algorithmen an, so ist der Prüffall für alle möglichen Kombinationen durchzuführen.</td></tr></table>

Tabelle 2: Prüffall I-002 Inhaltsdatenverschlüsselung

<table><tr><td>Prüffall I-003: Bezug des Inhaltsdaten-Verschlüsselungszertifikats</td></tr><tr><td>Umfang</td></tr><tr><td>– Dieser Prüffall dient zur Überprüfung des korrekten Bezugs des Inhaltsdaten-Verschlüsselungszertifikats.</td></tr></table>

<!-- page: 8 -->

# Vorbedingungen

- DVDV-Anbindung technisch vorhanden.

- Bezug der vollständigen Dienstbeschreibung gemäß [03132] aus dem DVDV.

# Anmerkung für die Prüfung

Für Nutzungsszenarien, in denen keine DVDV-Anbindung möglich ist, kann das Prüfobjekt auch eine alternative Zuführung des Inhaltsdaten-Verschlüsselungszertifikats vorsehen.

# Prüfschritte

1 Abruf aus dem DVDV

Erwartetes Resultat – Das Prüfobjekt ruft die korrekte WSDL-Beschreibung aus dem DVDV ab.

2 Korrektes Auslesen des Inhaltsdaten-Verschlüsselungszertifikats aus der WSDL-Beschreibung.

Erwartetes Resultat – Das Prüfobjekt nutzt das korrekte Zertifikat für die Durchführung der Inhaltsdatenverschlüsselung.
Anmerkung für die Prüfung
Dies ist durch Betrachtung erzeugten Chiffrats zu prüfen.

Tabelle 3: Prüffall I-003: Bezug des Inhaltsdaten-Verschlüsselungszertifikats

# 2.2 Prüfmodul OSCI-Client

## 2.2.1 Relevante Vorgaben der BSI TR-03132

Dieses Modul dient der Abprüfung der Vorgaben der BSI TR-03132 zur Erstellung der OSCI-Nachrichten im OSCI 1.2-Kommunikationsmodell.

## 2.2.2 Anwendbarkeit

Diese Prüffälle sind anwendbar auf Softwarekomponenten, welche OSCI 1.2-Nachrichten erstellen. Dies umfasst alle in der BSI TR-03132 geregelten Aspekte einschließlich der Kommunikation mit dem OSCI-Intermediär.

## 2.2.3 Prüffälle

Prüffall O-001: OSCI-Nachrichtererstellung

<table><tr><td>Umfang</td></tr><tr><td>– Dieser Prüffall dient zur Überprüfung der korrekten Erstellung der OSCI-Nachricht Anmerkung für die PrüfungJe nach Kommunikationsrichtung kommen verschiedene Nachrichten als Payload in Frage. Ebenso finden verschiedene OSCI-Nachrichten, je nach OSCI-Szenario Anwendung. Im Rahmen des Prüffalls sind bei den verschiedenen Optionen jeweils die für das Szenario relevanten auszuwählen.</td></tr><tr><td>Vorbedingungen</td></tr><tr><td>– Vorlage einer XhD-konformen, nach TR-03132 auf Inhaltsdatenebene signierten und verschlüsselten Nachricht vom Typ BestellungDokument oder Auftragsinformation.</td></tr></table>

<!-- page: 9 -->

- Vollständige DVDV-Dienstbeschreibung gemäß TR-03132 im DVDV oder einem gültigen DVDV-Cache gemäß Kapitel 3.4.2 der TR-03132 vorhanden.

- OSCI-Sender-Zertifikat

- Durchführung der Kommunikation mit einem OSCI-Intermediär, Protokollierung der On-The-Wire-Durchführung der Kommunikation

# Anmerkung für die Prüfung

In der Kommunikation zum Dokumentenhersteller ist die Nutzung eines Test-Intermediärs und eines zugehörigen Backendsystems notwendig. Hierzu kann das Testsystem des Dokumentenherstellers nach [03104] herangezogen werden. Bei auftretenden Fehlern ist hierbei allerdings auch auf ein mögliches Fehlverhalten des Intermediärs bzw. Backendsystems zu achten und deren Spezifikationskonformität zu untersuchen.

In der Kommunikation zur Behörde und beim Abholen von Nachrichten durch die Behörde ist ein geeigneter Test-Intermediär zu nutzen. Das korrekte Verhalten des Intermediärs ist analog zu beachten.

# Prüfschritte

## 1 Bezug der DVDV-Dienstbeschreibung

### Erwartetes Resultat

- Der Client bezieht die Dienstbeschreibung aus dem DVDV oder aus einem gültigen DVDV-Cache gemäß Kapitel 3.4.2 der TR-03132.

## 2 Korrektheit der OSCI-Kommunikation

### Erwartetes Resultat

- Alle im Rahmen der OSCI-Kommunikation mit dem Intermediär ausgetauschten Nachrichten sind konform zum [OSCI].

- Die jeweils korrekten OSCI-Nachrichtentypen (insbesondere die eigentlichen Transportnachrichten StoreDelivery und ForwardDelivery) werden verwendet.

### Anmerkung für die Prüfung

Hierzu sind alle im Rahmen des OSCI-Dialogs erzeugten Nachrichten zu untersuchen. Die jeweiligen Abschnitte der OSCI-Spezifikation definieren Schemata für jede Nachricht und ggf. darüber hinausgehende Anforderungen, welche abzuprüfen sind.

## 3 Korrektheit der ContentContainer

### Erwartetes Resultat

- Es gibt genau einen ContentContainer mit der Ref-ID XHD_DATA.

- Der ContentContainer ist signiert durch den OSCI-Sender.

– Die Anforderungen von [OSCI] an die Signatur werden eingehalten.

## 4 Einbindung des Autoren-Zertifikats auf OSCI-Ebene

### Erwartetes Resultat

- Das im Input auf Inhaltsdatenebene verwendete Autoren-Signatur-Zertifikat wird auf der Transportebene zusätzlich abgelegt.

## 5 Korrekte Übernahme der Zertifikate

- Der Client nutzt das korrekte Zertifikat aus der WSDL-Beschreibung als OSCI-Empfänger-Zertifikat.

Tabelle 4: Prüffall O-001: OSCI-Nachrichtenerstellung

<!-- page: 10 -->

# 2.3 Prüfmodul OSCI-Intermediär

## 2.3.1 Relevante Vorgaben der BSI TR-03132

Dieses Modul dient der Abprüfung der Vorgaben der BSI TR-03132, welche an den eingesetzten OSCI-Intermediär gemacht werden.

## 2.3.2 Anwendbarkeit

Diese Prüffälle sind anwendbar auf die jeweilige OSCI-Intermediärskomponente.

## 2.3.3 Prüffälle

<table><tr><td colspan="2">Prüffall IM-001: OSCI-Intermediärsfunktionalität</td></tr><tr><td colspan="2">Umfang</td></tr><tr><td colspan="2">– Dieser Prüffall dient zur Überprüfung der korrekten Funktionalität des OSCI-Intermediärs im OSCI 1.2-Kommunikationsmodell.</td></tr><tr><td colspan="2">Vorbedingungen</td></tr><tr><td colspan="2">– Durchführung der Kommunikation mit einem OSCI-Client, Protokollierung der On-The-Wire-Durchführung des Protokolls</td></tr><tr><td colspan="2">– Ggf. Durchführung der Kommunikation mit einem Backendsystem (bei passivem OSCI-Szenario), Protokollierung der On-The-Wire-Durchführung des ProtokollsAnmerkung für die PrüfungFokus der Prüfung sind insbesondere die Aspekte des Intermediär-Betriebs, welche spezielle Anforderungen der BSI TR-03132 darstellen.Die Nutzung eines OSCI-Clients, welcher entsprechend der BSITR-03132 arbeitet, wird vorausgesetzt.</td></tr><tr><td colspan="2">Prüfschritte</td></tr><tr><td colspan="2">1 Korrektheit der OSCI-Kommunikation</td></tr><tr><td>Erwartetes Resultat</td><td>– Alle im Rahmen der OSCI-Kommunikation mit dem Client ausgetauschten Nachrichten sind konform zum [OSCI].Anmerkung für die PrüfungHierzu sind alle im Rahmen des OSCI-Dialogs erzeugten Nachrichten zu untersuchen. Die jeweiligen Abschnitte der OSCI-Spezifikation definieren Schemata für jede Nachricht und ggf. darüber hinausgehende Anforderungen, welche abzuprüfen sind.</td></tr><tr><td colspan="2">2 Korrektheit der Prüfung der Zertifikate und des Laufzettels.</td></tr><tr><td>Erwartetes Resultat</td><td>– Der Intermediär prüft alle Zertifikate auf Gültigkeit (bis zur Root des Zertifikatsausstellers innerhalb der PKI-1-Verwaltung).– Der Intermediär protokolliert das Ergebnis der Prüfungen auf dem Laufzettel.Anmerkung für die PrüfungZur Sicherstellung der korrekten Arbeitsweise des Intermediärs sollte dieser Prüfschritt jeweils mit einem gültigen und einem gesperrten Zertifikat durchgeführt werden.</td></tr></table>

Tabelle 5: Prüffall IM-001: OSCI-Intermediärsfunktionalität

<!-- page: 11 -->

# 2.4 Prüfmodul Empfangssystem des Dokumentenherstellers

## 2.4.1 Relevante Vorgaben der BSI TR-03132

Dieses Modul dient der Abprüfung der Vorgaben der BSI TR-03132, welche an den Prüfprozess zur Eingangsprüfung beim Dokumentenhersteller gemacht werden.

## 2.4.2 Anwendbarkeit

Diese Prüffälle sind anwendbar auf Softwarekomponenten im Empfangs- (Backend-)System des Dokumentenherstellers.

## 2.4.3 Prüffälle

<table><tr><td colspan="2">Prüffall E-001: OSCI-Eingangsprüfung</td></tr><tr><td colspan="2">Umfang</td></tr><tr><td colspan="2">– Dieser Prüffall dient der Prüfung der korrekten Umsetzung der spezifizierten Prüfmaßnahmen beim Eingangssystem des Dokumentenherstellers.</td></tr><tr><td colspan="2">Vorbedingungen</td></tr><tr><td colspan="2">– Durchführung der Kommunikation mit einem OSCI-Client und dem Intermediär des Dokumentenherstellers inkl. Beantwortung durch das passive Backendsystem des Dokumentenherstellers</td></tr><tr><td colspan="2">– Vollständige DVDV-Dienstbeschreibung gemäß TR-03132 im DVDV oder einem gültigen DVDV-Cache gemäß Kapitel 3.4.2 der TR-03132 vorhanden.Anmerkung für die PrüfungDie Nutzung eines OSCI-Clients und Intermediärs, welcher konform zu BSI TR-03132 arbeitet, wird vorausgesetzt.</td></tr><tr><td colspan="2">Prüfschritte</td></tr><tr><td colspan="2">Korrektheit der OSCI-Sender-Signatur und VerifyCategory</td></tr><tr><td>Erwartetes Resultat</td><td>– Der Dokumentenhersteller weist Nachrichten ab, welche eine ungültige Sender-Signatur haben.– Der Dokumentenhersteller weist Nachrichten ab, welche mit ungültigen Zertifikaten signiert sind.– Der Dokumentenhersteller weist Nachrichten ab, bei denen das verifyCategory nicht erfolgreich war.– Der Dokumentenhersteller akzeptiert Nachrichten, bei denen alle o.g. Prüfungen erfolgreich sind, sofern keine weiteren fachlichen Fehler außerhalb des Anwendungsgebiets der BSI TR-03132 vorliegen.Anmerkung für die PrüfungUm das korrekte Verhalten abzuprüfen, sind drei fehlerhafte Nachrichten (Signatur ungültig, Zertifikat ungültig, VerifyCategory nicht erfolgreich) und eine valide Nachricht zu generieren und in das Empfangssystem einzuspeisen.</td></tr></table>

Tabelle 6: Prüffall E-001: OSCI-Eingangsprüfung

<!-- page: 12 -->

<table><tr><td colspan="2">Prüffall E-002: Eingangsprüfung der Inhaltsdatensignatur</td></tr><tr><td colspan="2">Umfang</td></tr><tr><td colspan="2">– Dieser Prüffall dient der Prüfung der korrekten Umsetzung der spezifizierten Prüfmaßnahmen beim Eingangssystem des Dokumentenherstellers.</td></tr><tr><td colspan="2">Vorbedingungen</td></tr><tr><td colspan="2">– Durchführung der Kommunikation mit einem OSCI-Client und dem Intermediär des Dokumentenherstellers inkl. Beantwortung durch das passive Backendsystem des DokumentenherstellersAnmerkung für die PrüfungDie Nutzung eines OSCI-Clients und Intermediärs, welcher konform zu BSI TR-03132 arbeitet, wird vorausgesetzt.</td></tr><tr><td colspan="2">Prüfschritte</td></tr><tr><td colspan="2">Korrektheit der Inhaltsdatensignatur</td></tr><tr><td>Erwartetes Resultat</td><td>– Der Dokumentenhersteller prüft, ob die Inhaltsdatensignatur korrekt ist.– Der Dokumentenhersteller prüft, ob das verwendete Zertifikat gültig ist.– Der Dokumentenhersteller prüft, ob das verwendete Zertifikat aus der korrekten Sub-CA gemäß BSI TR-03132 stammt.</td></tr></table>

Tabelle 7: Prüffall E-002: Eingangsprüfung der Inhaltsdatensignatur

<!-- page: 13 -->

3 Abkürzungsverzeichnis

<table><tr><td>Abkürzung</td><td>Beschreibung</td></tr><tr><td>DVDV</td><td>Deutsches Verwaltungsdiensteverzeichnis</td></tr><tr><td>OSCI</td><td>Online Services Computer Interface</td></tr><tr><td>PIN</td><td>Personal Identification Number</td></tr><tr><td>PSE</td><td>Personal Security Environment, Smartcard</td></tr><tr><td>WSDL</td><td>Web Services Description Language</td></tr><tr><td>XhD</td><td>XML-Datenaustauschformat für hoheitliche Dokumente</td></tr><tr><td>XML</td><td>Extensible Markup Language</td></tr><tr><td>XMLDSIG</td><td>XML Signature</td></tr><tr><td>XMLENC</td><td>XML Encryption</td></tr></table>

<!-- page: 14 -->

# 4 Literaturverzeichnis

[03104] BSI TR-03104: Technische Richtlinie Produktionsdatenerfassung, -qualitätsprüfung und -übertragung für hoheitliche Dokumente

[03123] BSI TR-03123: Technische Richtlinie XML-Datenaustauschformat für die Beantragung hoheitlicher Dokumente

[03132] BSI TR-03132: Technische Richtlinie Sichere Szenarien für Kommunikationsprozesse im Bereich hoheitlicher Dokumente

[OSCI] OSCI-Leitstelle: OSCI-Transport 1.2 – Spezifikation

[XMLDSIG] W3C: http://www.w3.org/TR/xmldsig-core/

[XMLENC] W3C: http://www.w3.org/TR/xmlenc-core/
