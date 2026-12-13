---
source: "tr/TR-03132_Version-1-8-2.pdf"
doc: "TR-03132_Version-1-8-2"
pages: 30
sha256: "f851814360aa3997fb4463330dd9c7b963c18149521b8198ae55225f75fe4e75"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Technische Richtlinie TR-03132: Sichere Szenarien für Kommunikationsprozesse im Bereich hoheitlicher Dokumente](#technische-richtlinie-tr-03132-sichere-szenarien-f-r-kommunikationsprozesse-im-bereich-hoheitlicher-dokumente)
- [2.1 Sicherheitskonzeption](#2-1-sicherheitskonzeption)
- [2.2 Rollen und Kommunikationsebenen](#2-2-rollen-und-kommunikationsebenen)
- [2.3 Sicherheitsmaßnahmen der einzelnen Nachrichtentypen](#2-3-sicherheitsma-nahmen-der-einzelnen-nachrichtentypen)
- [2.4 Verwendete Zertifikate und PKI-Strukturen](#2-4-verwendete-zertifikate-und-pki-strukturen)
- [2.4.1 Vorgaben für alle verwendeten Zertifikate](#2-4-1-vorgaben-f-r-alle-verwendeten-zertifikate)
- [2.4.2 Vorgaben für die Zertifikate auf Transportebene](#2-4-2-vorgaben-f-r-die-zertifikate-auf-transportebene)
- [2.4.3 Vorgaben für die Zertifikate auf Inhaltsdatenebene](#2-4-3-vorgaben-f-r-die-zertifikate-auf-inhaltsdatenebene)
- [2.4.4 Vorgaben für die PKI auf Inhaltsdatenebene](#2-4-4-vorgaben-f-r-die-pki-auf-inhaltsdatenebene)
- [2.5 Vorgaben für die Ausführung der Signatur und Verschlüsselung auf Inhaltsdatenebene](#2-5-vorgaben-f-r-die-ausf-hrung-der-signatur-und-verschl-sselung-auf-inhaltsdatenebene)
- [2.6 Vorgaben für die Autorisierung der Nachrichten](#2-6-vorgaben-f-r-die-autorisierung-der-nachrichten)
- [2.7 Fehlerbehandlung](#2-7-fehlerbehandlung)
- [3 Kommunikationsmodell unter Nutzung von OSCI-Transport 1.2](#3-kommunikationsmodell-unter-nutzung-von-osci-transport-1-2)
- [3.1 Rollen](#3-1-rollen)
- [3.2 Weitere Zertifikate](#3-2-weitere-zertifikate)
- [3.4.1 Struktur des DVDV-Systems](#3-4-1-struktur-des-dvdv-systems)
- [3.4.2 Abfragen gegen das DVDV-System](#3-4-2-abfragen-gegen-das-dvdv-system)
- [4.1 Überblick zur kryptografischen Verarbeitung](#4-1-berblick-zur-kryptografischen-verarbeitung)
- [4.2 Signatur](#4-2-signatur)
- [4.3 Verschlüsselung](#4-3-verschl-sselung)
- [4.4.1 Signierte Nachricht](#4-4-1-signierte-nachricht)
- [5 OSCI 1.2-Nachrichtenstruktur und Transportprofil](#5-osci-1-2-nachrichtenstruktur-und-transportprofil)
- [5.1 Dienst xhd17Beh2DhService0sci](#5-1-dienst-xhd17beh2dhservice0sci)
- [- Dienstname](#dienstname)
- [- Identifizierender Namensraum](#identifizierender-namensraum)
- [- Inhaltsdaten](#inhaltsdaten)
- [- Kommunikationsszenario](#kommunikationsszenario)
- [- ContentContainer-Struktur](#contentcontainer-struktur)
- [- Signatur der Inhaltsdaten](#signatur-der-inhaltsdaten)
- [- Verschlüsselung der Inhaltsdaten](#verschl-sselung-der-inhaltsdaten)
- [- Signatur der Nutzungsdaten](#signatur-der-nutzungsdaten)
- [- Verschlüsselung der Nutzungsdaten](#verschl-sselung-der-nutzungsdaten)
- [- Betreff](#betreff)
- [- Netzwerkendpunkte](#netzwerkendpunkte)
- [5.2 Dienst xhd17Dh2BehService0sci](#5-2-dienst-xhd17dh2behservice0sci)
- [- Dienstname](#dienstname)
- [- Identifizierender Namensraum](#identifizierender-namensraum)
- [- Inhaltsdaten](#inhaltsdaten)
- [5.3 DVDV-Publikationsdaten](#5-3-dvdv-publikationsdaten)
- [5.3.1 Dienstprovider](#5-3-1-dienstprovider)
- [5.3.2 Verzeichnung der Behörden und Kategorien](#5-3-2-verzeichnung-der-beh-rden-und-kategorien)
- [5.3.3 Dienstekonfiguration](#5-3-3-dienstekonfiguration)
- [5.3.4 Konfiguration der Intermediäre](#5-3-4-konfiguration-der-intermedi-re)
- [5.3.7 WSDL-Templatedatei xhd17Dh2BehServiceOsc.i.wSDL](#5-3-7-wsdl-templatedatei-xhd17dh2behserviceosc-i-wsdl)

<!-- page: 0 -->

## Technische Richtlinie TR-03132: Sichere Szenarien für Kommunikationsprozesse im Bereich hoheitlicher Dokumente

Version 1.8.2

22. Dezember 2023

![Figure](images/image_000000_c4b0189b6fbcf7c0.png)

<!-- page: 1 -->

Änderungshistorie

<table><tr><td>Version</td><td>Datum</td><td>Beschreibung</td></tr><tr><td>1.4</td><td>02.06.2010</td><td>Initiale Veröffentlichung für den Wirkbetrieb des ePA</td></tr><tr><td>1.5</td><td>01.08.2011</td><td>Anpassungen zur Bildung Behörden-ID/-Schlüssel, insbesondere für das Auswärtige Amt; Empfehlung bei Gebietsreformen, Neugliederungen etc.; Präzisierung des Begriffs Präfix (Doppelpunkt nicht Bestandteil)</td></tr><tr><td>1.6</td><td>01.10.2012</td><td>Anpassung an neue Schemaversion der TR XhD; Präzisierung zum Caching von DVDV-Daten</td></tr><tr><td>1.6.1</td><td>01.06.2013</td><td>Definition der Rolle einer Personalausweisbehörde für den Dokumentenhersteller im Rahmen der Erstellung von Musterkarten; Fehlerkorrekturen</td></tr><tr><td>1.7</td><td>01.04.2014</td><td>Verwendung von TR XhD (BSI TR-03123) Version 1.4, Überarbeitung der Abbildung 1</td></tr><tr><td>1.8</td><td>26.10.2018</td><td>Verwendung von TR XhD (BSI TR-03123) Version 1.5 Erweiterung der Behörden um die eID-Kartebehörde</td></tr><tr><td>1.8.1</td><td>13.10.2018</td><td>Verwendung von TR XhD (BSI TR-03123) Version 1.6</td></tr><tr><td>1.8.2</td><td>22.12.2023</td><td>Verwendung von TR XhD (BSI TR-03123) Version 1.7</td></tr></table>

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: xhd@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2020

<!-- page: 2 -->

# Inhaltsverzeichnis

Änderungshistorie....2

1 Einleitung....5

2 Allgemeine Anforderungen an die Kommunikationsmodelle......6

2.1 Sicherheitskonzeption....6

2.2 Rollen und Kommunikationsebenen....6

2.2.1 Delegation....6

2.3 Sicherheitsmaßnahmen der einzelnen Nachrichtentypen....7

2.4 Verwendete Zertifikate und PKI-Strukturen....7

2.4.1 Vorgaben für alle verwendeten Zertifikate....7

2.4.2 Vorgaben für die Zertifikate auf Transportebene....7

2.4.3 Vorgaben für die Zertifikate auf Inhaltsdatenebene....8

2.4.4 Vorgaben für die PKI auf Inhaltsdatenebene....8

2.5 Vorgaben für die Ausführung der Signatur und Verschlüsselung auf Inhaltsdatenebene......8

2.6 Vorgaben für die Autorisierung der Nachrichten....8

2.7 Fehlerbehandlung....9

3 Kommunikationsmodell unter Nutzung von OSCI-Transport 1.2....10

3.1 Rollen....10

3.2 Weitere Zertifikate....10

3.3 OSCI-Transport 1.2-Transportprofil....12

3.4 Das DVDV-System....12

3.4.1 Struktur des DVDV-Systems....12

3.4.2 Abfragen gegen das DVDV-System....12

3.5 Delegation....14

3.6 Umsetzung der Autorisierung....14

4 Kodierung der Inhaltsdatensignatur- und -verschlüsselung....15

4.1 Überblick zur kryptografischen Verarbeitung....15

4.1.1 Autorenrolle....15

4.1.2 Leserrolle....15

4.2 Signatur....16

4.3 Verschlüsselung....16

4.4 Beispiele....17

4.4.1 Signierte Nachricht....17

4.4.2 Signierte und verschlüsselte Nachricht....18

5 OSCI 1.2-Nachrichtenstruktur und Transportprofil....20

5.1 Dienst xhd17Beh2DhServiceOsci....20

5.2 Dienst xhd17Dh2BehServiceOsci....21

5.3 DVD-V-Publikationsdaten....23

5.3.1 Dienstprovider....23

5.3.2 Verzeichnung der Behörden und Kategorien....23

5.3.3 Dienstekonfiguration....25

5.3.4 Konfiguration der Intermediäre....25

5.3.5 Konfiguration der OSCI-Empfänger....26

5.3.6 WSDL-Templatedatei xhd17Beh2DhServiceOsci.wSDL....26

5.3.7 WSDL-Templatedatei xhd17Dh2BehServiceOsci.wSDL....28

<!-- page: 3 -->

Literaturverzeichnis....31

# Abbildungsverzeichnis

Abbildung 1: Kommunikationsmodell unter Nutzung von OSCI....11

Abbildung 2: Modell einer DVDV-Anfrage....13

Abbildung 3: Schematische Darstellung der Nachrichten-Ausprägungen....15

# Tabellenverzeichnis

Tabelle 1: Sicherheitsmaßnahmen der einzelnen Nachrichtentypen....7

Tabelle 2: Prozessschritte im OSCI-Kommunikationsmodell....10

Tabelle 3: Übersicht der Behördenbezeichnungen mit zugeordneter DVDV-Behördenkategorie und DVDV-Präfix....24

Tabelle 4: Elemente der DVDV-Dienstkonfiguration....25

Tabelle 5: Elemente eines OSCI-Intermediärs im DVDV....26

Tabelle 6: Elemente des OSCI-Empfängers des Dokumentenherstellers....26

Tabelle 7: Elemente des OSCI-Empfängers der Behörden....26

<!-- page: 4 -->

# 1 Einleitung

Diese technische Richtlinie legt Anforderungen an die Kommunikationsbeziehungen nach [TR PDÜ hD] fest. Das hierin beschriebene Kommunikationsmodell ist für alle Nachrichten zwischen Behörden und Dokumentenherstellern gemäß [TR PDÜ hD] zu verwenden.

Sie definiert den Ablauf der Kommunikation zwischen den genannten Stellen, macht aber keine Vorgaben bezüglich der zu übertragenden Nachrichten, welche in der [TR XhD] festgelegt werden.

Die in diesem Dokument gemachten Vorgaben sind prinzipiell auch auf andere Anwendungsszenarien anwendbar und in keiner Weise an die Inhalte der Nachrichten der [TR XhD] – mit Ausnahme der Vorgaben für Signatur und Verschlüsselung auf Inhaltsdatenebene der [TR XhD]-Nachrichten – gebunden.

<!-- page: 5 -->

# 2 Allgemeine Anforderungen an die Kommunikationsmodelle

## 2.1 Sicherheitskonzeption

Für die Verarbeitung von Nachrichten im Rahmen der [TR PDÜ hD] sind die entsprechenden Rahmensicherheitskonzepte anzuwenden.

Darüber hinaus ist bei allen verarbeitenden Stellen ein Sicherheitskonzept zu entwickeln, welches die im Folgenden dargestellten Sicherheitsanforderungen an die verschiedenen Prozesse umsetzt.

## 2.2 Rollen und Kommunikationsebenen

Es gibt die folgenden Kommunikationsebenen und Akteure:

- Inhaltsdatenebene

- Autor – Der Autor ist der Ersteller der fachlichen Nachricht.
Autor im betrachteten Kommunikationsprozess ist – abhängig von der jeweiligen Nachricht – der Sachbearbeiter mit Unterstützung des Fachverfahrens der Behörde, das Fachverfahren selbst bzw. das Produktionssystem des Dokumentenherstellers.

- Leser – Der Leser ist der Konsument der fachlichen Nachricht.
Leser im betrachteten Kommunikationsprozess ist – abhängig von der jeweiligen Nachricht – das Fachverfahren der Behörde oder das Produktionssystem des Herstellers.

- Transportebene

- Sender – Der Sender übernimmt den Transport der fachlichen Nachricht vom Autor über verschiedene mögliche Kommunikationswege hin zum Empfänger. Dies ist entweder das Sendeverfahren der Behörde oder das des Dokumentenherstellers.

- Empfänger – Der Empfänger empfängt die Nachricht des Senders und reicht sie an den Leser weiter. Dies ist entweder das Empfangsverfahren der Behörde oder das des Dokumentenherstellers.

- Certification Authorities (CA) – Die Certification Authorities stellen die zur Kommunikation benötigten Zertifikate aus (vgl. Abschnitt 2.4).

Alle Kommunikationsszenarien sind grundsätzlich vollständig symmetrisch, d.h. sowohl Behörden als auch die Dokumentenhersteller nehmen jeweils die Rollen Autor/Sender bzw. Empfänger/Leser ein.

### 2.2.1 Delegation

Die Behörde kann Aufgaben an Dritte (z. B. Vermittlungsstellen) im Rahmen der Auftragsdatenverarbeitung delegieren. Die technische Delegation erfolgt hier ausschließlich im Rahmen der Vorgaben der rechtlichen Delegation. Die mögliche technische Ausgestaltung wird in den einzelnen Kommunikationsszenarien dargestellt.

Der Dokumentenhersteller kann Aufgaben nicht an Dritte delegieren. Er kann lediglich existierende Infrastrukturdienste (Verzeichnisdienst, Sperrdienst der CA) nutzen.

<!-- page: 6 -->

## 2.3 Sicherheitsmaßnahmen der einzelnen Nachrichtentypen

Für die jeweiligen Nachrichten sind die folgenden Sicherheitsmaßnahmen durchzuführen:

<table><tr><td rowspan="2">Nachricht</td><td colspan="2">Inhaltsdatenebene</td><td colspan="2">Transportebene</td></tr><tr><td>Signatur durch Autor</td><td>Verschlüsselung für Leser</td><td>Signatur durch Sender</td><td>Verschlüsselung für Empfänger</td></tr><tr><td>BestellungDokument</td><td>ja</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>BestellungPINBriefe</td><td>optional</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>BestellungSeriennummer</td><td>optional</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>Auftragsinformation</td><td>ja</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>Lieferinformation</td><td>ja</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>Quittierung</td><td>optional</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>Reklamationsinformation</td><td>ja</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>Fehlerinformation</td><td>optional</td><td>ja</td><td>ja</td><td>ja</td></tr><tr><td>Zustellinformation</td><td>ja</td><td>ja</td><td>ja</td><td>ja</td></tr></table>

Tabelle 1: Sicherheitsmaßnahmen der einzelnen Nachrichtentypen

## 2.4 Verwendete Zertifikate und PKI-Strukturen

Folgende Zertifikate werden im Rahmen der Kommunikationsszenarien benötigt:

– Auf der Inhaltsdatenebene

– Signaturzertifikat des Autors

– Verschlüsselungszertifikat des Lesers

– Auf der Transportebene

– Signaturzertifikat des Senders

– Verschlüsselungszertifikat des Empfängers

## 2.4.1 Vorgaben für alle verwendeten Zertifikate

Alle verwendeten Zertifikate sind auf ihre Gültigkeit hin zu verifizieren (d. h. Prüfung des Gültigkeitsdatums sowie Verzeichnisdienstabfragen per LDAP, OCSP oder XKMS auf zugehörige Sperrlisten). Die verschiedenen Kommunikationsmodelle führen die notwendigen Prüfschritte explizit auf.

Sämtliche Zertifikate müssen von CAs innerhalb der PKI-1-Verwaltung [V-PKI] ausgestellt werden. Die jeweils gültigen Anforderungen der PKI-1-Verwaltung sind hierbei einzuhalten.

## 2.4.2 Vorgaben für die Zertifikate auf Transportebene

Authentisierungs- und Verschlüsselungs-Zertifikate für die Transportebene können von beliebigen CA's innerhalb der PKI-1-Verwaltung [V-PKI] ausgestellt werden. Auf Transportebene dürfen nicht die jeweiligen Zertifikate der Inhaltsdatenebene genutzt werden.

<!-- page: 7 -->

## 2.4.3 Vorgaben für die Zertifikate auf Inhaltsdatenebene

Für die Inhaltsdatenebene sind Zertifikate aus der PKI gemäß Abschnitt 2.4.4 zu nutzen.

Für Signatur- und Verschlüsselungsvorgänge sind jeweils eigene Schlüsselpaare zu verwenden (Prinzip der Schlüsseltrrennung). Entsprechend muss je ein eigenes Zertifikat ausgestellt werden.

Für die Signatur auf Inhaltsdatenebene ist grundsätzlich die Nutzung von Hardware-PSE'n (Personal Security Environment, Smartcard) vorzusehen.

Folgende Ausnahmen sind hiervon im Anwendungsbereich der [TR PDÜ hD] erlaubt:

- Das Auswärtige Amt kann SW-Zertifikate verwenden. Diese müssen durch entsprechende organisatorische Maßnahmen ein zu den Hardware-PSE'n äquivalentes Schutzniveau erreichen.

- Die Dokumentenhersteller können SW-Zertifikate verwenden, sofern diese in einer nach Schutzbedarf „hoch“ (Schutzbedarfskategorie gemäß [BSI100-2]) abgesicherten Betriebs-Umgebung eingesetzt werden.

Für die Verschlüsselung auf Inhaltsdatenebene ist prinzipiell die Nutzung von Software-PSE'n möglich. Hierbei ist durch entsprechende organisatorische Maßnahmen ein zu den Hardware-PSE'n äquivalentes Schutzniveau zu erreichen. Dies ist durch das entsprechende Sicherheitskonzept gemäß Abschnitt 2.1 nachzuweisen.

Die Ausnahmen für das Auswärtige Amt und den Dokumentenproduzenten gelten entsprechend.

## 2.4.4 Vorgaben für die PKI auf Inhaltsdatenebene

Für alle Zertifikate auf Inhaltsdatenebene werden eigenständige CA oder Sub-CA der PKI-1-Verwaltung errichtet.

Für den Anwendungsbereich der [TR PDÜ hD] werden die zu nutzenden CA durch das Bundesministerium des Innern bekannt gegeben.

Die CA kann personengebundene Zertifikate oder Organisationszertifikate für die Inhaltsdatenebene ausgeben. Die Entscheidung über die Nutzung von Organisationszertifikaten oder personengebundenen Zertifikaten liegt in der alleinigen Verantwortung der Behörde. Im Falle von Organisationszertifikaten hat die Behörde für die Nutzung entsprechende organisatorische Maßnahmen zu definieren.

Der Realisierung der PKI mit ihren technischen Komponenten und organisatorischen Regelungen wird eine Konzeption zugrunde gelegt, die auf den Anforderungen der Policy der PKI-1-Verwaltung aufbaut. Der Betreiber verpflichtet sich zur Einhaltung und Erfüllung der in den Sicherheitsleitlinien der PKI-1-Verwaltung und evtl. weiterer getroffener Vereinbarungen gestellten Anforderungen.

Das BSI prüft, ob die Realisierung des Zertifizierungsbetriebs den Spezifikationen der Konzeption entspricht.

## 2.5 Vorgaben für die Ausführung der Signatur und Verschlüsselung auf Inhaltsdatenebene

Die Signatur und Verschlüsselung von Nachrichten auf Inhaltsdatenebene ist spezifisch in Abhängigkeit von der zu Grunde liegenden fachlichen Nachricht durchzuführen. Für den Anwendungsbereich der [TR PDÜ hD] enthält das Kapitel 4 die notwendigen Vorgaben.

## 2.6 Vorgaben für die Autorisierung der Nachrichten

Der Dokumentenhersteller darf nur Nachrichten des Typs Bestellung und Reklamation verarbeiten, wenn sie autorisiert sind. Der Nachweis der Autorisierung erfolgt durch:

<!-- page: 8 -->

- Korrekte Signatur mit gültigem PSE nach Abschnitt 2.4.4 auf Inhaltsdatenebene

- Nachweis der Behördeneigenschaft – die genaue Ausgestaltung ist abhängig vom jeweiligen Kommunikationsszenario.

Der Dokumentenhersteller darf nur Nachrichten des Typs Bestellung von Seriennummern verarbeiten, wenn sie autorisiert sind. Der Nachweis der Autorisierung erfolgt durch:

- Nachweis der Behördeneigenschaft – die genaue Ausgestaltung ist abhängig vom jeweiligen Kommunikationsszenario.

## 2.7 Fehlerbehandlung

Im Rahmen der Kommunikationsszenarien auftretende Fehler sind zu behandeln und entsprechend den Vorgaben von [TR PDÜ hD] sind Antworten auf Transportebene und Fachverfahrensebene (XhD-Fehlerinformationen) zu generieren.

Der Dokumentenproduzent stellt jeweils eine Fehlercodeliste für die möglichen Fehler auf Transport- und Fachverfahrensebene zur Verfügung.

<!-- page: 9 -->

## 3 Kommunikationsmodell unter Nutzung von OSCI-Transport 1.2

Das im Folgenden beschriebene Kommunikationsmodell ist sowohl für alle innerdeutschen Behörden als auch für die Auslandsvertretungen der Bundesrepublik Deutschland und das Auswärtige Amt gültig. Die Vorgaben des Kapitels 2 gelten entsprechend mit. Es basiert auf der Spezifikation [OSCI1.2] und dem DVDV-System.

## 3.1 Rollen

Folgende Rollen treten zusätzlich in diesem Kommunikationsszenario auf:

- DVDV-System – Das DVDV-System verzeichnet alle für die Kommunikation relevanten Daten der beteiligten Akteure

- OSCI-Intermediär – Der Intermediär ist ein in der OSCI-Transport 1.2-Spezifikation vorgesehener Akteur

## 3.2 Weitere Zertifikate

Im Rahmen der Kommunikation mit dem DVDV-System und dem Intermediär des Empfängers (s.u.) werden weitere Zertifikate benötigt. Sie ergeben sich aus der Konzeption des DVDV-Systems.

Das Kommunikationsmodell ist in Abbildung 1 beschrieben. Bei der Umsetzung dieses Kommunikationsmodells müssen grundsätzlich alle vorgesehenen Schritte, insbesondere alle Prüfschritte, durchgeführt werden. Hierbei sind folgende Anmerkungen zu den einzelnen Schritten zu beachten:

<table><tr><td>Schritt</td><td>Erläuterung</td></tr><tr><td>11</td><td>Das Caching des Ergebnisses der Anfrage zur Gültigkeit des Verschlüsselungszertifikats ist zulässig. Das Ergebnis muss mindestens jeden zweiten Tag aktualisiert werden.</td></tr><tr><td>33-34</td><td>Um im Falle der Versendung mittels OSCI-Transport die Prüfung implizit durch den OSCI-Intermediär durchführen zu lassen, muss das Autoren-Signaturzertifikat in die OSCI-Nachricht eingebunden werden. Dies wird für den Nachweis der Behördeneigenschaft benötigt, vgl. Abschnitt 3.6.Dazu muss der OSCI-Nachricht bei ihrer Konstruktion durch den Sender ein OSCI-Author-Objekt mit dem X.509-Zertifikat des Autors hinzugefügt\( ^{1} \) werden. Das Zertifikat kann der Sender dem &lt;X509Certificate&gt;-Element aus der Nachricht direkt entnehmen. OSCI-Empfänger haben durch diese Maßnahme Zugriff auf die Zertifikatsprüfergebnisse im OSCI-Laufzettel.</td></tr><tr><td>50-51</td><td>Ggf. kann eine DVDV-VerifyCategory-Anfrage zum Nachweis der Behördeneigenschaft durchgeführt werden, vgl. hierzu Abschnitt 3.6.</td></tr></table>

Tabelle 2: Prozessschritte im OSCI-Kommunikationsmodell

1 z.B bei Nutzung der OSCI-Bibliothek der OSCI-Leitstelle durch die Methode addRole() der abstrakten Klasse OSCIMessage

<!-- page: 10 -->

<table><tr><td colspan="4">Modell zum sicheren Datentransport für die Kommunikation</td></tr><tr><td>Autor</td><td>Seitler</td><td>DVD-V-System</td><td>OSCI-Intermediär</td></tr><tr><td>1. Simmerer Beispiele mit dem Organisatorisches Konzept</td><td>8.0.1.1 Einführung der DVD-V-Bezeichnung für die Kommunikation mit der CD-ROM-Karte</td><td>8.0.1.2 Einführung der CD-ROM-Karte, die in der CD-ROM-Karte angegeben werden</td><td>4.2.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1</td></tr><tr><td>2. Einführung der Kommunikation mit dem CD-ROM-Karten</td><td>8.0.1.2.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1</td><td>8.0.1.2.1.1.1.1.1.1.1.1.1.1.1.1.</td><td></td></tr></table>

Abbildung 1: Kommunikationsmodell unter Nutzung von OSCI

<!-- page: 11 -->

# 3.3 OSCI-Transport 1.2-Transportprofil

Das den Kommunikationsbeziehungen zu verwendende Transportprofil gemäß [OSCI1.2] wird in Kapitel 5 spezifiziert.

# 3.4 Das DVDV-System

## 3.4.1 Struktur des DVDV-Systems

Das DVDV-System hält die für die Kommunikation notwendigen Verbindungsdaten vor. Die Implementierung und Nutzung des Systems erfolgt gemäß 5.3.

Die Kommunikation mit dem DVDV-System ist in Abbildung 2 dargestellt.

## 3.4.2 Abfragen gegen das DVDV-System

Für Abfragen gegen das DVDV-System gelten grundsätzlich die Vorgaben der DVDV-Verfahrensbeschreibung [DVDV].

Für Nachrichten im Anwendungsbereich der [TR PDÜ hD] gelten folgende Regelungen zur Abfrage gegen das DVDV-System:

1. Die benötigten Daten sind grundsätzlich immer aktuell aus dem DVDV-System zu beziehen.

2. Abweichend hiervon ist das Caching (temporäres Speichern von DVDV-Einträgen und Nutzung ohne Neuabfrage) mit folgenden Zeiten erlaubt:

- für Dokumentenproduzenten bis zu 4 Stunden,

- für Behörden maximal zwei Tage.

Sollte die Erneuerung der temporär gespeicherten Daten nach Ablauf der oben genannten Zeiten aus technischen Gründen nicht möglich sein, so können diese auch über den festgelegten Zeitraum hinaus genutzt werden. Eine Erneuerung muss umgehend zum nächstmöglichen Zeitpunkt erfolgen.

3. Ist eine Behörde technisch nicht zu einer DVDV-Abfrage in der Lage, kann der Zugriff auf das benötigte Inhaltsdaten-Verschlüsselungszertifikat des Dokumentenherstellers durch anderweitige organisatorische Maßnahmen sichergestellt werden. Hierbei ist stets die Aktualität der Zertifikatsprüfung sicherzustellen.

<!-- page: 12 -->

<table><tr><td colspan="2">Modell einer DVD/-Anfrage</td><td colspan="2">OSCI-Intermediär des DVD/-Landeswers</td><td>DVD/-Landeswerser (Bekend)</td><td>LAP</td><td>Empfänger</td><td>Leser</td></tr><tr><td>Autor</td><td>Senfart</td><td>2. Eingestimmter der DVD/-Anfrage</td><td>4. Eingestimmter der DVD/-Anfrage</td><td>4. Eingestimmter der Anfrage</td><td>LAP</td><td>Empfänger</td><td>Leser</td></tr><tr><td colspan="8">1. Gitarrenverlag und DVD/-Anfrage\nForschungszentrum</td></tr><tr><td colspan="8">2. Vorderer der DVD/-Anfrage\nEigene Dokumente zum Sammlungswerk</td></tr><tr><td colspan="8">3. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">4. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">5. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">6. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">7. Zunehmungen der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">8. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">9. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">10. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">11. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">12. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">13. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">14. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">15. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">16. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">17. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">18. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">19. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">20. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">21. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">22. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">23. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">24. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">25. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">26. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">27. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">28. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">29. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">30. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">31. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">32. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">33. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">34. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">35. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">36. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">37. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">38. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">39. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">40. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">41. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">42. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">43. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">44. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">45. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">46. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">47. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">48. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">49. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">50. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">51. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">52. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">53. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">54. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">55. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">56. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">57. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">58. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">59. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">60. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">61. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">62. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">63. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">64. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">65. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">66. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">67. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">68. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">69. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">70. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">71. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">72. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">73. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">74. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">75. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">76. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">77. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">78. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">79. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">80. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">81. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">82. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">83. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">84. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">85. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">86. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">87. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">88. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">89. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">90. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">91. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">92. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">93. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">94. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">95. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">96. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">97. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">98. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">99. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">100. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">101. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">102. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">103. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">104. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">105. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">106. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">107. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">108. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">109. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">110. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">111. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">112. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">113. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">114. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">115. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">116. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">117. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">118. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">119. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">120. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">121. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">122. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">123. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">124. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">125. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">126. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">127. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">128. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">129. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">130. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">131. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">132. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">133. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">134. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">135. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">136. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">137. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">138. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">139. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">140. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">141. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">142. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">143. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">144. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">145. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">146. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">147. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">148. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">149. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">150. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">151. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">152. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">153. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">154. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">155. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">156. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">157. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">158. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">159. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">160. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">161. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">162. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">163. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">164. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">165. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">166. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">167. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">168. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">169. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">170. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">171. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">172. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">173. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">174. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">175. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">176. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">177. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">178. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">179. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">180. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">181. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">182. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">183. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">184. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">185. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">186. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">187. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">188. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">189. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">190. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">191. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">192. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">193. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">194. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">195. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">196. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">197. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">198. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">199. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">200. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">201. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">202. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">203. Speicherer der DVD/-Anfrage\nBilder und (siehe, in dieser CD/DA-Bilder)</td></tr><tr><td colspan="8">204. Speicherer

<!-- page: 13 -->

# 3.5 Delegation

Delegiert eine Behörde Aufgaben durch Auftragsdatenverarbeitung an Dritte, so können hierfür die entsprechenden technischen Konstrukte des DVDV (Providermodell, Behördenstellvertreter) genutzt werden.

# 3.6 Umsetzung der Autorisierung

Der Nachweis der Behördeneigenschaft erfolgt durch

- Prüfung der Signatur des Senders auf OSCI-Inhaltsdatenebene$ ^{2} $ und

- Überprüfung der Behördeneigenschaft durch DVDV-verifyCategory-Abfrage auf die jeweilige Behördenkategorie gemäß Abschnitt 5.3.2.

Hierzu muss das OSCI-Sender-Zertifikat als Client-Zertifikat im DVDV abgelegt sein, vgl. hierzu Abschnitt 5.3.2.

2 Hinweis: Der Begriff OSCI-Inhaltsdatenebene (gemäß der OSCI-Transport-Spezifikation) kann leicht mit dem Begriff Inhaltsdatenebene – so wie er in dieser Richtlinie verwendet wird – verwechselt werden. Die OSCI-Transport-Spezifikation wird im Rahmen dieser Richtlinie ausschließlich auf Transportebene verwendet.

<!-- page: 14 -->

# 4 Kodierung der Inhaltsdatensignatur- und -verschlüsselung

Dieses Kapitel enthält die Vorgaben zur Inhaltsdatensignatur- und -verschlüsselung. Es ist spezifisch für Nachrichten der [TR PDÜ hD].

Ein schematischer Überblick über die Verarbeitung ist in Abbildung 3 gegeben.

## 4.1 Überblick zur kryptografischen Verarbeitung

### 4.1.1 Autorenrolle

Der Prozess der Signierung durch den Autor erfordert den Zugriff auf den privaten Schlüssel (bzw. den Kartenleser/die Smartcard) des Autors. Das Anbringen der Signatur an die fachliche XML-Nachricht stellt den ersten Verarbeitungsschritt dar.

Die anschließende Verschlüsselung der (Teil-)Nachricht erfordert den Zugriff auf den öffentlichen Schlüssel (das öffentliche Zertifikat) des adressierten Lesers, wozu (abhängig vom Kommunikationsszenario) ggf. ein Verzeichniszugriff erforderlich ist. Die Durchführung der Verschlüsselung kann daher ohne direkte Interaktion eines Sachbearbeiters erfolgen.

### 4.1.2 Leserrolle

Auf Seiten des Lesers ist als erster Verarbeitungsschritt die Entschlüsselung vorzunehmen. Hierzu ist der Zugriff auf den privaten Schlüssel des Verschlüsselungszertifikats erforderlich.

Erst nach der Entschlüsselung kann die Signatur verifiziert werden. Die Signatur muss zur fachlichen Verarbeitung der Nachricht nicht entfernt werden.

Die Gültigkeit des Signaturzertifikats kann zuvor bereits durch den Empfänger geprüft werden.

![Figure](images/image_000001_29ee3249ac971b28.png)

<!-- page: 15 -->

## 4.2 Signatur

Die auszutauschenden XML-Nachrichten nach [TR PDÜ hD] sind mittels XML Signature [XMLDSIG] durch den Autor mit dessen privatem Schlüssel zu signieren. Folgende Verarbeitungsregeln sind dabei einzuhalten:

- Die Signaturen sind eingebettet in der XML-Nachricht zu applizieren (enveloped-signature). Gemäß [XMLDSIG] ist entsprechend der Transform-Algorithmus für eingebettete Signaturen anzuwenden (Algorithmus-Kennzeichner: http://www.w3.org/2000/09/xmldsig#enveloped-signature).

- Das eingebettete <ds:Signature>-Element ist als letztes Element innerhalb des Elements <xhd:any> zu platzieren. Dadurch ist gewährleistet, dass auch signierte Nachrichten schemakonform und validierbar sind.

- Das <ds:Signature>-Element enthält genau ein <ds:Reference>-Element. Das URI-Attribut des <ds:Reference>-Elements besitzt als Wert den Leerstring (URI="") zur Kennzeichnung, dass das gesamte XML-Dokument signiert ist.

- Für die jeweils anzuwendenden Kryptoalgorithmen (hier für: SignatureMethod und Digest-Method) sind entsprechend den Veröffentlichungen des BSI$ ^{3} $ zulässige Ausprägungen zu wählen$ ^{4} $.

## 4.3 Verschlüsselung

Die Verschlüsselung der XML-Nachrichten durch den Autor erfolgt mittels XML Encryption [XMLENC]. Es werden nur die Teile der Nachricht mit Vertraulichkeitscharakter verschlüsselt. Informationen für die Adressierung und Weiterleitung im Nachrichtenkopf bleiben unverschlüsselt und somit durch Sender- und Empfänger-Einheiten auswertbar.

Jede XML-Nachricht nach [TR PDÜ hD] enthält die Elemente <xhd:Nachrichtenkopf> und <xhd:Nutzdaten>. Nur die Nutzdaten (bzw. dessen Kindelemente) sind mit dem öffentlichen Schlüssel des Lesers zu verschlüsseln. Folgende Verarbeitungsregeln sind dabei einzuhalten:

- Zu verschlüsseln ist das Element <xhd:Nutzdaten> (gemäß dem XPath-Ausdruck /*/Nutzdaten)

- Die XML-Encryption-Typ ist http://www.w3.org/2001/04/xmlenc#Element, d.h. das <xhd:Nutzdaten>-Element fällt weg und ein <xenc:EncryptedData>-Element wird in dem <xhd:any>-Element platziert.

- Die Verschlüsselung erfolgt mit einem symmetrischen Schlüssel, der mit dem öffentlichen Schlüssel des Lesers verschlüsselt wird (hybrides Verfahren mittels <xenc:EncryptedKey>). Hierbei ist der verwendete Schlüssel über ein KeyInfo-Element mit X509SubjectName (siehe auch Beispiel unten) anzugeben.

- Für die jeweils anzuwendenden Algorithmen für die Blockverschlüsselung und Schlüsselverschlüsselung sind entsprechend den Veröffentlichungen des BSI zulässige Ausprägungen zu wählen $ ^{5} $ .

3 Vgl. https://www.bsi.bund.de/Algorithmenkatalog

4 Vgl. http://www.w3.org/TR/xmlsec-algorithms/

5 siehe http://www.w3.org/TR/xmlsec-algorithms/

<!-- page: 16 -->

# 4.4 Beispiele

## 4.4.1 Signierte Nachricht

Das folgende Beispiel zeigt, wie die Signatur an einer (verkürzt dargestellten) XhD-Nachricht angebracht wird.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xdh:BestellungDokument xmlns:xhd="http://www.bsi.de/trxhd/1.7"
xmlns:ds="http://www.w3.org/2000/09/xmldsig#">
    <xhd:Nachrichtenkopf>
    ...
    </xdh:Nachrichtenkopf>
    <xhd:Nutzdaten>
    ...
    </xhd:Nutzdaten>
    <xhd:any>
    <ds:Signature>
    <ds:SignedInfo>
    <ds:CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"
    />
    <ds:SignatureMethod Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-sha256" />
    <ds:Reference URI="">
    <ds:Transforms>
    <ds:Transform Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"
    />
    </ds:Transforms>
    <ds:DigestMethod Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" />
    <ds:DigestValue>teEINzfwj4UwobXTy8sXPyJfwiI=<ds:DigestValue>
    </ds:Reference>
    </ds:SignedInfo>
    <ds:SignatureValue>cDeGiCCuN......VNi3KNUAE4fsIHsF0Uw=<ds:SignatureValue>
    <ds:KeyInfo>
    <ds:X509Data>
    <ds:X509Certificate>MIIC3zCCAkiagAwIBAgIE97xdZDANBgkqhkiG9w0B......
    ....OM4FTQJTpmOQwpg==<ds:X509Certificate>
    </ds:X509Data>
    </ds:KeyInfo>
    </ds:Signature>
    </xhd:any>
</xhd:BestellungDokument>
```

<!-- page: 17 -->

# 4.4.2 Signierte und verschlüsselte Nachricht

Das folgende Beispiel zeigt, wie eine XhD-Nachricht signiert und verschlüsselt wird.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xdh:BestellungDokument xmlns:xhd="http://www.bsi.de/trxhd/1.7"
xmlns:xenc="http://www.w3.org/2001/04/xmlenc#" xmlns:ds="http://www.w3.org/2000/09/xmldsig#">
    <xdh:Nachrichtenkopf>
    ...
    </xdh:Nachrichtenkopf>
    <xhd:any>
    <xenc:EncryptedData
    Type="http://www.w3.org/2001/04/xmlenc#Element">
    <xenc:EncryptionMethod Algorithm="http://www.w3.org/2009/xmlenc11#aes256-gcm" />
    <ds:KeyInfo >
    <xenc:EncryptedKey>
    <xenc:EncryptionMethod Algorithm="http://www.w3.org/2001/04/xmlenc#rsa-1_5" />
    <ds:KeyInfo>
    <ds:X509Data>
    <ds:X509SubjectName>CN=Cipher,OU=Sample,C=DE</ds:X509SubjectName>
    </ds:X509Data>
    </ds:KeyInfo>
    <xenc:CipherData >
    <xenc:CipherValue >10vePi086Xs......UGXMM7F08X14s=<xenc:CipherValue>
    </xenc:CipherData>
    </xenc:EncryptedKey>
    </ds:KeyInfo>
    <xenc:CipherData >
    <xenc:CipherValue >
    PFd5fWTNWQP3P2p5eZcRW9y......q+22BKu+9ntdrqJ54+katDA=
    ....q+22BKu+9ntdrqJ54+katDA=
    </xenc:CipherValue>
    </xenc:CipherData>
</xenc:EncryptedData>
<ds:Signature>
    <ds:SignedInfo>
    <ds:CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315" />
    </ds:SignatureMethod Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-sha256" />
    <ds:Reference URI="">
    <ds:Transforms>
    <ds:Transform Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature" />
    </ds:Transforms>
    <ds:DigestMethod Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" />
    <ds:DigestValue>teEINzfwj4UwobXTy8sPyJfwiI</ds:DigestValue>
    </ds:Reference>
    </ds:SignedInfo>
    <ds:SignatureValue>CdeGiCCuN......VNi3KNUAE4fsIHsF0Uw</ds:SignatureValue>
    <ds:KeyInfo>
    <ds:X509Data>
    <ds:X509Certificate>MIIC3zCCAkiqAwIBAgIE97xdZDANBgkqhkiG9w0B......<ds:OM4FTQJTpmOQwpg==</ds:X509Certificate>
    </ds:X509Data>
    </ds:KeyInfo>
    </ds:Signature>
    </xhd:any>
</xhd:BestellungDokument>
```

<!-- page: 18 -->

## 5 OSCI 1.2-Nachrichtenstruktur und Transportprofil

Im Folgenden wird das detaillierte OSCI-Profil dargestellt. Alle Ausführungen zu konkreten Profillausrägungen korrespondieren mit Elementen aus den WSDL-Dokumenten zu den Diensten, die sich im Anhang befinden. Diese WSDL-Dokumente sind generische Template-Dokumente, wie sie im DVDV registriert werden. Sie definieren die Dienste bzw. ihre Profilausprägung unabhängig vom konkreten Dienstanbieter und enthalten somit keine Anbieter-spezifischen Daten wie Netzwerkadressen oder Zertifikate.

Die profilspezifischen WSDL-Elemente sowie deren Bedeutung hinsichtlich Applikationsentwicklung oder der Publikation von Diensten im DVDV werden im Einzelnen aufgeführt. Zum generellen Verständnis der Bedeutung von Elementen der WSDL-Spracherweiterung für OSCI-Transport sei auf [DVDVW] verwiesen.

## 5.1 Dienst xhd17Beh2DhService0sci

Der Dienst xhd17Beh2DhService0sci repräsentiert von Dokumentenherstellern angebotene Endpunkte für den Empfang von Nachrichten, die durch Behörden versendet werden.

## - Dienstname

Der Name xhd17Beh2DhService0sci ist durch das XML Attribut /wsdl:definition/@name definiert. Der Name wird zur Kennzeichnung an mehreren Stellen im DVDV-Pflegeclient verwendet.

## - Identifizierender Namensraum

Der generische Dienst ist durch den Namensraum
http://www.bsi.de/trxhd/1.7/wsdl/xhd17Beh2DhService0sci.wsdl des WSDL-Dokumentes im XML-Attribut /wsdl:definition/@targetNamespace eindeutig identifiziert. Die URI des Namensraumes wird u.a. als Parameter für find. service.description-Anfragen an das DVDV verwendet.

## - Inhaltsdaten

Die Inhaltsdaten (obligatorische und optionale) sind durch die XML-Elemente /wsdl:definition/wsdl:message/wsdl:part definiert. Obligatorisch enthält die Request-Nachricht eines der in der [TR XhD] für diese Richtung der Kommunikationsbeziehung definierten Nachrichtenelemente. Optional kann ein Element vom Typ xs:anyType enthalten sein.

## - Kommunikationsszenario

Das OSCI-Kommunikationsszenario ist „One-Way-Message, passiver Client“ (Weiterleitungsauftrag) und ist im Attribut /wsdl:definition/wsdl:binding/wsdl:operation/osci:operation/@communicationType durch den Wert „one-way-passive“ definiert.

## - ContentContainer-Struktur

Die Request-Nachricht enthält einen obligatorischen ContentContainer, der genau einen Content mit der XML-Nachricht enthält. Dem obligatorischen ContentContainer ist die OSCI-Ref-ID „XHD_DATA“ zugeordnet. Definiert ist die Zuordnung im WSDL-Template durch das XML-Attribut /wsdl:definition/wsdl:binding/wsdl:operation/wsdl:input/osci:container/@name.

Die OSCI-Request-Nachricht kann einen weiteren für XhD nicht relevanten ContentContainer enthalten, der das optionale Inhaltsdatum vom Typ xs:anyType trägt. Die Ref-ID für diesen optionalen ContentContainer ist frei.

## - Signatur der Inhaltsdaten

Auf Ebene der ContentContainer (OSCI-Inhaltsdatenebene) wird eine Signatur des OSCI-Autors appliziert. Ausgedrückt ist dies durch das XML-Attribut
osci:Container/@signatureLevel="advanced".

<!-- page: 19 -->

## - Verschlüsselung der Inhaltsdaten

Auf Ebene der ContentContainer (OSCI-Inhaltsdatenebene) wird keine Verschlüsselung für den OSCI-Leser vorgenommen. Ausgedrückt ist dies durch das XML-Attribut
osci:Container/@encrypted="false".

Für die Inhaltsdatenverschlüsselung der Nachrichten auf der Ebene XML Encryption wird auf ein Leser-Zertifikat verwiesen. Das XML-Element

/wSDL:definition/wSDL:binding/osci:binding/osci:reader enthält in einer WSDL-Instanz das Zertifikat. Das XML-Attribut@name="Inhaltsdaten-Verschlüsselungszertifikat" definiert den Schlüsselnamen, mit dem das Zertifikat mittels DVDV-Bibliothek auslesbar ist.

## - Signatur der Nutzungsdaten

Die Nutzungsdaten (äußerer Umschlag) sind mit einer fortgeschrittenen Signatur durch den OSCI-Sender zu versehen. Ausgedrückt ist dies durch das XML-Attribut /wsdl:definition/wsdl:binding/osci:binding/@signatureLevel="advanced".

## - Verschlüsselung der Nutzungsdaten

Die Nutzungsdaten (äußerer Umschlag) sind zu verschlüsseln. Ausgedrückt ist dies durch das XML-Attribut /wsdl:definition/wsdl:binding/osci:binding/@encrypted="true". Es ist hierzu das Verschlüsselungszertifikat des Intermediärs bzw. des Empfängers zu nutzen.

## - Betreff

Das Profil macht keine Vorgaben zum Betreff (OSCI-Subject) innerhalb der OSCI-Request-Nachricht. Ein Betreff ist optional.

## - Netzwerkendpunkte

Das Profil definiert zwei adressierbare Dienst-Endpunkte unter /wsdl:definition/wsdl:service/wsdl:port. Der Internet-Endpunkt ist obligatorisch, der TESTA-Endpunkt ist optional. Als Transportprotokoll zum OSCI-Intermediär ist HTTP zu verwenden. Die vollständige URL zum Intermediär ist innerhalb einer WSDL-Instanz (nicht Template) im XML-Attribut /wsdl:definition/wsdl:service/osci:devices/osci:intemediary/@uri kodiert. Die URI zum passiven Empfänger ist innerhalb einer WSDL-Instanz im XML-Attribut /wsdl:definition/wsdl:service/osci:devices/osci:addressee/@uri kodiert.

## 5.2 Dienst xhd17Dh2BehService0sci

Der Dienst xhd17Dh2BehService0sci repräsentiert von Behörden angebotene Endpunkte für den Empfang von Nachrichten, die durch Dokumentenhersteller versendet werden (Nachrichtenfluss: Dokumentenhersteller → Behörden).

## - Dienstname

Der Name xhd17Dh2BehServiceOsci ist durch das XML Attribut /wsdl:definition/@name definiert. Der Name wird zur Kennzeichnung an mehreren Stellen im DVDV-Pflegeclient verwendet.

## - Identifizierender Namensraum

Der generische Dienst ist durch den Namensraum
http://www.bsi.de/trxhd/1.7/wsdl/xhd17Dh2BehServiceOsci.wsdl des WSDL-Dokumentes im XML-Attribut /wsdl:definition/@targetNamespace eindeutig identifiziert. Die URI des Namensraumes wird u.a. als Parameter für find. service.description-Anfragen an das DVDV verwendet.

## - Inhaltsdaten

Die Inhaltsdaten (obligatorische und optionale) sind durch die XML-Elemente /wsdl:definition/wsdl:message/wsdl:part definiert. Obligatorisch enthält die Request-Nachricht eines der in der [TR XhD] für diese Richtung der Kommunikationsbeziehung definierten Nachrichtenelemente. Optional kann ein Element vom Typ xs:anyType enthalten sein.

<!-- page: 20 -->

# - Kommunikationsszenario

Das OSCI-Kommunikationsszenario ist „One-Way-Message, aktiver Client“ (Zustellauftrag) und ist im Attribut /wsdl:definition/wsdl:binding/wsdl:operation/osci:operation/@communicationType durch den Wert „one-way-active“ definiert.

# - ContentContainer-Struktur

Die Request-Nachricht enthält einen obligatorischen ContentContainer, der genau einen Content mit der XML-Nachricht enthält. Dem obligatorischen ContentContainer ist die OSCI-Ref-ID „XHD_DATA“ zugeordnet. Definiert ist die Zuordnung im WSDL-Template durch das XML-Attribut /wsdl:definition/wsdl:binding/wsdl:operation/wsdl:input/osci:container/@name. Die OSCI-Request-Nachricht kann einen weiteren für XhD nicht relevanten ContentContainer enthalten, der das optionale Inhaltsdatum vom Typ xs:anType trägt. Die Ref-ID für diesen optionalen ContentContainer ist frei.

# – Signatur der Inhaltsdaten

Auf Ebene der ContentContainer (OSCI-Inhaltsdatenebene) wird eine Signatur des OSCI-Autors appliziert. Ausgedrückt ist dies durch das XML-Attribut
osci:Container/@signatureLevel="advanced".

# - Verschlüsselung der Inhaltsdaten

Auf Ebene der ContentContainer (OSCI-Inhaltsdatenebene) wird keine Verschlüsselung für den OSCI-Leser vorgenommen. Ausgedrückt ist dies durch das XML-Attribut
osci:Container/@encrypted="false".

Für die Inhaltsdatenverschlüsselung der Nachrichten auf der Ebene XML Encryption wird auf ein Leser-Zertifikat verwiesen. Das XML-Element /wsdl:definition/wsdl:binding/osci:binding/osci:reader enthält in einer WSDL-Instanz das Zertifikat. Das XML-Attribut@name="Inhaltsdaten-Verschlüsselungszertifikat" definiert den Schlüsselnamen, mit dem das Zertifikat mittels DVDV-Bibliothek auslesbar ist.

# - Signatur der Nutzungsdaten

Die Nutzungsdaten (äußerer Umschlag) sind mit einer fortgeschrittenen Signatur durch den OSCI-Sender zu versehen. Ausgedrückt ist dies durch das XML-Attribut /wsdl:definition/wsdl:binding/osci:binding/@signatureLevel="advanced".

# - Verschlüsselung der Nutzungsdaten

Die Nutzungsdaten (äußerer Umschlag) sind zu verschlüsseln. Ausgedrückt ist dies durch das XML-Attribut /wsdl:definition/wsdl:binding/osci:binding/@encrypted="true". Es ist hierzu das Verschlüsselungszertifikat des Intermediärs bzw. des Empfängers zu nutzen.

# - Betreff

Das Profil macht keine Vorgaben zum Betreff (OSCI-Subject) innerhalb der OSCI-Request-Nachricht. Ein Betreff ist optional.

# - Netzwerkendpunkte

Das Profil definiert zwei adressierbare Dienst-Endpunkte unter /wsdl:definition/wsdl:service/wsdl:port. Der Internet-Endpunkt ist obligatorisch, der TESTA-Endpunkt ist optional. Als Transportprotokoll zum OSCI-Intermediär ist HTTP zu verwenden. Die vollständige URL zum Intermediär ist innerhalb einer WSDL-Instanz (nicht Template) im XML-Attribut /wsdl:definition/wsdl:service/osci:devices/osci:intemediary/@uri kodiert. Die URI zum passiven Empfänger ist innerhalb einer WSDL-Instanz im XML-Attribut /wsdl:definition/wsdl:service/osci:devices/osci:addressee/@uri kodiert.

<!-- page: 21 -->

## 5.3 DVDV-Publikationsdaten

Die in diesem Dokument dargelegte Profilierung der Dienste zur TR-PDÜ mit OSCI-Transport-Binding ist durch die WSDL-Template-Dokumente im Anhang formal beschrieben. Im Falle einer Registrierung der WSDL-Templates im DVDV sind zur Veröffentlichung von konkreten Implementierungen durch Dienstanbieter (Behörden oder Dokumentenhersteller) die individuellen Dienste zu konfigurieren. Die Konfiguration schafft die Verknüpfung der Dienstimplementierungen zu anbieterspezifischen Informationen wie Netzwerkadressen und Zertifikaten des OSCI-Intermediärs und -Empfängers. Sie erfolgt durch Nutzung des DVDV-Pflegeclients.

## 5.3.1 Dienstprovider

Die Rolle des Dienstproviders übernimmt das Bundesamt für Sicherheit in der Informationstechnik.

## 5.3.2 Verzeichnung der Behörden und Kategorien

Es werden die vier folgenden Behördenkategorien für Pass-, Personalausweis-, Ausländer- und eID-Kartebehörden verzeichnet:

1. „Passbehörde“

In dieser Behördenkategorie werden die Passbehörden verzeichnet.

2. „Personalausweisbehörde“

In dieser Behördenkategorie werden die Personalausweisbehörden verzeichnet.

3. „Ausländerbehörde“

In dieser Behördenkategorie werden die Ausländerbehörden verzeichnet.

4. „eID-Kartebehörde“

In dieser Behördenkategorie werden die eID-Kartebehörden verzeichnet.

Die Zugehörigkeit einer Behörde zu der gegebenen Kategorie dient als Berechtigungsnachweis gegenüber dem Dokumentenhersteller.

Als Behörden-ID kommt für innerdeutsche Pass-, Personalausweis- und eID-Kartebehörden eine 11-stellige Zeichenkette zum Einsatz. Diese setzt sich aus dem Amtlichen Gemeindeschlüssel (AGS, achtstellig) und einer fortlaufenden, zweistelligen Nummer zusammen, wobei als Trennzeichen zwischen AGS und fortlaufender Nummer der Unterstrich „_“ vorgesehen ist. Zur Bildung der letzten drei Zeichen wird folgendes Vorgehen festgelegt:

1. Behörden ohne Außenstelle verwenden ausschließlich die laufende Nummer "_00".

2. Behörden mit Außenstellen (z.B. bei eigenständigem OSCI-Empfang durch eine Außenstelle etc.), nummerieren die Außenstellen zusätzlich beginnend mit der Nummer fortlaufend, aufsteigend durch (also "_01", "_02", "_03", ... "_99"). Fallen zukünftig Außenstellen weg, ist keine Umnummerierung der existierenden Einträge notwendig.

Für Sonderfälle wie z.B. Verwaltungsgemeinschaften, Kragenämter oder Samtgemeinden, kann zur Bildung der Behörden-ID auch eine vom jeweiligen Bundesland festgelegte 8- bzw. 9-stellige Kennung verwendet werden, die ebenfalls nach der Struktur der offiziellen AGS gebildet ist.

Für Pass-, Personalausweis- und eID-Kartebehörden des Auswärtigen Amtes in den Auslandsvertretungen der Bundesrepublik Deutschland gilt folgende Festlegung:

- 11-stellige Zeichenkette bestehend aus „AA_“ gefolgt von einer 8-stelligen Ziffernfolge (Bsp.: AA_00000999).

<!-- page: 22 -->

- Die Ziffernfolge wird durch das Auswärtige Amt auf Basis eines für die Auslandsvertretungen bestehenden Nummernschemas vergeben.

Für Ausländerbehörden ist der 6-stellige Schlüssel der Behörde (Ausländerbehördenkennziffer) im Ausländerzentralregister (AZR) Bestandteil der Behörden-ID. Aufgrund einer Festlegung der Koordinierenden Stelle des DVDV muss mit der Behörden-ID immer eine Landeszurodnung gemäß der Systematik des AGS möglich sein. Daher bildet sich die Behörden-ID für Ausländerbehörden aus dem entsprechenden Länderkürzel, einem Unterstrich sowie dem angehängten AZR-Schlüssel (Bsp.: 09_022100). Eine Erweiterung mit fortlaufender Nummer ist nicht vorgesehen.

Der Behördenschlüssel wird für Pass-, Personalausweis- und eID-Kartebehörden aus dem jeweiligen Präfix, dem Doppelpunkt als Trennzeichen und der Behörden-ID gebildet. Für Ausländerbehörden ist an den Präfix lediglich die Ausländerbehördenkennziffer ohne Länderkennung anzuhängen.

Für jede Behördenkategorie ist das folgende Präfix zu verwenden:

<table><tr><td>Behördenbezeichnung</td><td>DVDV-Behördenkategorie</td><td>DVDV-Präfix</td></tr><tr><td>Passbehörde</td><td>Passbehörde</td><td>psb</td></tr><tr><td>Personalausweisbehörde</td><td>Personalausweisbehörde</td><td>pab</td></tr><tr><td>Ausländerbehörde</td><td>Ausländerbehörde</td><td>azr</td></tr><tr><td>eID-Kartebehörde</td><td>eID-Kartebehörde</td><td>eid</td></tr></table>

Tabelle 3: Übersicht der Behördenbezeichnungen mit zugeordneter DVDV-Behördenkategorie und DVDV-Präfix

Beispiele für Behörden-ID / -Schlüssel:

- Personalausweisbehörde: 04011300_00 / pab:04011300_00

- Passbehörde: 04011300_00 / psb:04011300_00

- eID-Kartebehörde: 04011300_00 / eid:04011300_00

- Personalausweisbehörde AA: AA_00000999 / pab:AA_00000999

- Passbehörde AA: AA_00000999 / psb:AA_00000999

- eID-Kartebehörde AA: AA_00000999 / eid:AA_00000999

- Ausländerbehörde: 09_022100 / azr:09_022100

Für die Sonderfälle der Verwaltungsgemeinschaften, Krägenämter, Samtgemeinden, etc. wird die Verzeichnung der Behördenschlüssel aller Mitgliedsgemeinden empfohlen. Die Behördenschlüssel sind dabei aus den AGSn der zugehörigen Gemeinden zu bilden.

Im Fall von Gebietsreformen, Neugliederungen o. ä. wird ebenfalls empfohlen, die Behördenschlüssel der alten Strukturen für eine Übergangszeit beizubehalten bzw. den neu zu verzeichnenden Behörden innerhalb des DVDV zuzuordnen, solange diese für die Abwicklung laufender Kommunikationsbeziehungen benötigt werden.

Die Dokumentenhersteller erhalten einen Behördenschlüssel mit dem Präfix dbs. Es gibt getrennte Einträge für den Hersteller des Personalausweises, des Reisepasses, des Aufenthaltstitels, des elektronischen Reiseausweises und eID-Karte für Unionsbürger. Die Einträge des Produktivsystems werden von der Koordinierenden Stelle des DVDV in Absprache mit dem Dienstprovider zugewiesen.

Folgende Daten werden bei der Behörde bzw. dem Dokumentenhersteller im DVDV verzeichnet:

- Identifier der Behörde

- Name und ggf. weitere Behördendaten

- Behördenschlüssel

- OSCI-Sender-Zertifikat als Client-Zertifikat (vgl. Abschnitt 3.6)

<!-- page: 23 -->

Der Dokumentenhersteller erhält darüber hinaus einen Eintrag als Personalausweisbehörde. Dieser Eintrag wird gebildet aus dem Präfix pab und dem für die Personalausweisproduktion vergebenen Behördenschlüssel des Dokumentenherstellers ohne den Präfix dbs (Beispiel: pab:490030010000). Dieser darf ausschließlich für die Sperrung von bzw. die Statusabfrage bei Belegmusterkarten und damit für die Kommunikation zum Sperrdienst verwendet werden. Ein Versand von Bestellnachrichten ist nicht zulässig. Die durchgeführten Sperrungen sind zu protokollieren. Details zur Protokollierung werden zwischen Dokumentenhersteller und Auftraggeber festgelegt.

## 5.3.3 Dienstekonfiguration

Welche Elemente zu einem Dienst zu konfigurieren sind und wie sie bezeichnet werden, wird durch die WSDL-Templates vorgegeben. Für beide definierten Dienste sind die Konfigurationselemente identisch. Zu folgenden Elementen sind im DVDV-Pflegeclient Angaben zu machen:

<table><tr><td>Typ</td><td>Schlüssel</td><td>Angabe</td><td>Erläuterung</td></tr><tr><td>OSCI-Intermediär</td><td>InternetIntermediär</td><td>erforderlich</td><td>Es ist eine Referenz auf einen im DVDV registrierten Intermediär anzugeben. Der Intermediär kann bei einem Provider ode der dienstanbietenden Stelle selbst hinterlegt sein.</td></tr><tr><td>OSCI-Empfänger</td><td>InternetEmpfänger</td><td>erforderlich</td><td>Es ist eine Referenz auf einen im DVDV registrierten Empfänger anzugeben. Der Empfänger kann bei einem Provider oder der dienstanbietenden Stelle selbst hinterlegt sein.</td></tr><tr><td>OSCI-Intermediär</td><td>TESTAIntermediär</td><td>optional</td><td>Es ist eine Referenz auf einen im DVDV registrierten Intermediär im TESTA-Netz anzugeben. Der Intermediär kann bei einem Provider oder der dienstanbietenden Stelle selbst hinterlegt sein.</td></tr><tr><td>OSCI-Empfänger</td><td>TESTAEmpfänger</td><td>optional</td><td>Es ist eine Referenz auf einen im DVDV registrierten Empfänger im TESTA-Netz anzugeben. Der Empfänger kann bei einem Provider oder der dienstanbietenden Stelle selbst hinterlegt sein.</td></tr><tr><td>Verschlüsselungs zertifikat</td><td>Inhaltsdaten-Ver-schlüsselungs zertifikat</td><td>erforderlich</td><td>Öffentliches Zertifikat der Rolle Leser zur Verschlüsselung der XML-Nachrichten auf Ebene XML-Encryption (gemäß Kapitel 4)</td></tr></table>

Tabelle 4: Elemente der DVDV-Dienstkonfiguration

## 5.3.4 Konfiguration der Intermediäre

Im DVDV registrierte OSCI-Intermediäre erfordern generell Angaben zu folgenden Elementen:

<table><tr><td>Typ</td><td>Angabe</td><td>Erläuterung</td></tr><tr><td>URI</td><td>erforderlich</td><td>http-basierte URL zum Intermediär</td></tr><tr><td>Verschlüsselungs-zertifikat</td><td>erforderlich</td><td>Zur Verschlüsselung der OSCI-Nutzungsdaten</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Signaturzertifikat</td><td>erforderlich</td><td>Zur Verifikation der Signatur der Nutzungsdaten im OSCI-Response (Quittung)</td></tr></table>

Tabelle 5: Elemente eines OSCI-Intermediärs im DVDV

# 5.3.5 Konfiguration der OSCI-Empfänger

Die logische Rolle eines OSCI-Empfängers wird im Falle des Dienstes xhd17Beh2DhService0sci durch ein reales Backendsystem realisiert (passiver Client), auf den die OSCI-Nachricht weitergeleitet wird. Daher ist für den im DVDV zu registrierenden OSCI-Empfänger des Dokumentenherstellers die Angabe einer URI obligatorisch:

<table><tr><td>Typ</td><td>Angabe</td><td>Erläuterung</td></tr><tr><td>URI</td><td>erforderlich</td><td>URI zur Weiterleitung an das Backendsystem (OSCI-Empfänger)</td></tr><tr><td>Verschlüsselungs-zertifikat</td><td>erforderlich</td><td>zur Verschlüsselung der OSCI-Nutzungsdaten für den OSCI-Empfänger</td></tr></table>

Tabelle 6: Elemente des OSCI-Empfängers des Dokumentenherstellers

Der OSCI-Empfänger des Dienstes xhd17Dh2BehService0sci wird aus Sicht des Senders durch das OSCI-Postfach auf dem Intermediär repräsentiert. Für den OSCI-Empfänger der Behörden ist daher die Angabe einer URI entbehrlich:

<table><tr><td>Typ</td><td>Angabe</td><td>Erläuterung</td></tr><tr><td>URI</td><td>optional</td><td>für aktiven Client nicht erforderlich(keine Weiterleitung)</td></tr><tr><td>Verschlüsselungs-zertifikat</td><td>erforderlich</td><td>zur Verschlüsselung der OSCI-Nutzungsdaten für den OSCI-Empfänger und zur logischen Adressierung des Postfachs</td></tr></table>

Tabelle 7: Elemente des OSCI-Empfängers der Behörden

# 5.3.6 WSDL-Templatedatei xhd17Beh2DhServiceOsci.wsdl

```xml
<?xml version="1.0" encoding="UTF-8"?>
<definitions xmlns: tns="http://www.bsi.de/trxhd/1.7/wsdl/xhd17Beh2DhServiceOsci.wsdl"
xmlns="http://schemas.xmlsoap.org/wsdl/" xmlns:osci="http://www.osci.de/2006/07/wsdl/"
xmlns: tpl="http://www.dvdv.de/dvdv/template/" xmlns:ds="http://www.w3.org/2000/09/xmldsig#"
xmlns: xhd="http://www.bsi.de/trxhd/1.7" xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/"
xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsisi="http://www.w3.org/2001/XMLSchema-instance"
name="xhd17Beh2DhServiceOscil"
targetNamespace="http://www.bsi.de/trxhd/1.7/wsdl/xhd17Beh2DhServiceOscil.wsdl">
    <documentation> <![CDATA[ <html> <head> <title>Dienst zur Übermittlung von XhD-Nachrichten
an Dokumentenhersteller gemäß TR PDÜ hD</title> </head> <body> <h1>Dienst zur Übermittlung von XhD-
Nachrichten an Dokumentenhersteller gemäß TR PDÜ hD</h1> <p>Dieses WSDL-Dokument beschreibt den
Dienst zur Übermittlung von XhD-Nachrichten an Dokumentenhersteller gemäß TR PDÜ hD.</p> <p>Folgende
XhD-Nachrichten des XhD-Schemas sind als Input der einzigen Operation <i>sendData</i> zulässig: <ul>
<li>xhd:BestellungDokument</li> <li>xhd:BestellungSeriennummern</li><li>xhd:Fehlerinformation</li>
<li>xhd:Quittierung</li> </ul></p> <p>Zulässige Dienstanbieter sind ausschließlich
Dokumentenhersteller.</p> </body> </html>] </documentation>
```

```xml
<types>
    <xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema"
targetNamespace="http://www.bsi.de/trxhd/1.7/wsld/xhd17Beh2DhServiceOsci.wsdl"
xmlns:xhd="http://www.bsi.de/trxhd/1.7">
    <xs:import namespace="http://www.bsi.de/trxhd/1.7"/>
    <xs:complexType name="messageChoice">
    <xs:choice>
    <xs:element ref="xhd:BestellungDokument"/>
    <xs:element ref="xhd:BestellungSeriennummern"/>
```

<!-- page: 25 -->

```xml
<xs:element ref="xhd:Fehlerinformation"/>
    <xs:element ref="xhd:Quittierung"/>
</xs:choice>
</xs:complexType>
</xsd:schema>
</types>
<message name="messageData">
    <part name="mandatoryMessagePart" type="tns:messageChoice"/>
    <part name="optionalMessagePart" type="xs:anyType"/>
</message>
<portType name="sendDataInterface">
    <operation name="sendData">
    <input message="tns:messageData"/>
    </operation>
</portType>
<binding name="osciBinding" type="tns:sendDataInterface">
    <osci:binding signatureLevel="advanced" encrypted="true">
    <osci:reader name="Inhaltsdaten-Verschlüsselungszertifikat">
    <tpl:certificate/>
    </osci:reader>
    </osci:binding>
    <operation name="sendData">
    <osci:operation communicationType="one-way-passive" subject="XhD"/>
    <input>
    <osci:container signatureLevel="advanced" encrypted="false" name="XhD_DATA" required="true">
    <osci:readerRef ref="Inhaltsdaten-Verschlüsselungszertifikat" />
    <osci:part>
    <osci:content part="tns:mandatoryMessagePart"/>
    </osci:part>
    </osci:container>
    <osci:container signatureLevel="none" encrypted="false" required="false">
    <osci:part>
    <osci:content part="tns:optionalMessagePart"/>
    </osci:part>
    </osci:container>
    </input>
    </operation>
</binding>
<service name="sendDataService">
    <osci:devices>
    <osci:intermediary uri="name="InternetIntermediär">
    <osci:signatureCertificate>
    <tpl:certificate/>
    </osci:signatureCertificate>
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:intermediary>
    <osci:intermediary uri="name="TESTAIntermediär">
    <osci:signatureCertificate>
    <tpl:certificate/>
    </osci:signatureCertificate>
    <osci:cipherCertificate">
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:intermediary>
    <osci:addressee name="InternetEmpfänger">
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:addressee>
    <osci:addressee name="TESTAEmpfänger">
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:cipherCertificate>
    </osci:cipherCertificate>
    </osci:cipherCertificate>
    </osci:cipherCertificate>
    </osci:cipherCertificate">
```

<!-- page: 26 -->

```xml
</osi:addressee>
</osci:devices>
<port name="sendDataInternetPort" binding="tns:osciBinding">
    <documentation>
    <tpl:use>required</tpl:use> Dieser Port ist nicht optional
</documentation>
<osci:address>
    <osci:intermediaryRef ref="InternetIntermediär"/>
    <osci:addresseeRef ref="InternetEmpfänger"/>
    </osci:address>
</port>
<port name="sendDataTESTAPort" binding="tns:osciBinding">
    <documentation>
    <tpl:use>optional</tpl:use> Dieser Port ist optional </documentation>
    <osci:address>
    <osci:intermediaryRef ref="TESTAIntermediär"/>
    <osci:addresseeRef ref="TESTAEmpfänger"/>
    </osci:address>
</port>
</service>
</definitions>
```

## 5.3.7 WSDL-Templatedatei xhd17Dh2BehServiceOsc.i.wSDL

<?xml version="1.0" encoding="UTF-8"?>

```xml
<definitions xmlns:tns="http://www.bsi.de/trxhd/1.7/wSDL/xhd17Dh2BehServiceOsc.i.wSDL"
xmlns="http://schemas.xmlsoap.org/wSDL/" xmlns:osci="http://www.osci.de/2006/07/wSDL/"
xmlns:tp1="http://www.dvdv.de/dvdv/template/" xmlns:ds="http://www.w3.org/2000/09/xmldsig#" xmlns:xhd="http://www.bsi.de/trxhd/1.7" xmlns:soap="http://schemas.xmlsoap.org/wSDL/soap/"
xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
name="xhd17Dh2BehService0sci"
targetNamespace="http://www.bsi.de/trxhd/1.7/wSDL/xhd17Dh2BehService0sci.wsdl">
    <documentation> <![CDATA[<html> <head> <title>Dienst zur Übermittlung von XhD-Nachrichten durch Dokumentenhersteller an Behörden gemäß TR PDÜ hD</title> </head> <body> <h1>Dienst zur Übermittlung von XhD-Nachrichten durch Dokumentenhersteller an Behörden gemäß TR PDÜ hD</h1>
    <p>Dieses WSDL-Dokument beschreibt den Dienst zur Übermittlung von XhD-Nachrichten durch Dokumentenhersteller an Behörden gemäß TR PDÜ hD.</p> <p>Folgende XhD-Nachrichten des XhD-Schemas sind als Input der einzigen Operation <i>sendData</i> zulässig: <ul>
    <li>xhd:Auftragsinformation</li> <li>xhd:Fehlerinformation</li> <li>xhd:Leiferinformation</li>
    <li>xhd:Reclamationsinformation</li> </ul></p> <p>Zulässige Dienstanbieter sind ausschließlich Behörden.</p> </body> </html> ]]></documentation>
```

```xml
<types>
    <xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema"
targetNamespace="http://www.bsi.de/trxhd/1.7/wsd/lxhd17Dh2BehServiceOsc1.wsd1"
xmlns:xhd="http://www.bsi.de/trxhd/1.7">
    <xs:import namespace="http://www.bsi.de/trxhd/1.7"/>
    <xs:complexType name="messageChoice">
    <xs:choice>
    <xs:element ref="xhd:Auftragsinformation"/>
    <xs:element ref="xhd:Fehlerinformation"/>
    <xs:element ref="xhd:Lieferinformation"/>
    <xs:element ref="xhd:Reklamationsinformation"/>
    </xs:choice>
    </xs:complexType>
    </xsd:schema>
</types>
<message name="messageData">
    <part name="mandatoryMessagePart" type="tns:messageChoice"/>
    <part name="optionalMessagePart" type="xs:anyType"/>
</message>
<portType name="sendDataInterface">
    <operation name="sendData">
    <input message="tns:messageData"/>
    </operation>
</portType>
```

<!-- page: 27 -->

```xml
<binding name="osciBinding" type="tns:sendDataInterface">
    <osci:binding signatureLevel="advanced" encrypted="true">
    <osci:reader name="Inhaltsdaten-Verschlüsselungszertifikat">
    <tpl:certificate/>
    </osci:reader>
    </osci:binding>
    <operation name="sendData">
    <osci:operation communicationType="one-way-active" subject="XhD"/>
    <input>
    <osci:container signatureLevel="advanced" encrypted="false" name="XhD_DATA" required="true">
    <osci:readerRef ref="Inhaltsdaten-Verschlüsselungszertifikat" />
    <osci:part>
    <osci:content part="tns:mandatoryMessagePart"/>
    </osci:part>
    </osci:container>
    <osci:container signatureLevel="none" encrypted="false" required="false">
    <osci:part>
    <osci:content part="tns:optionalMessagePart"/>
    </osci:part>
    </osci:container>
    </input>
    </operation>
</binding>
<service name="sendDataService">
    <osci:devices>
    <osci:intermediary uri="" name="InternetIntermediär">
    <osci:signatureCertificate>
    <tpl:certificate/>
    </osci:signatureCertificate>
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:intermediary>
    <osci:intermediary uri="" name="TESTAIntermediär">
    <osci:signatureCertificate>
    <tpl:certificate/>
    </osci:signatureCertificate>
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:intermediary>
    <osci:addressee name="InternetEmpfänger">
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:addressee>
    <osci:addressee name="TESTAEmpfänger">
    <osci:cipherCertificate>
    <tpl:certificate/>
    </osci:cipherCertificate>
    </osci:adddressee>
</osci:devices>
<port name="sendDataInternetPort" binding="tns:osciBinding">
    <documentation>
    <tpl:use>required</tpl:use>
Dieser Port ist nicht optional </documentation>
    <osci:address>
    <osci:intermediaryRef ref="InternetIntermediär"/>
    <osci:addresseRef ref="InternetEmpfänger"/>
    </osci:address>
</port>
<port name="sendDataTESTAPort" binding="tns:osciBinding">
    <documentation>
    <tpl:use>optional</tpl:use>
Dieser Port ist optional </documentation>
    <osci:address>
```

<!-- page: 28 -->

```xml
<osci:intermediaryRef ref="TESTAIntermediär"/>
<osci:addresseeRef ref="TESTAEmpfänger"/>
</osci:address>
</port>
</service>
</definitions>
```

<!-- page: 29 -->

# Literaturverzeichnis

<table><tr><td>[BSI100-2]</td><td>BSI: BSI-Standard 100-2: IT-Grundschutz Vorgehensweise</td></tr><tr><td>[DVDV]</td><td>Deutsches Verwaltungsdiensteverzeichnis (DVDV): Verfahrensbeschreibung Version 1.3.100</td></tr><tr><td>[DVDVW]</td><td>DVDV-Konsortium: DVDV WSDL-Extension für OSCI-Transport 1.2, Version 1.0 – Stand 05.12.2007</td></tr><tr><td>[OSCI1.2]</td><td>OSCI-Leitstelle: OSCI-Transport 1.2 - Spezifikation</td></tr><tr><td>[TR PDÜ hD]</td><td>BSI-TR 03104: Technische Richtlinie zur Produktionsdatenerfassung, -qualitätsprüfung und -übermittlung für hoheitliche Dokumente</td></tr><tr><td>[TR XhD]</td><td>BSI TR-03123: TR XhD</td></tr><tr><td>[V-PKI]</td><td>BSI: PKI-1-Verwaltung</td></tr><tr><td>[XMLDSIG]</td><td>W3C: http://www.w3.org/TR/xmldsig-core/</td></tr><tr><td>[XMLENC]</td><td>W3C: http://www.w3.org/TR/xmlenc-core/</td></tr></table>
